#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
UN Demographic Yearbook — population census datasets (1995-present)
Extraction: raw UNdata CSV exports -> compact series JSON for the app.

Source: United Nations Statistics Division, Demographic Statistics Database (POP),
data.un.org, tables 1, 22, 23, 24, 28, 29, 30, 31, 32, 40, 44, 50, 126.
Downloaded 2026-12-26 through the UNdata DownloadHandler (legacy endpoint).

Rules enforced here:
  * only "Census ..." record types are used (UN population estimates are excluded);
  * one record type per country-year, never two mixed;
  * one age family per country-year (5-year bands OR single years), never both;
  * a part must add up to the printed total, otherwise the year is rejected;
  * a zero sitting between two positive values in an age distribution is a gap;
  * rows naming a group of countries are never summed as one country.
"""
import csv, json, math, os, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "raw")
OUT = os.path.join(HERE, "..", "out")
os.makedirs(OUT, exist_ok=True)

COUNTRIES = [
    (818, "EG", "Egypt", "مصر"),
    (682, "SA", "Saudi Arabia", "السعودية"),
    (504, "MA", "Morocco", "المغرب"),
    (400, "JO", "Jordan", "الأردن"),
    (792, "TR", "Türkiye", "تركيا"),
    (710, "ZA", "South Africa", "جنوب أفريقيا"),
    (12,  "DZ", "Algeria", "الجزائر"),
    (788, "TN", "Tunisia", "تونس"),
    (434, "LY", "Libya", "ليبيا"),
    (729, "SD", "Sudan", "السودان"),
    (784, "AE", "United Arab Emirates", "الإمارات"),
    (414, "KW", "Kuwait", "الكويت"),
    (634, "QA", "Qatar", "قطر"),
    (422, "LB", "Lebanon", "لبنان"),
    (368, "IQ", "Iraq", "العراق"),
    (887, "YE", "Yemen", "اليمن"),
    (512, "OM", "عمان" if False else "Oman", "عُمان"),
    (48,  "BH", "Bahrain", "البحرين"),
    (275, "PS", "State of Palestine", "فلسطين"),
    (760, "SY", "Syrian Arab Republic", "سوريا"),
]
NAME2CODE = {n: c for _, c, n, _ in COUNTRIES}

QC = collections.Counter()
QCLOG = []

def qc(tag, msg):
    QC[tag] += 1
    if len(QCLOG) < 500:
        QCLOG.append(f"{tag}: {msg}")

def load(t):
    p = os.path.join(RAW, f"f{t}.csv")
    rows = []
    with open(p, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            y = (r.get("Year") or "").strip(); v = (r.get("Value") or "").strip()
            if not y.isdigit() or not v:
                continue
            try: v = float(v)
            except ValueError: continue
            r["_y"] = int(y); r["_v"] = v
            rows.append(r)
    return rows

# ---------------------------------------------------------------- age families
def parse_band(a):
    a = (a or "").replace("–", "-").strip()
    if a in ("Total", "Unknown", ""): return None
    if a.endswith("+"):
        t = a[:-1].strip()
        try: return (int(float(t)), 200)
        except ValueError: return None
    if " - " in a:
        lo, hi = a.split(" - ", 1)
        try: return (int(float(lo)), int(float(hi)))
        except ValueError: return None
    try:
        v = int(float(a)); return (v, v)
    except ValueError:
        return None

FIVE = [(0,4),(5,9),(10,14),(15,19),(20,24),(25,29),(30,34),(35,39),(40,44),
        (45,49),(50,54),(55,59),(60,64),(65,69),(70,74)]

def _tile(vals, start=0):
    """Walk from age 0 upward taking the widest published range that begins at the current age."""
    pos = start; out = []
    while pos <= 110:
        cands = [k for k in vals if k[0] == pos]
        if not cands: break
        k = max(cands, key=lambda x: (x[1] - x[0]))
        out.append((k[0], k[1], (f"{k[0]}-{k[1]}" if k[1] < 200 else f"{k[0]}+"), vals[k]))
        if k[1] >= 200: break
        pos = k[1] + 1
    return out

def dist(rows, area, sex):
    """One age family per country-year-area-sex: bins = [(lo,hi,label,value)]."""
    vals = collections.defaultdict(list)
    total = None; unknown = None
    for r in rows:
        if r.get("Area") != area or r.get("Sex") != sex: continue
        a = r["Age"]
        if a == "Total": total = r["_v"]; continue
        if a == "Unknown": unknown = r["_v"]; continue
        rg = parse_band(a)
        if rg: vals[rg].append(r["_v"])
    if not vals: return None, total, unknown, "none"
    dups = [k for k, v in vals.items() if len(v) > 1]
    if dups: qc("age-dup", f"{area}/{sex} {len(dups)} duplicated age rows")
    vals = {k: v[0] for k, v in vals.items() if len(v) == 1}
    bins = _tile(vals, 0)
    if not bins or bins[0][0] != 0: return None, total, unknown, "none"
    merged = []; acc = 0.0
    for b in bins:
        if b[0] >= 80: acc += b[3]
        else: merged.append(b)
    if acc: merged.append((80, 200, "80+", acc))
    n5 = sum(1 for b in bins if b[1] - b[0] == 4)
    if n5 >= 14: basis = "5-year bands"
    elif all(b[1] - b[0] == 0 for b in bins[:60]): basis = "single years"
    else: basis = "mixed"
    return merged, total, unknown, basis

def zero_gaps(bins):
    out = [list(b) for b in bins]; fixed = []
    for i in range(1, len(out) - 1):
        if out[i][3] == 0 and out[i-1][3] > 0 and out[i+1][3] > 0:
            out[i][3] = None; fixed.append(out[i][2])
    return [tuple(b) for b in out], fixed

def sum_bins(bins, lo=None, hi=None):
    """Sum bins fully inside [lo,hi]; None if a bin straddles the edge or a value is missing."""
    s = 0.0
    for (blo, bhi, lab, v) in bins:
        inside = (lo is None or blo >= lo) and (hi is None or bhi <= hi)
        straddles = (lo is not None and blo < lo and bhi >= lo) or (hi is not None and blo <= hi < bhi)
        if inside:
            if v is None: return None
            s += v
        elif straddles:
            return None
    return s

def median_age(bins, total):
    if not bins or not total: return None
    half = total / 2.0; cum = 0.0
    for (lo, hi, lab, v) in bins:
        if v is None: return None
        w = (hi - lo + 1) if hi < 200 else 5
        if cum + v >= half and v > 0:
            return lo + (half - cum) / v * w
        cum += v
    return None

# ---------------------------------------------------------------- t1 totals
def build_pop():
    rows = load(1)
    acc = collections.defaultdict(lambda: collections.defaultdict(dict))
    for r in rows:
        c = NAME2CODE.get(r["Country or Area"])
        if not c or not r["Record Type"].startswith("Census"): continue
        acc[(c, r["_y"])][r["Record Type"]][(r["Area"], r["Sex"])] = r["_v"]
    out = collections.defaultdict(dict)
    for (c, y), byrec in acc.items():
        best = None
        for rt, d in byrec.items():
            tot = d.get(("Total", "Both Sexes"))
            if not tot: continue
            m = d.get(("Total", "Male")); f = d.get(("Total", "Female"))
            urb = d.get(("Urban", "Both Sexes")); rur = d.get(("Rural", "Both Sexes"))
            score = 0
            if m and f and abs((m + f) - tot) <= max(2, tot * 0.002): score += 2
            else: m = f = None
            if urb and rur and abs((urb + rur) - tot) <= max(2, tot * 0.005): score += 1
            if "de facto" in rt: score += 0.5
            if best is None or score > best[0]:
                best = (score, rt, tot, m, f, urb, rur)
        if not best:
            qc("pop-no-total", f"{c} {y}"); continue
        _, rt, tot, m, f, urb, rur = best
        if m is None: qc("sex-sum-mismatch", f"{c} {y} {rt}")
        out[c][y] = {"pop": tot, "male": m, "female": f, "urban": urb, "rural": rur, "record": rt}
    return out

def read_dim(t):
    rows = load(t)
    out = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in rows:
        c = NAME2CODE.get(r["Country or Area"])
        if not c or not r["Record Type"].startswith("Census"): continue
        out[c][r["_y"]].append(r)
    return out

def get(rows, dim, value, area="Total", sex="Both Sexes", age=None):
    for r in rows:
        if r.get(dim) != value: continue
        if area is not None and r.get("Area") != area: continue
        if sex is not None and r.get("Sex") != sex: continue
        if age is not None and r.get("Age") != age: continue
        return r["_v"]
    return None

def sum_ages(rows, dim, value, sex="Both Sexes", min_age=15, max_age=200):
    seen = set(); s = 0.0; found = False
    for r in rows:
        if r.get(dim) != value: continue
        if r.get("Area") != "Total" or r.get("Sex") != sex: continue
        rg = parse_band(r.get("Age", ""))
        if not rg: continue
        lo, hi = rg
        if lo >= min_age and hi <= max_age and rg not in seen:
            seen.add(rg); s += r["_v"]; found = True
    return s if found else None

# ---------------------------------------------------------------- build
def build():
    pop = build_pop()
    t22 = read_dim(22); t23 = read_dim(23); t24 = read_dim(24); t28 = read_dim(28)
    t29 = read_dim(29); t30 = read_dim(30); t31 = read_dim(31); t32 = read_dim(32)
    t40 = read_dim(40); t44 = read_dim(44); t50 = read_dim(50); t126 = read_dim(126)

    age_out = collections.defaultdict(dict)
    marbase = collections.defaultdict(dict)
    S = collections.defaultdict(lambda: collections.defaultdict(dict))
    src = collections.defaultdict(dict)
    rec = collections.defaultdict(dict)

    def put(ind, c, y, v, table):
        if v is None: return
        if isinstance(v, float) and (math.isnan(v) or math.isinf(v)): return
        S[ind][c][y] = round(v, 4) if isinstance(v, float) else v
        src[ind].setdefault(c, {})[y] = table

    for c, years in pop.items():
        for y, d in years.items():
            put("pop", c, y, d["pop"], 1)
            put("male", c, y, d["male"], 1)
            put("female", c, y, d["female"], 1)
            if d["male"] and d["female"]:
                put("sexratio", c, y, 100.0 * d["male"] / d["female"], 1)
            if d["urban"] is not None:
                put("urbanpop", c, y, d["urban"], 1)
                put("urbanshare", c, y, 100.0 * d["urban"] / d["pop"], 1)
            if d["rural"] is not None:
                put("ruralpop", c, y, d["rural"], 1)
            rec[c][y] = d["record"]

    # ---- age structure
    for c, years in t22.items():
        for y, rows in years.items():
            # one record type only: the one whose parts add up to its own total
            by_rec = collections.defaultdict(list)
            for r in rows: by_rec[r["Record Type"]].append(r)
            best = None
            for rt, sub in by_rec.items():
                bins, total, unknown, basis = dist(sub, "Total", "Both Sexes")
                if not bins or not total: continue
                s = sum_bins(bins)
                if s is None: continue
                unalloc = total - (unknown or 0) - s
                ok = -max(5, total * 0.0005) <= unalloc <= max(5, total * 0.012)
                if best is None or (ok and not best[4]) or (ok == best[4] and "de jure" in rt and "de jure" not in best[0]):
                    best = (rt, bins, total, unknown, ok, basis)
            if not best:
                qc("age-no-basis", f"{c} {y}"); continue
            rt, bins, total, unknown, ok, basis = best
            if not ok:
                qc("age-sum-mismatch", f"{c} {y} {rt}"); continue
            bins, fixed = zero_gaps(bins)
            if fixed: qc("age-zero-gap", f"{c} {y} {','.join(fixed)}")
            mbins = dist([r for r in by_rec[rt]], "Total", "Male")[0]
            fbins = dist([r for r in by_rec[rt]], "Total", "Female")[0]
            rows_out = []
            for i, (lo, hi, lab, v) in enumerate(bins):
                mv = mbins[i][3] if mbins and i < len(mbins) and mbins[i][2] == lab else None
                fv = fbins[i][3] if fbins and i < len(fbins) and fbins[i][2] == lab else None
                rows_out.append([lab, None if v is None else round(v), None if mv is None else round(mv), None if fv is None else round(fv)])
            age_out[c][y] = {"bins": rows_out, "total": round(total), "basis": basis,
                             "record": rt, "unknown": round(unknown) if unknown else 0,
                             "unalloc": round(total - (unknown or 0) - sum(v for _, _, _, v in bins if v is not None))}
            u14 = sum_bins(bins, 0, 14); w15 = sum_bins(bins, 15, 64); o65 = sum_bins(bins, 65, 200)
            put("pct014", c, y, 100.0 * u14 / total if u14 is not None else None, 22)
            put("pct1564", c, y, 100.0 * w15 / total if w15 is not None else None, 22)
            put("pct65p", c, y, 100.0 * o65 / total if o65 is not None else None, 22)
            if u14 is not None and w15 and o65 is not None:
                put("depratio", c, y, 100.0 * (u14 + o65) / w15, 22)
                put("childdep", c, y, 100.0 * u14 / w15, 22)
                put("olddep", c, y, 100.0 * o65 / w15, 22)
                if u14: put("aging", c, y, 100.0 * o65 / u14, 22)
            put("median_age", c, y, median_age(bins, total), 22)
            y1524 = sum_bins(bins, 15, 24)
            put("youth", c, y, 100.0 * y1524 / total if y1524 is not None else None, 22)
            b04 = sum_bins(bins, 0, 4)
            put("pct04", c, y, 100.0 * b04 / total if b04 is not None else None, 22)
            if mbins and fbins:
                msum = sum_bins(mbins, 20, 34); fsum = sum_bins(fbins, 20, 34)
                if msum and fsum: put("sexratio2034", c, y, 100.0 * msum / fsum, 22)
            if mbins:
                m15 = sum_bins(mbins, 65, 200); f15 = sum_bins(fbins, 65, 200) if fbins else None
                if m15 and f15: put("sexratio65p", c, y, 100.0 * m15 / f15, 22)

    # ---- literacy
    for c, years in t31.items():
        for y, rows in years.items():
            for sex, code in (("Both Sexes", "illit"), ("Female", "illit_f"), ("Male", "illit_m")):
                tot = get(rows, "Literacy", "Total", "Total", sex, "10 +")
                ill = get(rows, "Literacy", "Illiterate", "Total", sex, "10 +")
                if tot and ill is not None: put(code, c, y, 100.0 * ill / tot, 31)
            t1524 = sum_ages(rows, "Literacy", "Total", "Both Sexes", 15, 24)
            i1524 = sum_ages(rows, "Literacy", "Illiterate", "Both Sexes", 15, 24)
            if t1524 and i1524 is not None:
                put("illit1524", c, y, 100.0 * i1524 / t1524, 31)
            t1524f = sum_ages(rows, "Literacy", "Total", "Female", 15, 24)
            i1524f = sum_ages(rows, "Literacy", "Illiterate", "Female", 15, 24)
            if t1524f and i1524f is not None:
                put("illit1524_f", c, y, 100.0 * i1524f / t1524f, 31)
            # a year where the young are far more illiterate than the whole adult
            # population is a label/ordering fault in the extract, not a fact
            a = S["illit"].get(c, {}).get(y); b = S["illit1524"].get(c, {}).get(y)
            if a is not None and b is not None and b > a + 10:
                qc("literacy-suspect", f"{c} {y} adult={a:.1f}% youth={b:.1f}%")
                for k in ("illit", "illit_f", "illit_m", "illit_gap", "illit1524", "illit1524_f"):
                    S[k].get(c, {}).pop(y, None)
                continue
            if all(S[k].get(c, {}).get(y) is not None for k in ("illit", "illit_f", "illit_m")):
                put("illit_gap", c, y, S["illit_f"][c][y] - S["illit_m"][c][y], 31)

    # ---- education
    NOEDU = ("ISCED 1997 - No education", "ISCED 2011, No education", "No education", "Less than 1 year")
    TERT = ("ISCED 1997 - First stage of tertiary education (Level 5)",
            "ISCED 1997 - Second stage of tertiary education (Level 6)",
            "ISCED 2011, level 5 – Short-cycle tertiary education",
            "ISCED 2011, level 6 – Bachelor’s or equivalent level",
            "ISCED 2011, level 7 – Master’s or equivalent level",
            "ISCED 2011, level 8 – Doctoral or equivalent level",
            "Third level", "Third level: 1 - 2", "Third level: 3")
    SECP = TERT + ("ISCED 1997 - Upper secondary education (Level 3)",
                   "ISCED 1997 - Post-secondary education (Level 4)",
                   "ISCED 2011, level 3 – Upper secondary education",
                   "ISCED 2011, level 4 – Post-secondary non-tertiary education",
                   "Second level")
    for c, years in t30.items():
        for y, rows in years.items():
            ag = "15 +"
            tot = get(rows, "Educational attainment", "Total", "Total", "Both Sexes", ag)
            if not tot:
                tot = get(rows, "Educational attainment", "ISCED 1997, Total", "Total", "Both Sexes", ag)
            if not tot: continue
            noed = sum(get(rows, "Educational attainment", k, "Total", "Both Sexes", ag) or 0 for k in NOEDU)
            tert = sum(get(rows, "Educational attainment", k, "Total", "Both Sexes", ag) or 0 for k in TERT)
            secp = sum(get(rows, "Educational attainment", k, "Total", "Both Sexes", ag) or 0 for k in SECP)
            put("noedu", c, y, 100.0 * noed / tot, 30)
            put("tertiary", c, y, 100.0 * tert / tot, 30)
            put("secplus", c, y, 100.0 * secp / tot, 30)
            ft = get(rows, "Educational attainment", "Total", "Total", "Female", ag)
            mt = get(rows, "Educational attainment", "Total", "Total", "Male", ag)
            if ft:
                ftert = sum(get(rows, "Educational attainment", k, "Total", "Female", ag) or 0 for k in TERT)
                put("tertiary_f", c, y, 100.0 * ftert / ft, 30)
            if mt:
                mtert = sum(get(rows, "Educational attainment", k, "Total", "Male", ag) or 0 for k in TERT)
                put("tertiary_m", c, y, 100.0 * mtert / mt, 30)

    # ---- marital status (table 23 publishes male and female rows, not a combined row)
    for c, years in t23.items():
        for y, rows in years.items():
            def cat(cat_name, sex):
                v = get(rows, "Marital status", cat_name, "Total", sex, "15 +")
                if v is None: v = sum_ages(rows, "Marital status", cat_name, sex, 15, 200)
                return v
            def both(cat_name):
                v = get(rows, "Marital status", cat_name, "Total", "Both Sexes", "15 +")
                if v is not None: return v
                m = cat(cat_name, "Male"); f = cat(cat_name, "Female")
                if m is not None and f is not None: return m + f
                return None
            base = both("Total")
            if not base: continue
            lows = []
            for r in rows:
                if r["Area"] != "Total" or r["Marital status"] != "Total": continue
                rg = parse_band(r["Age"])
                if rg and rg[0] >= 10 and r["_v"] > 0: lows.append(rg[0])
            marbase[c][y] = (str(min(lows)) + "+") if lows else "all ages"
            for nm, key in (("Single (never married)", "neverm"), ("Married", "married"),
                            ("Divorced and not remarried", "divorced"), ("Widowed and not remarried", "widowed")):
                v = both(nm)
                if v is not None: put(key, c, y, 100.0 * v / base, 23)
            bf = cat("Total", "Female"); bm = cat("Total", "Male")
            vf = cat("Single (never married)", "Female"); vm = cat("Single (never married)", "Male")
            if vf is not None and bf: put("neverm_f", c, y, 100.0 * vf / bf, 23)
            if vm is not None and bm: put("neverm_m", c, y, 100.0 * vm / bm, 23)
            t3034 = get(rows, "Marital status", "Total", "Total", "Female", "30 - 34")
            s3034 = get(rows, "Marital status", "Single (never married)", "Total", "Female", "30 - 34")
            if t3034 and s3034 is not None: put("neverm_f3034", c, y, 100.0 * s3034 / t3034, 23)
            wf = cat("Widowed and not remarried", "Female")
            if wf is not None and bf: put("widowed_f", c, y, 100.0 * wf / bf, 23)

    # ---- economic activity
    for c, years in t32.items():
        for y, rows in years.items():
            tot = get(rows, "Activity status", "Total population", "Total", "Both Sexes", "15 +")
            act = get(rows, "Activity status", "Total economically active population", "Total", "Both Sexes", "15 +")
            une = get(rows, "Activity status", "Unemployed", "Total", "Both Sexes", "15 +")
            if tot and act:
                put("lfpr", c, y, 100.0 * act / tot, 32)
                if une is not None: put("unemp", c, y, 100.0 * une / act, 32)
            tf = get(rows, "Activity status", "Total population", "Total", "Female", "15 +")
            af = get(rows, "Activity status", "Total economically active population", "Total", "Female", "15 +")
            if tf and af: put("lfpr_f", c, y, 100.0 * af / tf, 32)
            tm = get(rows, "Activity status", "Total population", "Total", "Male", "15 +")
            am = get(rows, "Activity status", "Total economically active population", "Total", "Male", "15 +")
            if tm and am: put("lfpr_m", c, y, 100.0 * am / tm, 32)

    # ---- children ever born
    for c, years in t40.items():
        for y, rows in years.items():
            agg = get(rows, "Number of children ever-born alive", "Aggregate number of children ever-born",
                      "Total", "Female", "15 +")
            tot = get(rows, "Number of children ever-born alive", "Total", "Total", "Female", "15 +")
            if agg is None or not tot:
                agg = sum_ages(rows, "Number of children ever-born alive", "Aggregate number of children ever-born", "Female", 15, 200)
                tot = sum_ages(rows, "Number of children ever-born alive", "Total", "Female", 15, 200)
            if agg and tot: put("ceb", c, y, agg / tot, 40)

    # ---- school attendance
    for c, years in t29.items():
        for y, rows in years.items():
            att = 0.0; tot = 0.0; ok = True
            for a in range(6, 15):
                t = get(rows, "School attendance", "Total", "Total", "Both Sexes", str(a))
                s = get(rows, "School attendance", "Attending school", "Total", "Both Sexes", str(a))
                if t is None or s is None: ok = False; break
                tot += t; att += s
            if ok and tot: put("attend614", c, y, 100.0 * att / tot, 29)

    # ---- migration
    for c, years in t24.items():
        for y, rows in years.items():
            t = get(rows, "Native or foreign-born", "Total", "Total", "Both Sexes", "Total")
            fb = get(rows, "Native or foreign-born", "Foreign-born", "Total", "Both Sexes", "Total")
            if t and fb is not None: put("foreignborn", c, y, 100.0 * fb / t, 24)
    for c, years in t126.items():
        for y, rows in years.items():
            t = get(rows, "Citizenship status (citizen or foreigner)", "Total population", "Total", "Both Sexes", "Total")
            nf = get(rows, "Citizenship status (citizen or foreigner)", "Foreigner/Non-citizen", "Total", "Both Sexes", "Total")
            if t and nf is not None: put("foreigner", c, y, 100.0 * nf / t, 126)

    # ---- household size (table 50: age of head of household, household size)
    hh = collections.defaultdict(dict)
    HAGE = "Age of head of household or other reference member"
    for c, years in t50.items():
        for y, rows in years.items():
            rows = [r for r in rows if r.get(HAGE) == "Total"]
            if not rows: continue
            tot = get(rows, "Household size", "All households", "Total", None, None)
            if not tot: continue
            s = 0.0; n = 0.0
            for k, w in {"1 person": 1, "2 persons": 2, "3 persons": 3, "4 persons": 4, "5 persons": 5}.items():
                v = get(rows, "Household size", k, "Total", None, None)
                if v: s += v * w; n += v
            six = get(rows, "Household size", "6  persons and over", "Total", None, None) \
                or get(rows, "Household size", "6 persons and over", "Total", None, None)
            if six: s += six * 7; n += six
            if n: put("hhsize", c, y, s / n, 50)
            one = get(rows, "Household size", "1 person", "Total", None, None)
            if one is not None: put("hh1p", c, y, 100.0 * one / tot, 50)
            hh[c][y] = {"households": tot, "one": one, "sixplus": six}

    # ---- origins & religion
    AGG = {"AFRICA", "Asia", "Europe", "OCEANIA", "America, North", "America, South",
           "Total Foreign-born", "Unknown", "Not stated"}
    origin = collections.defaultdict(dict)
    for c, years in t44.items():
        for y, rows in years.items():
            t = get(rows, "Country of birth", "Total Foreign-born", "Total", "Both Sexes", "Total")
            if not t: continue
            items = [(r["Country of birth"], r["_v"]) for r in rows
                     if r["Sex"] == "Both Sexes" and r["Age"] == "Total" and r["Area"] == "Total"
                     and r["Country of birth"] not in AGG]
            items.sort(key=lambda x: -x[1])
            origin[c][y] = {"total": t, "top": items[:8]}

    religion = collections.defaultdict(dict)
    for c, years in t28.items():
        for y, rows in years.items():
            t = get(rows, "Religion", "Total", "Total", "Both Sexes", None)
            if not t: continue
            items = [(r["Religion"].strip(), r["_v"]) for r in rows
                     if r["Sex"] == "Both Sexes" and r["Area"] == "Total" and r["Religion"] != "Total"]
            items.sort(key=lambda x: -x[1])
            religion[c][y] = {"total": t, "items": items[:8]}

    return S, src, age_out, hh, origin, religion, rec, marbase

def main():
    S, src, age_out, hh, origin, religion, rec, marbase = build()
    data = {
        "countries": [{"c": c, "en": en, "ar": ar, "m49": m} for m, c, en, ar in COUNTRIES],
        "series": S, "src": src, "age": age_out, "hh": hh,
        "origin": origin, "religion": religion, "record": rec, "marbase": marbase,
    }
    with open(os.path.join(OUT, "data.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    print("indicators:", len(S))
    for k in sorted(S):
        cs = sorted(S[k]); ys = sum(len(S[k][c]) for c in cs)
        print(f"  {k:14s} countries={len(cs):2d} points={ys:3d}")
    print("age tables:", sum(len(v) for v in age_out.values()))
    print("QC:", dict(QC))
    for line in QCLOG[:50]: print("   ", line)

if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""Independent check: recompute 30 figures straight from the raw UN CSV files
with separate code, then compare them with what the rendered page prints."""
import csv, json, os, re, subprocess, sys, math

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "raw")

def rows(t):
    with open(os.path.join(RAW, "f%d.csv" % t), encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            y = (r.get("Year") or "").strip()
            v = (r.get("Value") or "").strip()
            if y.isdigit() and v:
                try:
                    yield r, int(y), float(v)
                except ValueError:
                    pass

def pick(t, country, year, **kw):
    for r, y, v in rows(t):
        if r["Country or Area"] != country or y != year: continue
        if not r["Record Type"].startswith("Census"): continue
        ok = True
        for k, want in kw.items():
            if (r.get(k) or "") != want: ok = False; break
        if ok: return v
    return None

def age_bins(t, country, year, sex="Both Sexes"):
    """Return list of (lo, hi, value) from a single record type, 5-year bands first."""
    best = None
    by = {}
    for r, y, v in rows(t):
        if r["Country or Area"] != country or y != year: continue
        if not r["Record Type"].startswith("Census"): continue
        if r["Area"] != "Total" or r["Sex"] != sex: continue
        by.setdefault(r["Record Type"], []).append((r["Age"], v))
    for rt, items in by.items():
        d = {}
        for a, v in items:
            a = a.strip()
            if a.endswith("+"):
                try: d[(int(a[:-1]), 999)] = v
                except ValueError: pass
            elif " - " in a:
                lo, hi = a.split(" - ")
                try: d[(int(lo), int(hi))] = v
                except ValueError: pass
        need = [(0, 4), (5, 9), (10, 14), (15, 19), (20, 24), (25, 29), (30, 34), (35, 39), (40, 44),
                (45, 49), (50, 54), (55, 59), (60, 64), (65, 69), (70, 74)]
        if all(k in d for k in need):
            out = [(lo, hi, d[(lo, hi)]) for lo, hi in need]
            tail = {k: v for k, v in d.items() if k[0] >= 75}
            pos = 75; tot = 0.0; got = False
            while pos <= 110:
                cands = [k for k in tail if k[0] == pos]
                if not cands: break
                k = max(cands, key=lambda x: x[1] - x[0])
                tot += tail[k]; got = True
                if k[1] >= 900: break
                pos = k[1] + 1
            if got: out.append((75, 999, tot))
            best = (out, rt)
            break
    return best

def med_age(bins, total):
    half = total / 2.0; cum = 0.0
    for lo, hi, v in bins:
        w = 5 if hi > 900 else hi - lo + 1
        if cum + v >= half: return lo + (half - cum) / v * w
        cum += v
    return None

CHECKS = []
def add(name, mine, key):
    CHECKS.append((name, mine, key))

# --- population (table 1)
for y in (1960, 1976, 1986, 1996, 2006, 2017):
    add("Egypt population %d" % y, pick(1, "Egypt", y, Area="Total", Sex="Both Sexes"), "pop|EG|%d" % y)
add("Saudi Arabia population 2022", pick(1, "Saudi Arabia", 2022, Area="Total", Sex="Both Sexes"), "pop|SA|2022")
add("Morocco population 2014", pick(1, "Morocco", 2014, Area="Total", Sex="Both Sexes"), "pop|MA|2014")
add("Jordan population 2015", pick(1, "Jordan", 2015, Area="Total", Sex="Both Sexes"), "pop|JO|2015")
add("Türkiye population 2021", pick(1, "Türkiye", 2021, Area="Total", Sex="Both Sexes"), "pop|TR|2021")
add("South Africa population 2022", pick(1, "South Africa", 2022, Area="Total", Sex="Both Sexes"), "pop|ZA|2022")
add("Kuwait population 2011", pick(1, "Kuwait", 2011, Area="Total", Sex="Both Sexes"), "pop|KW|2011")

# --- urban share (table 1)
for y in (1996, 2017):
    u = pick(1, "Egypt", y, Area="Urban", Sex="Both Sexes")
    t_ = pick(1, "Egypt", y, Area="Total", Sex="Both Sexes")
    add("Egypt urban share %d" % y, 100.0 * u / t_, "urbanshare|EG|%d" % y)

# --- sex ratio (table 1)
for y in (2006, 2017):
    m = pick(1, "Egypt", y, Area="Total", Sex="Male"); f = pick(1, "Egypt", y, Area="Total", Sex="Female")
    add("Egypt sex ratio %d" % y, 100.0 * m / f, "sexratio|EG|%d" % y)

# --- age structure (table 22)
for c, y in (("Egypt", 2006), ("Egypt", 2017), ("Saudi Arabia", 2022), ("Morocco", 2004), ("Türkiye", 2021)):
    got = age_bins(22, c, y)
    if not got: continue
    bins, rt = got
    total = pick(22, c, y, Area="Total", Sex="Both Sexes", Age="Total")
    u14 = sum(v for lo, hi, v in bins if hi <= 14)
    w15 = sum(v for lo, hi, v in bins if lo >= 15 and hi <= 64)
    o65 = sum(v for lo, hi, v in bins if lo >= 65)
    tag = {"Egypt": "EG", "Saudi Arabia": "SA", "Morocco": "MA", "Türkiye": "TR"}[c]
    add("%s share 0-14 %d" % (c, y), 100.0 * u14 / total, "pct014|%s|%d" % (tag, y))
    add("%s share 65+ %d" % (c, y), 100.0 * o65 / total, "pct65p|%s|%d" % (tag, y))
    add("%s dependency %d" % (c, y), 100.0 * (u14 + o65) / w15, "depratio|%s|%d" % (tag, y))
    add("%s median age %d" % (c, y), med_age(bins, total), "median_age|%s|%d" % (tag, y))

# --- illiteracy (table 31)
t_ = pick(31, "Egypt", 2017, Area="Total", Sex="Both Sexes", Age="10 +", Literacy="Total")
i_ = pick(31, "Egypt", 2017, Area="Total", Sex="Both Sexes", Age="10 +", Literacy="Illiterate")
add("Egypt illiteracy 2017", 100.0 * i_ / t_, "illit|EG|2017")
tf = pick(31, "Egypt", 2017, Area="Total", Sex="Female", Age="10 +", Literacy="Total")
iff = pick(31, "Egypt", 2017, Area="Total", Sex="Female", Age="10 +", Literacy="Illiterate")
add("Egypt female illiteracy 2017", 100.0 * iff / tf, "illit_f|EG|2017")
for c, y, tag in (("Algeria", 2008, "DZ"), ("Tunisia", 2004, "TN"), ("Morocco", 2004, "MA"), ("Türkiye", 2021, "TR")):
    a = pick(31, c, y, Area="Total", Sex="Both Sexes", Age="10 +", Literacy="Total")
    b = pick(31, c, y, Area="Total", Sex="Both Sexes", Age="10 +", Literacy="Illiterate")
    if a and b is not None: add("%s illiteracy %d" % (c, y), 100.0 * b / a, "illit|%s|%d" % (tag, y))

# --- marital: never married women 30-34 (table 23)
for c, y, tag in (("Egypt", 2017, "EG"), ("Morocco", 2014, "MA"), ("Jordan", 2004, "JO"), ("Türkiye", 2021, "TR")):
    a = pick(23, c, y, Area="Total", Sex="Female", Age="30 - 34", **{"Marital status": "Total"})
    b = pick(23, c, y, Area="Total", Sex="Female", Age="30 - 34", **{"Marital status": "Single (never married)"})
    if a and b is not None: add("%s never-married women 30-34 %d" % (c, y), 100.0 * b / a, "neverm_f3034|%s|%d" % (tag, y))

# --- household size (table 50, open band taken as 7)
for c, y, tag in (("State of Palestine", 2017, "PS"), ("South Africa", 2022, "ZA"), ("Saudi Arabia", 2022, "SA")):
    blocks = {}
    for r, yy, v in rows(50):
        if r["Country or Area"] != c or yy != y: continue
        if not r["Record Type"].startswith("Census"): continue
        if (r.get("Age of head of household or other reference member") or "") != "Total": continue
        if (r.get("Sex of reference person") or "") not in ("Total", ""): continue
        blocks.setdefault(r["Record Type"], []).append((r["Household size"], v))
    if blocks:
        items = list(blocks.values())[0]
        tot = None; s = 0.0
        for size, v in items:
            if size == "All households": tot = v
            elif size in ("1 person", "2 persons", "3 persons", "4 persons", "5 persons"):
                s += v * int(size[0])
            elif size.replace("  ", " ").startswith("6"):
                s += v * 7
        if tot: add("%s mean household size %d" % (c, y), s / tot, "hhsize|%s|%d" % (tag, y))

# --- non-citizens (table 126)
for c, y, tag in (("Saudi Arabia", 2022, "SA"), ("Kuwait", 2011, "KW"), ("Bahrain", 2020, "BH"), ("Qatar", 2020, "QA")):
    a = pick(126, c, y, Area="Total", Sex="Both Sexes", Age="Total", **{"Citizenship status (citizen or foreigner)": "Total population"})
    b = pick(126, c, y, Area="Total", Sex="Both Sexes", Age="Total", **{"Citizenship status (citizen or foreigner)": "Foreigner/Non-citizen"})
    if a and b is not None: add("%s non-citizens %d" % (c, y), 100.0 * b / a, "foreigner|%s|%d" % (tag, y))

def parse_num(s):
    s = s.strip().replace(",", "").replace("−", "-").replace("%", "")
    m = re.match(r"^-?\d+(\.\d+)?$", s)
    return float(s) if m else None

def main():
    url = "file://.?verify=1&lang=en"
    out = subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox",
                          "--virtual-time-budget=20000", "--dump-dom", url],
                         capture_output=True, text=True, timeout=110).stdout
    m = re.search(r'<pre id="verify-out">VERIFY (.*?)</pre>', out, re.S)
    if not m:
        print("NO VERIFY OUTPUT"); print(out[:600]); return 1
    page = json.loads(m.group(1))
    ok = 0; bad = []
    for name, mine, key in CHECKS:
        printed = page["series"].get(key)
        got = parse_num(printed) if printed is not None else None
        if mine is None or got is None:
            bad.append((name, mine, printed, "missing")); continue
        # the page prints rounded values: compare at the printed precision
        if abs(got - round(mine, 1)) <= 0.06 or abs(got - round(mine, 0)) <= 0.5 or abs(got - mine) <= 0.011:
            ok += 1
        else:
            bad.append((name, mine, got, "differs"))
    print("checked:", len(CHECKS), "agreed:", ok, "failed:", len(bad))
    for b in bad[:12]: print("  FAIL", b)
    json.dump({"checked": len(CHECKS), "agreed": ok, "failures": bad,
               "analyses_on_page": len(page["analyses"])},
              open(os.path.join(HERE, "..", "out", "verify.json"), "w"), ensure_ascii=False, indent=1)
    return 0 if not bad else 2

if __name__ == "__main__":
    sys.exit(main())

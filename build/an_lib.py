# -*- coding: utf-8 -*-
"""Shared helpers for the analysis generators."""
import json, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "..", "out", "data.json"), encoding="utf-8"))
S = D["series"]
AGE = D["age"]
HH = D["hh"]
ORIGIN = D["origin"]
RELIGION = D["religion"]
MARBASE = D.get("marbase", {})
CN = {c["c"]: c for c in D["countries"]}

TABNAME = {
    1: ("الجدول ١: السكان حسب الجنس والحضر/الريف", "Table 1: population by sex and urban/rural residence"),
    22: ("الجدول ٢٢: السكان حسب السن والجنس والحضر/الريف", "Table 22: population by age, sex and urban/rural residence"),
    23: ("الجدول ٢٣: الحالة الزواجية حسب السن والجنس", "Table 23: population by marital status, age and sex"),
    24: ("الجدول ٢٤: المولودون في الخارج", "Table 24: native and foreign-born population"),
    28: ("الجدول ٢٨: الدين", "Table 28: population by religion"),
    29: ("الجدول ٢٩: الالتحاق بالمدرسة", "Table 29: school attendance"),
    30: ("الجدول ٣٠: التحصيل التعليمي", "Table 30: educational attainment"),
    31: ("الجدول ٣١: القراءة والكتابة", "Table 31: literacy"),
    32: ("الجدول ٣٢: حالة النشاط الاقتصادي", "Table 32: activity status"),
    40: ("الجدول ٤٠: عدد الأطفال المولودين أحياء", "Table 40: children ever born alive"),
    44: ("الجدول ٤٤: المولودون في الخارج حسب بلد الميلاد", "Table 44: foreign-born by country of birth"),
    50: ("الجدول ٥٠: الأسر حسب حجمها", "Table 50: households by size"),
    126: ("الجدول ١٢٦: الجنسية", "Table 126: citizenship status"),
}

def n(c):
    """Country name in both languages."""
    return CN[c]["ar"], CN[c]["en"]

def yrs(ind, c):
    return sorted(S.get(ind, {}).get(c, {}), key=int)

def v(ind, c, y):
    return S.get(ind, {}).get(c, {}).get(str(y))

def latest(ind, c):
    ys = yrs(ind, c)
    return (int(ys[-1]), v(ind, c, ys[-1])) if ys else (None, None)

def earliest(ind, c):
    ys = yrs(ind, c)
    return (int(ys[0]), v(ind, c, ys[0])) if ys else (None, None)

def f0(x):
    return "—" if x is None else f"{x:,.0f}"

def f1(x):
    return "—" if x is None else f"{x:,.1f}"

def f2(x):
    return "—" if x is None else f"{x:,.2f}"

def sgn(x, d=1):
    if x is None: return "—"
    return ("+" if x >= 0 else "−") + f"{abs(x):,.{d}f}"

def pct(x, d=1):
    return "—" if x is None else f"{x:,.{d}f}%"

def cagr(a, b, years):
    if not a or not b or years <= 0: return None
    return ((b / a) ** (1.0 / years) - 1.0) * 100.0

def doubling(rate_pct):
    if not rate_pct or rate_pct <= 0: return None
    return math.log(2) / math.log(1 + rate_pct / 100.0)

def years_to(target, start, rate_pct):
    if not start or not target or not rate_pct or rate_pct <= 0: return None
    return math.log(target / start) / math.log(1 + rate_pct / 100.0)

def corr(xs, ys):
    n_ = len(xs)
    if n_ < 3: return None
    mx = sum(xs) / n_; my = sum(ys) / n_
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs); syy = sum((y - my) ** 2 for y in ys)
    if sxx <= 0 or syy <= 0: return None
    return sxy / math.sqrt(sxx * syy)

def gini(vals):
    a = sorted(v for v in vals if v is not None and v > 0)
    n_ = len(a)
    if n_ < 2: return None
    tot = sum(a)
    cum = 0.0
    for i, x in enumerate(a, 1): cum += i * x
    return (2 * cum) / (n_ * tot) - (n_ + 1) / n_

def median(vals):
    a = sorted(v for v in vals if v is not None)
    n_ = len(a)
    if not n_: return None
    m = n_ // 2
    return a[m] if n_ % 2 else (a[m - 1] + a[m]) / 2.0

def src(table, c, y, extra_ar="", extra_en=""):
    t_ar, t_en = TABNAME.get(table, ("", ""))
    a = f"{t_ar} — {CN[c]['ar']}، تعداد {y}"
    e = f"{t_en} — {CN[c]['en']}, census {y}"
    if extra_ar: a += " — " + extra_ar
    if extra_en: e += " — " + extra_en
    return a, e

SECS = [
    ("السكان والتعدادات", "Population and census rounds"),
    ("الجنس والسن", "Sex and age structure"),
    ("الإعالة والشيخوخة", "Dependency and ageing"),
    ("الحضر والريف", "Urban and rural"),
    ("القراءة والتعليم", "Literacy and education"),
    ("الزواج والأسرة", "Marriage and households"),
    ("العمل والخصوبة", "Work and fertility"),
    ("الهجرة والأجانب", "Migration and foreign presence"),
    ("مقارنات بين الدول", "Cross-country comparisons"),
    ("جودة البيانات والانقطاعات", "Data quality and breaks"),
]

ANA = []
CUR = [None]

def add(sec, t_ar, t_en, s_ar, s_en, figs, f_ar, f_en, a_ar, a_en, c_ar, c_en, prov_ar, prov_en, chart=None):
    ANA.append({
        "sec": sec, "t_ar": t_ar, "t_en": t_en, "s_ar": s_ar, "s_en": s_en,
        "figs": figs, "f_ar": f_ar, "f_en": f_en, "a_ar": a_ar, "a_en": a_en,
        "c_ar": c_ar, "c_en": c_en, "prov_ar": prov_ar, "prov_en": prov_en,
        "chart": chart, "c": CUR[0],
    })

# -*- coding: utf-8 -*-
"""Extra cross-country rankings and two labour/fertility comparisons."""
from an_lib import *

def rank_block(ind, sec, title_ar, title_en, unit_ar, unit_en, dec=1, top=5, note_ar="", note_en=""):
    rows = []
    for c in S.get(ind, {}):
        y, val = latest(ind, c)
        if val is not None: rows.append((c, y, val))
    if len(rows) < 5: return
    rows.sort(key=lambda r: -r[2])
    CUR[0] = rows[0][0]
    hi, lo = rows[0], rows[-1]
    med = median([r[2] for r in rows])
    fmt = (lambda x: f"{x:,.1f}") if dec == 1 else (lambda x: f"{x:,.2f}")
    add(sec, title_ar, title_en,
        f"الأعلى {CN[hi[0]]['ar']} {fmt(hi[2])} والأدنى {CN[lo[0]]['ar']} {fmt(lo[2])}، والوسيط {fmt(med)}",
        f"highest {CN[hi[0]]['en']} at {fmt(hi[2])}, lowest {CN[lo[0]]['en']} at {fmt(lo[2])}, median {fmt(med)}",
        [[CN[c]['ar'], CN[c]['en'], fmt(val), unit_ar, unit_en] for c, y, val in rows[:top]] +
        [["الوسيط", "Median", fmt(med), unit_ar, unit_en]],
        f"الترتيب بقيمة كل دولة في آخر تعداد لها؛ الوسيط = القيمة الوسطى بين {len(rows)} دولة = {fmt(med)}",
        f"ranked by each country's latest census; median across {len(rows)} countries = {fmt(med)}",
        note_ar or "السنوات مختلفة بين الدول، والترتيب يصف الفروق لا سنة واحدة.",
        note_en or "Years differ by country; the ranking describes differences, not one single year.",
        f"المدى من {fmt(lo[2])} إلى {fmt(hi[2])} يعني أن الفارق بين الطرفين {fmt(hi[2]-lo[2])} {unit_ar}، وهو أكبر من الفرق بين أي دولتين متجاورتين في الترتيب.",
        f"The range from {fmt(lo[2])} to {fmt(hi[2])} is {fmt(hi[2]-lo[2])} {unit_en} between the ends, wider than the gap between any two neighbours in the ranking.",
        "الجدول " + str(0) + "، آخر تعداد لكل دولة.",
        "Latest census of each country.")

def sec_extra():
    rank_block("pct65p", 8, "ترتيب الدول حسب نصيب المسنين (٦٥+)", "Countries ranked by the share aged 65+", "%", "%")
    rank_block("median_age", 8, "ترتيب الدول حسب السن الوسيط", "Countries ranked by median age", "سنة", "years")
    rank_block("pct014", 8, "ترتيب الدول حسب نصيب الأطفال (٠–١٤)", "Countries ranked by the share of children (0-14)", "%", "%")
    rank_block("ceb", 6, "ترتيب الدول حسب عدد الأطفال لكل امرأة", "Countries ranked by children per woman", "طفل", "children", dec=2)
    rank_block("attend614", 6, "ترتيب الدول حسب الالتحاق بالمدرسة (٦–١٤)", "Countries ranked by school attendance (6-14)", "%", "%")
    rank_block("sexratio", 8, "ترتيب الدول حسب نسبة النوع", "Countries ranked by sex ratio", "لكل ١٠٠ أنثى", "per 100 females")
    rank_block("tertiary", 8, "ترتيب الدول حسب نصيب التعليم العالي", "Countries ranked by tertiary education", "%", "%")
    rank_block("urbanshare", 8, "ترتيب الدول حسب نسبة التحضر", "Countries ranked by urban share", "%", "%")

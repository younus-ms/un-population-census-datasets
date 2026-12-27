# -*- coding: utf-8 -*-
"""Sections 4-7: urban/rural, literacy and education, marriage and households, work and fertility."""
from an_lib import *

def sec4():
    for c in sorted(S["urbanshare"]):
        CUR[0] = c
        ys = yrs("urbanshare", c)
        if len(ys) < 2: continue
        y0, y1 = int(ys[0]), int(ys[-1])
        u0, u1 = v("urbanshare", c, y0), v("urbanshare", c, y1)
        up0, up1 = v("urbanpop", c, y0), v("urbanpop", c, y1)
        na, ne = n(c)
        gu = cagr(up0, up1, y1 - y0); gt = cagr(v("pop", c, y0), v("pop", c, y1), y1 - y0)
        add(3, f"تحضر {na}: {y0} ← {y1}", f"Urbanisation in {ne}: {y0} → {y1}",
            f"نصيب الحضر {pct(u0)} ← {pct(u1)}؛ نمو الحضر {pct(gu,2)} سنوياً مقابل {pct(gt,2)} للسكان",
            f"urban share {pct(u0)} → {pct(u1)}; urban growth {pct(gu,2)} a year against {pct(gt,2)} overall",
            [["نصيب الحضر " + str(y0), f"Urban share {y0}", pct(u0), "", ""],
             ["نصيب الحضر " + str(y1), f"Urban share {y1}", pct(u1), "", ""],
             ["سكان الحضر " + str(y1), f"Urban population {y1}", f0(up1), "نسمة", "people"],
             ["نمو الحضر السنوي", "Urban annual growth", pct(gu, 2), "سنوياً", "per year"],
             ["نمو السكان السنوي", "Population annual growth", pct(gt, 2), "سنوياً", "per year"]],
            f"نصيب الحضر = (سكان الحضر ÷ إجمالي السكان) × 100 = ({f0(up1)} ÷ {f0(v('pop',c,y1))}) × 100 = {pct(u1)}",
            f"urban share = (urban ÷ total) × 100 = ({f0(up1)} ÷ {f0(v('pop',c,y1))}) × 100 = {pct(u1)}",
            "تعريف الحضر من تعداد لآخر؛ بعض الدول غيّرت تعريف الحضر بين الجولات، وهذا يظهر كانقطاع في السلسلة.",
            "The urban definition is the census's own; some countries changed it between rounds, which shows up as a break in the series.",
            f"{'ارتفع' if u1>u0 else 'انخفض'} نصيب الحضر {abs(u1-u0):.1f} نقطة، ونمو الحضر {'أسرع' if (gu or 0)>(gt or 0) else 'أبطأ'} من نمو السكان، أي أن {'التحضر يدفع النمو السكاني الحضري' if (gu or 0)>(gt or 0) else 'الهجرة إلى المدن لم تعد تكفي لتغذية النمو الحضري'}.",
            f"The urban share {'rose' if u1>u0 else 'fell'} by {abs(u1-u0):.1f} points, and urban growth is {'faster' if (gu or 0)>(gt or 0) else 'slower'} than overall growth, so {'urbanisation is driving urban growth' if (gu or 0)>(gt or 0) else 'rural-to-urban movement is no longer feeding urban growth'}.",
            *src(1, c, y1))
    rows = []
    for c in S["urbanshare"]:
        y, val = latest("urbanshare", c)
        if val is not None: rows.append((c, y, val))
    rows.sort(key=lambda r: -r[2])
    if len(rows) >= 4:
        CUR[0] = rows[0][0]
        hi, lo = rows[0], rows[-1]
        add(3, "أكثر وأقل الدول تحضراً في المنطقة",
            "The most and least urbanised countries in the region",
            f"{CN[hi[0]]['en']} {pct(hi[2])} مقابل {CN[lo[0]]['en']} {pct(lo[2])}",
            f"{CN[hi[0]]['en']} at {pct(hi[2])} against {CN[lo[0]]['en']} at {pct(lo[2])}",
            [["أعلى", "Highest", CN[hi[0]]['ar'], "سنة " + str(hi[1]), "year " + str(hi[1])],
             ["نصيبها", "Its share", pct(hi[2]), "", ""],
             ["أدنى", "Lowest", CN[lo[0]]['ar'], "سنة " + str(lo[1]), "year " + str(lo[1])],
             ["نصيبها", "Its share", pct(lo[2]), "", ""],
             ["المدى", "Range", sgn(hi[2] - lo[2]), "نقطة مئوية", "percentage points"]],
            f"المدى = أعلى نصيب − أدنى نصيب = {pct(hi[2])} − {pct(lo[2])} = {sgn(hi[2]-lo[2])} نقطة",
            f"range = highest − lowest = {pct(hi[2])} − {pct(lo[2])} = {sgn(hi[2]-lo[2])} points",
            "المقارنة بين تعريفات حضر وطنية مختلفة، فالفارق يعكس التعريف بقدر ما يعكس الواقع.",
            "The comparison spans different national urban definitions, so part of the gap is definitional.",
            f"المدى {abs(hi[2]-lo[2]):.1f} نقطة يعني أن سياسة سكنية واحدة لا تصلح للمنطقة كلها: الدول في طرفي المدى تحتاج أدوات مختلفة تماماً.",
            f"A {abs(hi[2]-lo[2]):.1f} point range means one housing policy cannot serve the whole region: the two ends need different instruments.",
            "الجدول ١، آخر تعداد لكل دولة.",
            "Table 1, latest census of each country.")

def sec5():
    for c in sorted(S["illit"]):
        CUR[0] = c
        y, val = latest("illit", c)
        if val is None: continue
        gf = v("illit_f", c, y); gm = v("illit_m", c, y); gap = v("illit_gap", c, y) or 0.0
        yv = v("illit1524", c, y)
        na, ne = n(c)
        add(4, f"الأمية بين ١٠+ في {na} ({y})", f"Illiteracy at ages 10+ in {ne} ({y})",
            f"{pct(val)} أميّون؛ النساء {pct(gf)} والرجال {pct(gm)}، بفارق {f1(gap)} نقطة",
            f"{pct(val)} illiterate; women {pct(gf)} and men {pct(gm)}, a gap of {f1(gap)} points",
            [["الأمية ١٠+", "Illiteracy 10+", pct(val), "", ""],
             ["بين الإناث", "Among females", pct(gf), "", ""],
             ["بين الذكور", "Among males", pct(gm), "", ""],
             ["فارق النوع", "Sex gap", sgn(gap), "نقطة مئوية", "percentage points"],
             ["الأمية ١٥–٢٤", "Illiteracy 15-24", pct(yv), "", ""]],
            f"نسبة الأمية = (عدد الأميين ١٠+ ÷ سكان ١٠+) × 100 = {pct(val)}؛ الفارق = أمية الإناث − أمية الذكور = {f1(gap)}",
            f"illiteracy = (illiterate 10+ ÷ population 10+) × 100 = {pct(val)}; gap = female − male = {f1(gap)}",
            "الأمية كما يعرّفها التعداد (القدرة على القراءة والكتابة)، ولا تشمل من يعرف القراءة بلا كتابة.",
            "Illiteracy as the census defines it (ability to read and write); it does not separate reading from writing.",
            f"الفارق {f1(gap)} نقطة يعني أن {'النساء يحملن العبء الأكبر' if gap > 0 else 'الرجال أعلى أمية' if gap < 0 else 'الجنسان متساويان'}، وأمية الشباب {pct(yv)} تقول إن المشكلة {'تتراجع بسرعة' if (yv or 0) < val else 'لا تتراجع'}.",
            f"The {f1(gap)} point gap means {'women carry most of the burden' if gap > 0 else 'men are more illiterate' if gap < 0 else 'the sexes are level'}, and youth illiteracy at {pct(yv)} shows the problem is {'receding fast' if (yv or 0) < val else 'not receding'}.",
            *src(31, c, y))
    for c in sorted(S["illit"]):
        CUR[0] = c
        ys = yrs("illit", c)
        if len(ys) < 2: continue
        y0, y1 = int(ys[0]), int(ys[-1])
        a0, a1 = v("illit", c, y0), v("illit", c, y1)
        na, ne = n(c)
        drop = a0 - a1; per_year = drop / (y1 - y0)
        add(4, f"تراجع الأمية في {na}: {y0} ← {y1}", f"Decline of illiteracy in {ne}: {y0} → {y1}",
            f"من {pct(a0)} إلى {pct(a1)}، أي {f2(per_year)} نقطة سنوياً",
            f"from {pct(a0)} to {pct(a1)}, or {f2(per_year)} points a year",
            [["الأمية " + str(y0), f"Illiteracy {y0}", pct(a0), "", ""],
             ["الأمية " + str(y1), f"Illiteracy {y1}", pct(a1), "", ""],
             ["الانخفاض", "Fall", f1(drop), "نقطة مئوية", "percentage points"],
             ["سنوياً", "Per year", f2(per_year), "نقطة", "points"]],
            f"الانخفاض السنوي = ({pct(a0)} − {pct(a1)}) ÷ {y1-y0} = {f2(per_year)} نقطة في السنة",
            f"annual fall = ({pct(a0)} − {pct(a1)}) ÷ {y1-y0} = {f2(per_year)} points a year",
            "السنتان تعداديتان فعليتان، والفارق بينهما قد يشمل تغيّراً في سؤال الأمية أو في سن الأساس.",
            "Both years are actual censuses; the gap may include a change in the literacy question or its base age.",
            f"بمعدل {f2(per_year)} نقطة سنوياً تحتاج {na} نحو {f1(a1/per_year) if per_year>0 else '—'} سنة للوصول إلى أمية صفرية إن استمر المسار، وهو ما لا يحدث عادة لأن الأمية تتركز في الفئات الأكبر سناً.",
            f"At {f2(per_year)} points a year, {ne} would need about {f1(a1/per_year) if per_year>0 else '—'} years to reach zero illiteracy if the path held, which it rarely does because illiteracy concentrates among older cohorts.",
            *src(31, c, y1))
    for c in sorted(S["tertiary"]):
        CUR[0] = c
        y, val = latest("tertiary", c)
        if val is None: continue
        na, ne = n(c)
        add(4, f"حاملو التعليم العالي بين ١٥+ في {na} ({y})", f"Tertiary-educated share at 15+ in {ne} ({y})",
            f"{pct(val)} من السكان ١٥+ لديهم تعليم جامعي أو أعلى",
            f"{pct(val)} of the population aged 15+ hold tertiary education or above",
            [["تعليم عالٍ", "Tertiary", pct(val), "", ""],
             ["بلا تعليم", "No education", pct(v("noedu", c, y)), "", ""],
             ["ثانوي فأعلى", "Secondary or above", pct(v("secplus", c, y)), "", ""],
             ["تعليم عالٍ للإناث", "Tertiary, females", pct(v("tertiary_f", c, y)), "", ""]],
            f"النصيب = (حاملو التعليم العالي ÷ سكان ١٥+) × 100 = {pct(val)}",
            f"share = (tertiary holders ÷ population 15+) × 100 = {pct(val)}",
            "التصنيف يتبع ISCED كما ورد في التعداد؛ الدول التي استخدمت ISCED 1997 أو 2011 تُقارن بعد تجميع المستويات ٥ و٦.",
            "The classification follows ISCED as reported; countries using ISCED 1997 or 2011 are compared after merging levels 5 and 6.",
            f"مع {pct(v('noedu', c, y))} بلا تعليم و{pct(val)} بتعليم عالٍ، الفجوة بين الطرفين {abs((v('noedu',c,y) or 0)-val):.1f} نقطة تحدد حجم سوق العمل غير الماهر.",
            f"With {pct(v('noedu', c, y))} with no education and {pct(val)} with tertiary, the {abs((v('noedu',c,y) or 0)-val):.1f} point gap sets the size of the unskilled labour pool.",
            *src(30, c, y))
    rows = []
    for c in S["illit"]:
        y, val = latest("illit", c)
        if val is not None: rows.append((c, y, val))
    rows.sort(key=lambda r: -r[2])
    if len(rows) >= 4:
        CUR[0] = rows[0][0]
        hi, lo = rows[0], rows[-1]
        add(4, "أعلى وأدنى أمية بين الدول في آخر تعداد",
            "Highest and lowest illiteracy across countries at their latest census",
            f"{CN[hi[0]]['en']} {pct(hi[2])} ({hi[1]}) مقابل {CN[lo[0]]['en']} {pct(lo[2])} ({lo[1]})",
            f"{CN[hi[0]]['en']} {pct(hi[2])} ({hi[1]}) against {CN[lo[0]]['en']} {pct(lo[2])} ({lo[1]})",
            [["أعلى أمية", "Highest", CN[hi[0]]['ar'], "سنة " + str(hi[1]), "year " + str(hi[1])],
             ["قيمتها", "Its value", pct(hi[2]), "", ""],
             ["أدنى أمية", "Lowest", CN[lo[0]]['ar'], "سنة " + str(lo[1]), "year " + str(lo[1])],
             ["قيمتها", "Its value", pct(lo[2]), "", ""],
             ["النسبة بينهما", "Ratio", f1(hi[2]/lo[2]) if lo[2] else "—", "مرة", "times"]],
            f"النسبة = {pct(hi[2])} ÷ {pct(lo[2])} = {f1(hi[2]/lo[2]) if lo[2] else '—'} مرة",
            f"ratio = {pct(hi[2])} ÷ {pct(lo[2])} = {f1(hi[2]/lo[2]) if lo[2] else '—'} times",
            "السنوات مختلفة بين الدول، والأمية تتراجع مع الوقت، فالدول الأقدم تعداداً تظهر أسوأ مما هي الآن.",
            "Years differ, and illiteracy falls over time, so countries with older censuses look worse than they are today.",
            f"الفارق بين الطرفين {f1(hi[2]-lo[2])} نقطة مئوية، وهو أكبر من أي فرق داخلي بين محافظات أي دولة في هذه المجموعة.",
            f"The {f1(hi[2]-lo[2])} point gap between the two ends is larger than any within-country spread in this group.",
            "الجدول ٣١، آخر تعداد لكل دولة.",
            "Table 31, latest census of each country.")

def sec6():
    for c in sorted(S["neverm_f3034"]):
        CUR[0] = c
        ys = yrs("neverm_f3034", c)
        y1 = int(ys[-1]); val = v("neverm_f3034", c, y1)
        if val is None: continue
        y0 = int(ys[0]); v0 = v("neverm_f3034", c, y0) if len(ys) > 1 else None
        na, ne = n(c)
        add(5, f"النساء ٣٠–٣٤ غير المتزوجات في {na} ({y1})",
            f"Never-married women aged 30-34 in {ne} ({y1})",
            f"{pct(val)} منهن لم يتزوجن قط" + (f"، مقابل {pct(v0)} في {y0}" if v0 is not None else ""),
            f"{pct(val)} have never married" + (f", against {pct(v0)} in {y0}" if v0 is not None else ""),
            [["نسبة غير المتزوجات ٣٠–٣٤", "Never married, 30-34", pct(val), "", ""],
             ["سنة التعداد", "Census year", str(y1), "", ""],
             ["في " + str(y0) if v0 is not None else "—", f"In {y0}" if v0 is not None else "—", pct(v0), "", ""],
             ["التغيّر", "Change", sgn(val - v0) if v0 is not None else "—", "نقطة", "points"]],
            f"النسبة = (غير المتزوجات ٣٠–٣٤ ÷ إجمالي النساء ٣٠–٣٤) × 100 = {pct(val)}",
            f"share = (never-married women 30-34 ÷ all women 30-34) × 100 = {pct(val)}",
            "المقام هو كل النساء في الفئة العمرية كما وردت في جدول الحالة الزواجية، بلا استثناء من لم يعلن حالته.",
            "The denominator is all women in the age band as the marital-status table reports them, including non-response in the total.",
            f"{'ارتفاع' if (v0 is not None and val>v0) else 'انخفاض' if v0 is not None else 'مستوى'} النسبة يشير إلى {'تأخر سن الزواج الأول' if (v0 is not None and val>v0) else 'استقرار أو تبكير في الزواج' if v0 is not None else 'حالة قابلة للمقارنة مع الدول الأخرى'}، وهو مؤشر مباشر على الخصوبة المستقبلية.",
            f"The {'rise' if (v0 is not None and val>v0) else 'fall' if v0 is not None else 'level'} points to {'later first marriage' if (v0 is not None and val>v0) else 'stable or earlier marriage' if v0 is not None else 'a level comparable across countries'}, a direct signal for future fertility.",
            *src(23, c, y1, "فئة ٣٠–٣٤ لها نفس المقام في كل الجولات", "the 30-34 band keeps the same denominator across rounds"))
    for c in sorted(S["neverm_f"]):
        CUR[0] = c
        y, val = latest("neverm_f", c)
        if val is None: continue
        vm = v("neverm_m", c, y)
        na, ne = n(c)
        base = MARBASE.get(c, {}).get(str(y), "—")
        add(5, f"فارق النوع في الزواج الأول في {na} ({y})",
            f"Sex gap in never-marriage in {ne} ({y})",
            f"الرجال غير المتزوجين {pct(vm)} مقابل النساء {pct(val)} (سن الأساس {base})",
            f"never-married men {pct(vm)} against women {pct(val)} (base age {base})",
            [["غير المتزوجين (رجال)", "Never married, men", pct(vm), "", ""],
             ["غير المتزوجات (نساء)", "Never married, women", pct(val), "", ""],
             ["الفارق", "Gap", sgn((vm or 0) - (val or 0)), "نقطة", "points"],
             ["سن الأساس", "Base age", base, "", ""]],
            f"الفارق = نسبة الرجال − نسبة النساء = {pct(vm)} − {pct(val)} = {sgn((vm or 0)-(val or 0))} نقطة",
            f"gap = men − women = {pct(vm)} − {pct(val)} = {sgn((vm or 0)-(val or 0))} points",
            f"المقام هو مجموع السكان في جدول الحالة الزواجية، وسن الأساس في هذا التعداد {base} وليس ١٥+ بالضرورة.",
            f"The denominator is the marital-status table's own universe, whose base age in this census is {base}, not necessarily 15+.",
            f"فارق {abs((vm or 0)-(val or 0)):.1f} نقطة يعني أن {'الرجال يتزوجون متأخراً أكثر من النساء' if (vm or 0)>(val or 0) else 'النساء يتزوجن متأخراً أكثر من الرجال'}، وهو ما يفسر جزءاً من فجوة السن عند الزواج.",
            f"A {abs((vm or 0)-(val or 0)):.1f} point gap means {'men stay unmarried longer than women' if (vm or 0)>(val or 0) else 'women stay unmarried longer than men'}, which explains part of the age gap at marriage.",
            *src(23, c, y))
    for c in sorted(S["widowed_f"]):
        CUR[0] = c
        y, val = latest("widowed_f", c)
        if val is None: continue
        na, ne = n(c)
        add(5, f"الترمّل بين النساء في {na} ({y})", f"Widowhood among women in {ne} ({y})",
            f"{pct(val)} من النساء في سن الأساس أرامل، مقابل {pct(v('widowed', c, y))} للسكان كلهم",
            f"{pct(val)} of women at the base age are widowed, against {pct(v('widowed', c, y))} for both sexes",
            [["ترمّل النساء", "Widowed women", pct(val), "", ""],
             ["ترمّل الجنسين", "Widowed, both sexes", pct(v("widowed", c, y)), "", ""],
             ["طلاق الجنسين", "Divorced, both sexes", pct(v("divorced", c, y)), "", ""],
             ["سن الأساس", "Base age", MARBASE.get(c, {}).get(str(y), "—"), "", ""]],
            f"نسبة الترمّل = (الأرامل ÷ سكان سن الأساس) × 100 = {pct(val)} للنساء",
            f"widowhood = (widowed ÷ base population) × 100 = {pct(val)} for women",
            "الفارق بين الجنسين يعكس فارق العمر عند الزواج وطول عمر النساء، وليس سبباً واحداً.",
            "The sex gap reflects the age gap at marriage and longer female life expectancy, not a single cause.",
            f"{pct(val)} أرامل يعني أن نحو {f0(val/100*(v('female',c,y) or 0))} امرأة في هذا المجتمع تعيش بلا زوج، وهو حجم سوق للرعاية الاجتماعية لا يظهر في إحصاءات الزواج.",
            f"{pct(val)} widowed implies roughly {f0(val/100*(v('female',c,y) or 0))} women living without a spouse, a care market invisible in marriage statistics.",
            *src(23, c, y))
    for c in sorted(S["hhsize"]):
        CUR[0] = c
        ys = yrs("hhsize", c)
        y1 = int(ys[-1]); val = v("hhsize", c, y1)
        y0 = int(ys[0]); v0 = v("hhsize", c, y0)
        na, ne = n(c)
        add(5, f"متوسط حجم الأسرة في {na}: {y0} ← {y1}", f"Average household size in {ne}: {y0} → {y1}",
            f"من {f2(v0)} إلى {f2(val)} فرداً للأسرة" + (f"، أي {sgn(val-v0,2)}" if y1 != y0 else ""),
            f"from {f2(v0)} to {f2(val)} people per household" + (f", a change of {sgn(val-v0,2)}" if y1 != y0 else ""),
            [["متوسط الحجم " + str(y0), f"Mean size {y0}", f2(v0), "فرد", "people"],
             ["متوسط الحجم " + str(y1), f"Mean size {y1}", f2(val), "فرد", "people"],
             ["أسر فرد واحد " + str(y1), f"One-person households {y1}", pct(v("hh1p", c, y1)), "", ""],
             ["عدد الأسر " + str(y1), f"Households {y1}", f0(HH.get(c, {}).get(str(y1), {}).get("households")), "أسرة", "households"]],
            f"المتوسط = (١×أسر فرد + ٢×أسر فردين + … + ٧×أسر ٦ فأكثر) ÷ إجمالي الأسر = {f2(val)}",
            f"mean = (1×one-person + 2×two-person + … + 7×six-or-more) ÷ all households = {f2(val)}",
            "فئة «٦ أفراد فأكثر» مفتوحة وتُقدَّر بـ٧ أفراد؛ لو كان المتوسط الحقيقي للفئة أعلى لارتفع المتوسط الكلي قليلاً.",
            "The open '6 or more' band is taken as 7 people; a higher true mean for that band would raise the overall mean slightly.",
            f"{'تراجع' if val<v0 else 'ارتفاع'} حجم الأسرة {abs(val-v0):.2f} فرد يعني {'أسراً أصغر وطلباً أكبر على المساكن' if val<v0 else 'أسراً أكبر وضغطاً أكبر على المسكن الواحد'}؛ وعدد الأسر {f0(HH.get(c,{}).get(str(y1),{}).get('households'))} هو وحدة الطلب الحقيقية على السكن، لا عدد السكان.",
            f"A {abs(val-v0):.2f} person {'fall' if val<v0 else 'rise'} means {'smaller households and more dwellings needed' if val<v0 else 'larger households and more crowding per dwelling'}; the {f0(HH.get(c,{}).get(str(y1),{}).get('households'))} households, not the population, are the real unit of housing demand.",
            *src(50, c, y1))

def sec7():
    for c in sorted(S["lfpr"]):
        CUR[0] = c
        y, val = latest("lfpr", c)
        if val is None: continue
        fm = v("lfpr_f", c, y); mm = v("lfpr_m", c, y)
        na, ne = n(c)
        add(6, f"المشاركة في قوة العمل في {na} ({y})", f"Labour force participation in {ne} ({y})",
            f"{pct(val)} من السكان ١٥+؛ الرجال {pct(mm)} والنساء {pct(fm)}",
            f"{pct(val)} of the population 15+; men {pct(mm)} and women {pct(fm)}",
            [["المشاركة الكلية", "Overall participation", pct(val), "", ""],
             ["الرجال", "Men", pct(mm), "", ""],
             ["النساء", "Women", pct(fm), "", ""],
             ["فجوة النوع", "Sex gap", f1((mm or 0) - (fm or 0)), "نقطة", "points"],
             ["البطالة", "Unemployment", pct(v("unemp", c, y)), "", ""]],
            f"المشاركة = (قوة العمل ÷ السكان ١٥+) × 100 = {pct(val)}؛ الفجوة = {pct(mm)} − {pct(fm)} = {f1((mm or 0)-(fm or 0))} نقطة",
            f"participation = (labour force ÷ population 15+) × 100 = {pct(val)}; gap = {pct(mm)} − {pct(fm)} = {f1((mm or 0)-(fm or 0))} points",
            "قوة العمل تشمل المشتغلين والمتعطلين الباحثين عن عمل كما عرّفها التعداد، ولا تشمل من يعمل بلا أجر بشكل غير منتظم.",
            "The labour force covers the employed plus those actively seeking work as the census defines them; irregular unpaid work may be missed.",
            f"فجوة {f1((mm or 0)-(fm or 0))} نقطة بين الرجال والنساء تعني أن {'ثلثي الطلب على الوظائف يأتي من نصف السكان فقط' if (fm or 0) < 40 else 'النساء قريبات من نصف قوة العمل'}، وهو ما يحدد حجم سوق العمل الفعلي.",
            f"A {f1((mm or 0)-(fm or 0))} point gap means {'two-thirds of job demand comes from only half the population' if (fm or 0) < 40 else 'women are close to half the labour force'}, which sets the real size of the job market.",
            *src(32, c, y))
    for c in sorted(S["ceb"]):
        CUR[0] = c
        ys = yrs("ceb", c)
        y1 = int(ys[-1]); val = v("ceb", c, y1)
        y0 = int(ys[0]); v0 = v("ceb", c, y0)
        na, ne = n(c)
        add(6, f"عدد الأطفال لكل امرأة في {na} ({y1})", f"Children per woman in {ne} ({y1})",
            f"{f2(val)} طفل لكل امرأة ١٥+" + (f"، مقابل {f2(v0)} في {y0}" if y1 != y0 else ""),
            f"{f2(val)} children per woman aged 15+" + (f", against {f2(v0)} in {y0}" if y1 != y0 else ""),
            [["أطفال لكل امرأة", "Children per woman", f2(val), "", ""],
             ["في " + str(y0), f"In {y0}", f2(v0), "", ""],
             ["التغيّر", "Change", sgn(val - v0, 2), "طفل", "children"],
             ["سنة التعداد", "Census year", str(y1), "", ""]],
            f"المتوسط = (مجموع الأطفال المولودين أحياء للنساء ١٥+ ÷ عدد النساء ١٥+) = {f2(val)}",
            f"mean = (total children ever born to women 15+ ÷ women 15+) = {f2(val)}",
            "هذا متوسط تراكمي لكل الأعمار وليس معدل خصوبة سنوياً؛ يتأثر بتوزيع الأعمار ولا يقيس الخصوبة الحالية.",
            "This is a lifetime cumulative average for all ages, not an annual fertility rate; it depends on the age structure and does not measure current fertility.",
            f"{f2(val)} طفل لكل امرأة يعني أن الجيل القادم {'أكبر' if val > 2.1 else 'أصغر'} من الجيل الحالي إذا تكرر النمط؛ والفارق عن ٢.١ هو مسافة الاقتراب من مستوى الإحلال.",
            f"{f2(val)} children per woman means the next generation would be {'larger' if val > 2.1 else 'smaller'} than this one if the pattern repeated; the distance from 2.1 is the distance from replacement.",
            *src(40, c, y1))
    for c in sorted(S["attend614"]):
        CUR[0] = c
        y, val = latest("attend614", c)
        if val is None: continue
        na, ne = n(c)
        add(6, f"الالتحاق بالمدرسة بين ٦ و١٤ سنة في {na} ({y})",
            f"School attendance at ages 6-14 in {ne} ({y})",
            f"{pct(val)} من الأطفال في سن التعليم الأساسي ملتحقون بالمدرسة",
            f"{pct(val)} of children of basic-education age are attending school",
            [["نسبة الالتحاق ٦–١٤", "Attendance 6-14", pct(val), "", ""],
             ["غير الملتحقين", "Not attending", pct(100 - val), "", ""],
             ["سنة التعداد", "Census year", str(y), "", ""]],
            f"نسبة الالتحاق = (الملتحقون ٦–١٤ ÷ مجموع الأطفال ٦–١٤) × 100 = {pct(val)}",
            f"attendance = (attending 6-14 ÷ all children 6-14) × 100 = {pct(val)}",
            "الالتحاق يعني حضور أي تعليم نظامي في تاريخ التعداد، ولا يقول شيئاً عن الانتظام أو جودة التعليم.",
            "Attendance means enrolment in any formal education at the census date; it says nothing about regularity or quality.",
            f"{pct(100-val)} خارج المدرسة في سن الأساس يعني نحو {f0((100-val)/100*1)} لكل مائة طفل، وهو ما يتراكم ليصبح أمية كبار في الجيل التالي.",
            f"{pct(100-val)} out of school at basic-education age means about {f0(100-val)} children in every thousand, which accumulates into adult illiteracy in the next generation.",
            *src(29, c, y))

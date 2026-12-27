# -*- coding: utf-8 -*-
"""Sections 8-10: migration and foreign presence, cross-country comparisons, data quality."""
from an_lib import *

def sec8():
    for c in sorted(S["foreigner"]):
        CUR[0] = c
        ys = yrs("foreigner", c)
        y1 = int(ys[-1]); val = v("foreigner", c, y1)
        y0 = int(ys[0]); v0 = v("foreigner", c, y0) if y1 != y0 else None
        na, ne = n(c)
        add(7, f"غير المواطنين في {na} ({y1})", f"Non-citizens in {ne} ({y1})",
            f"{pct(val)} من السكان غير مواطنين" + (f"، مقابل {pct(v0)} في {y0}" if v0 is not None else ""),
            f"{pct(val)} of the population are non-citizens" + (f", against {pct(v0)} in {y0}" if v0 is not None else ""),
            [["غير المواطنين " + str(y1), f"Non-citizens {y1}", pct(val), "", ""],
             ["في " + str(y0) if v0 is not None else "—", f"In {y0}" if v0 is not None else "—", pct(v0), "", ""],
             ["التغيّر", "Change", sgn(val - v0) if v0 is not None else "—", "نقطة", "points"],
             ["سكان البلد " + str(y1), f"Population {y1}", f0(v("pop", c, y1)), "نسمة", "people"]],
            f"النسبة = (غير المواطنين ÷ إجمالي السكان) × 100 = {pct(val)}",
            f"share = (non-citizens ÷ total population) × 100 = {pct(val)}",
            "الجنسية كما أعلنها التعداد؛ من يحمل جنسية مزدوجة يُحسب مرة واحدة، ومن لم يعلن يُستبعد من البسط ويبقى في المقام.",
            "Citizenship as declared; dual nationals are counted once, and non-response is excluded from the numerator but kept in the denominator.",
            f"{pct(val)} يعني أن {f0(val/100*(v('pop',c,y1) or 0))} شخصاً في {na} لا يحملون جنسيتها؛ وهذه نسبة تُحدد سوق العمل والسياسة السكانية أكثر من أي مؤشر آخر.",
            f"{pct(val)} means {f0(val/100*(v('pop',c,y1) or 0))} people in {ne} do not hold its citizenship, a ratio that shapes labour and population policy more than any other indicator here.",
            *src(126, c, y1))
    for c in sorted(ORIGIN):
        CUR[0] = c
        for y in sorted(ORIGIN[c]):
            d = ORIGIN[c][y]
            top = d["top"][:3]
            if not top: continue
            na, ne = n(c)
            share1 = 100.0 * top[0][1] / d["total"] if d["total"] else None
            add(7, f"أكبر مصادر المولودين في الخارج في {na} ({y})",
                f"Largest origins of the foreign-born in {ne} ({y})",
                f"{top[0][0]} أولاً بـ{pct(share1)} من المولودين في الخارج ({f0(d['total'])} شخصاً)",
                f"{top[0][0]} leads with {pct(share1)} of the foreign-born ({f0(d['total'])} people)",
                [["إجمالي المولودين في الخارج", "Total foreign-born", f0(d["total"]), "نسمة", "people"]] +
                [[f"المصدر {i+1}: {nm}", f"Origin {i+1}: {nm}", f0(val), "نسمة", "people"] for i, (nm, val) in enumerate(top)],
                f"النصيب = (المولودون في {top[0][0]} ÷ إجمالي المولودين في الخارج) × 100 = {pct(share1)}",
                f"share = (born in {top[0][0]} ÷ total foreign-born) × 100 = {pct(share1)}",
                "التصنيف ببلد الميلاد كما ورد، ويستثني المجاميع الإقليمية (أفريقيا، آسيا، أوروبا) من الترتيب.",
                "Classified by country of birth as reported; regional aggregates (Africa, Asia, Europe) are excluded from the ranking.",
                f"تركز {pct(share1)} من المولودين في الخارج في بلد واحد يعني أن سياسة الاندماج في {na} تتعامل عملياً مع جالية واحدة، لا مع هجرة متنوعة.",
                f"With {pct(share1)} of the foreign-born from one country, integration policy in {ne} deals in practice with a single community, not a diverse inflow.",
                *src(44, c, y))
    for c in sorted(RELIGION):
        CUR[0] = c
        for y in sorted(RELIGION[c]):
            d = RELIGION[c][y]
            items = d["items"][:4]
            if len(items) < 2: continue
            na, ne = n(c)
            s1 = 100.0 * items[0][1] / d["total"] if d["total"] else None
            add(7, f"التركيب الديني في {na} ({y})", f"Religious composition in {ne} ({y})",
                f"{items[0][0]} {pct(s1)} من السكان",
                f"{items[0][0]} at {pct(s1)} of the population",
                [[nm, nm, pct(100.0 * val / d["total"] if d["total"] else None), "", ""] for nm, val in items] +
                [["إجمالي السكان", "Total population", f0(d["total"]), "نسمة", "people"]],
                f"النصيب = (عدد أتباع الدين ÷ إجمالي السكان) × 100؛ أكبر مجموعة = {pct(s1)}",
                f"share = (adherents ÷ total population) × 100; largest group = {pct(s1)}",
                "الأرقام كما أعلنها التعداد؛ بعض الدول لا تدرج سؤال الدين أصلاً، وهذه الدول لا تظهر هنا.",
                "Figures as the census reports them; some countries do not ask about religion at all and do not appear here.",
                f"تركيز {pct(s1)} في مجموعة واحدة يعني أن أي سياسة تخص الزواج أو الأعياد أو التعليم الديني تخص الأغلبية وحدها تقريباً، وأن حماية الأقليات مسألة عددية صغيرة لكنها سياسية كبيرة.",
                f"With {pct(s1)} in one group, policy on marriage, holidays or religious education concerns almost only the majority, while minority protection is numerically small but politically large.",
                *src(28, c, y))

def sec9():
    # correlation: median age vs urban share
    xs = []; ys = []; pairs = []
    for c in S["median_age"]:
        y1, a = latest("median_age", c)
        y2, b = latest("urbanshare", c)
        if a is None or b is None: continue
        xs.append(a); ys.append(b); pairs.append((c, a, b))
    r = corr(xs, ys)
    if r is not None:
        CUR[0] = "EG"
        add(8, "علاقة السن الوسيط بنسبة التحضر بين الدول",
            "The link between median age and urbanisation across countries",
            f"معامل الارتباط {f2(r)} بين السن الوسيط ونصيب الحضر في {len(pairs)} دولة",
            f"correlation of {f2(r)} between median age and urban share across {len(pairs)} countries",
            [["عدد الدول", "Countries", str(len(pairs)), "", ""],
             ["معامل الارتباط", "Correlation", f2(r), "", ""],
             ["مربع الارتباط", "R squared", f2(r * r), "", ""],
             ["أعلى سن وسيط", "Highest median age", f1(max(xs)), "سنة", "years"],
             ["أدنى سن وسيط", "Lowest median age", f1(min(xs)), "سنة", "years"]],
            f"r = Σ((x−x̄)(y−ȳ)) ÷ √(Σ(x−x̄)² × Σ(y−ȳ)²) = {f2(r)}",
            f"r = Σ((x−x̄)(y−ȳ)) ÷ √(Σ(x−x̄)² × Σ(y−ȳ)²) = {f2(r)}",
            "الارتباط بين الدول في سنة مختلفة لكل دولة، ولا يعني أن التحضر يسبب الشيخوخة.",
            "A cross-country correlation using each country's own latest census; it does not imply that urbanisation causes ageing.",
            f"{'ارتباط قوي' if abs(r) > 0.7 else 'ارتباط متوسط' if abs(r) > 0.4 else 'ارتباط ضعيف'} يفسر {pct(100*r*r)} من التباين فقط، أي أن التحضر وحده {'لا يكفي' if abs(r) < 0.8 else 'يفسر معظم'} الفروق في الأعمار.",
            f"A {'strong' if abs(r) > 0.7 else 'moderate' if abs(r) > 0.4 else 'weak'} correlation explains only {pct(100*r*r)} of the variance, so urbanisation alone {'cannot explain' if abs(r) < 0.8 else 'explains most of'} the age differences.",
            "الجدولان ١ و٢٢، آخر تعداد لكل دولة.",
            "Tables 1 and 22, latest census of each country.")
    # population concentration
    vals = []
    for c in S["pop"]:
        y, val = latest("pop", c)
        if val: vals.append((c, val))
    if len(vals) >= 5:
        CUR[0] = "EG"
        tot = sum(v for _, v in vals)
        vals.sort(key=lambda x: -x[1])
        top3 = sum(v for _, v in vals[:3])
        g = gini([v for _, v in vals])
        add(8, "تركّز السكان بين الدول العشرين", "Concentration of population across the twenty countries",
            f"أول ثلاث دول {pct(100*top3/tot)} من السكان؛ معامل جيني {f2(g)}",
            f"the top three countries hold {pct(100*top3/tot)} of the population; Gini {f2(g)}",
            [["إجمالي السكان", "Total population", f0(tot), "نسمة", "people"],
             ["أول ثلاث دول", "Top three", pct(100 * top3 / tot), "", ""],
             ["معامل جيني", "Gini", f2(g), "٠–١", "0-1"],
             ["عدد الدول", "Countries", str(len(vals)), "", ""]],
            f"جيني = (٢ × مجموع (الترتيب × القيمة)) ÷ (عدد الدول × المجموع) − (عدد الدول + ١) ÷ عدد الدول = {f2(g)}",
            f"Gini = (2 × Σ(rank × value)) ÷ (n × total) − (n + 1) ÷ n = {f2(g)}",
            "المجموع يجمع كل دولة في آخر تعداد لها، وهو مجموع تقديري لا سنة واحدة.",
            "The total sums each country at its own latest census, so it is an indicative total, not a single year.",
            f"جيني {f2(g)} على ٢٠ دولة يعني تركيزاً {'مرتفعاً' if g > 0.6 else 'متوسطاً' if g > 0.4 else 'منخفضاً'}؛ أي أن متوسطاً إقليمياً بسيطاً سيكون مضللاً، والأفضل استخدام الوسيط أو المجاميع المرجحة.",
            f"A Gini of {f2(g)} across twenty countries is {'high' if g > 0.6 else 'moderate' if g > 0.4 else 'low'} concentration, so a simple regional average misleads and a median or weighted total is better.",
            "الجدول ١، آخر تعداد لكل دولة.",
            "Table 1, latest census of each country.")
    # male-heavy young adults
    heavy = []
    for c in S["sexratio2034"]:
        y, val = latest("sexratio2034", c)
        if val is not None and val > 110: heavy.append((c, y, val))
    if heavy:
        CUR[0] = heavy[0][0]
        heavy.sort(key=lambda x: -x[2])
        add(8, "الدول ذات الخلل الشديد في نسبة النوع بين ٢٠ و٣٤",
            "Countries with a severe sex imbalance at ages 20-34",
            f"{len(heavy)} دولة تتجاوز ١١٠ ذكور لكل ١٠٠ أنثى، أعلاها {CN[heavy[0][0]]['en']} بـ{f1(heavy[0][2])}",
            f"{len(heavy)} countries exceed 110 males per 100 females, led by {CN[heavy[0][0]]['en']} at {f1(heavy[0][2])}",
            [[CN[c]['ar'], CN[c]['en'], f1(val), "لكل ١٠٠ أنثى", "per 100 females"] for c, y, val in heavy[:6]],
            f"نسبة النوع ٢٠–٣٤ = (ذكور ٢٠–٣٤ ÷ إناث ٢٠–٣٤) × 100؛ عتبة ١١٠ تعني زيادة ١٠٪ في الذكور",
            f"sex ratio 20-34 = (males ÷ females) × 100; a 110 threshold means 10% more males",
            "الخلل في هذه الفئة ينتج أساساً عن هجرة عمل ذكورية، وليس عن اختلال عند الميلاد.",
            "The imbalance in this band comes mainly from male labour migration, not from a birth-level imbalance.",
            f"في {CN[heavy[0][0]]['en']} يقابل كل ١٠٠ شابة {f1(heavy[0][2])} شاباً، أي أن {f1(heavy[0][2]-100)}٪ من الشبان لا يجدون شريكة داخل البلد — وهو ما يفسر حجم تحويلات العمالة الوافدة.",
            f"In {CN[heavy[0][0]]['en']} every 100 young women face {f1(heavy[0][2])} young men, so {f1(heavy[0][2]-100)}% of young men have no partner in the country, which explains the scale of expatriate labour transfers.",
            "الجدول ٢٢، آخر تعداد لكل دولة.",
            "Table 22, latest census of each country.")
    # illiteracy vs urban share
    xs = []; ys = []
    for c in S["illit"]:
        y1, a = latest("illit", c)
        y2, b = latest("urbanshare", c)
        if a is not None and b is not None:
            xs.append(b); ys.append(a)
    r = corr(xs, ys)
    if r is not None and len(xs) >= 5:
        CUR[0] = "EG"
        add(8, "علاقة التحضر بالأمية", "The link between urbanisation and illiteracy",
            f"ارتباط {f2(r)} بين نصيب الحضر ونسبة الأمية في {len(xs)} دولة",
            f"correlation of {f2(r)} between urban share and illiteracy across {len(xs)} countries",
            [["عدد الدول", "Countries", str(len(xs)), "", ""],
             ["معامل الارتباط", "Correlation", f2(r), "", ""],
             ["مربع الارتباط", "R squared", f2(r * r), "", ""]],
            f"r = {f2(r)}؛ أي أن التحضر يفسر {pct(100*r*r)} من تباين الأمية بين الدول",
            f"r = {f2(r)}, so urbanisation explains {pct(100*r*r)} of the cross-country variance in illiteracy",
            "ارتباط بين دول مختلفة السنوات، والأمية تتراجع مع الزمن فالدول ذات التعداد الأقدم تظهر أعلى.",
            "A cross-country correlation across different years; older censuses show higher illiteracy.",
            f"{'العلاقة عكسية كما يُتوقع' if r < 0 else 'العلاقة غير معاكسة'}: الدول الأكثر تحضراً {'أقل' if r < 0 else 'أعلى'} أمية، لكن {pct(100-100*r*r)} من التباين يعود لعوامل أخرى مثل تاريخ التعليم وسن التعداد.",
            f"The relationship is {'inverse as expected' if r < 0 else 'not inverse'}: more urban countries are {'less' if r < 0 else 'more'} illiterate, but {pct(100-100*r*r)} of the variance comes from other factors such as schooling history and census year.",
            "الجدولان ١ و٣١، آخر تعداد لكل دولة.",
            "Tables 1 and 31, latest census of each country.")

def sec10():
    # census intervals: gaps between rounds
    for c in ["EG", "SA", "MA", "JO", "TR", "ZA"]:
        CUR[0] = c
        ys = [int(y) for y in yrs("pop", c)]
        if len(ys) < 3: continue
        gaps = [(b - a, a, b) for a, b in zip(ys, ys[1:])]
        mx = max(gaps); mn = min(gaps)
        na, ne = n(c)
        add(9, f"الفجوات بين تعدادات {na}", f"Gaps between the censuses of {ne}",
            f"أطول فجوة {mx[0]} سنة ({mx[1]}–{mx[2]}) وأقصرها {mn[0]} سنة",
            f"longest gap {mx[0]} years ({mx[1]}–{mx[2]}), shortest {mn[0]} years",
            [["عدد التعدادات", "Censuses", str(len(ys)), "", ""],
             ["أطول فجوة", "Longest gap", f"{mx[0]} سنة", f"{mx[1]}–{mx[2]}", f"{mx[1]}–{mx[2]}"],
             ["أقصر فجوة", "Shortest gap", f"{mn[0]} سنة", f"{mn[1]}–{mn[2]}", f"{mn[1]}–{mn[2]}"],
             ["متوسط الفجوة", "Mean gap", f1(sum(g[0] for g in gaps) / len(gaps)) + " سنة", "سنة", "years"]],
            f"الفجوة = سنة التعداد التالي − سنة التعداد السابق؛ المتوسط = {sum(g[0] for g in gaps)} ÷ {len(gaps)} = {f1(sum(g[0] for g in gaps)/len(gaps))} سنة",
            f"gap = next census year − previous census year; mean = {sum(g[0] for g in gaps)} ÷ {len(gaps)} = {f1(sum(g[0] for g in gaps)/len(gaps))} years",
            "التعدادات المسجلة في قاعدة الأمم المتحدة هي ما أبلغت به الدولة، وقد تكون هناك جولات لم تُبلَّغ ولم تظهر هنا.",
            "Only censuses reported to the UN appear here; rounds a country did not report are missing.",
            f"فجوة {mx[0]} سنة تعني أن أي مقارنة عبر الزمن في {na} تخلط فترات غير متساوية، ولذلك تُقارن المعدلات السنوية لا الزيادات المطلقة.",
            f"A {mx[0]} year gap means comparisons over time in {ne} mix unequal periods, so annual rates rather than absolute gains are the right comparison.",
            *src(1, c, ys[-1]))
    # record type: de facto vs de jure
    rec = D.get("record", {})
    mixed = []
    for c, ys in rec.items():
        kinds = set()
        for y, r in ys.items():
            kinds.add("de jure" if "de jure" in r else "de facto" if "de facto" in r else "other")
        if len(kinds) > 1: mixed.append((c, sorted(ys), kinds))
    if mixed:
        CUR[0] = mixed[0][0]
        add(9, "تغيّر مفهوم التعداد بين الجولات", "Census concept changing between rounds",
            f"{len(mixed)} دولة انتقلت بين التعداد الحاضر (de facto) والمقيم (de jure)",
            f"{len(mixed)} countries switched between de facto and de jure censuses; {CN[mixed[0][0]]['en']} alone has {len(rec[mixed[0][0]])} rounds",
            [[CN[c]['ar'], CN[c]['en'], " ← ".join(sorted(k)) + " (" + str(len(rec[c])) + ")"] for c, _, k in mixed[:6]],
            "de facto = من كان موجوداً في البلد ليلة التعداد؛ de jure = من يقيم فيه عادةً",
            "de facto = present on census night; de jure = usual resident",
            "التحويل بين المفهومين يغيّر الأرقام بفارق يصل إلى نسبة قليلة، خصوصاً في دول الهجرة.",
            "Switching concepts changes the count by up to a few per cent, especially in migration countries.",
            f"في {CN[mixed[0][0]]['en']} تغيّر المفهوم بين الجولات، فأي زيادة في السكان بين جولتين مختلفتي المفهوم تحمل جزءاً تعريفياً لا ديموغرافياً.",
            f"In {CN[mixed[0][0]]['en']} the concept changed between rounds, so part of the recorded population gain is definitional rather than demographic.",
            "الجدول ١، عمود Record Type لكل تعداد.",
            "Table 1, the Record Type column of each census.")
    # marital universe change
    mb = MARBASE.get("EG", {})
    if mb:
        CUR[0] = "EG"
        ys = sorted(mb, key=int)
        add(9, "تغيّر سن الأساس في جدول الحالة الزواجية بمصر",
            "The changing base age of Egypt's marital-status table",
            f"سن الأساس: {mb[ys[0]]} في {ys[0]} و{mb[ys[-1]]} في {ys[-1]}",
            f"base age {mb[ys[0]]} in {ys[0]} and {mb[ys[-1]]} in {ys[-1]}",
            [[y, y, mb[y], "", ""] for y in ys],
            "نسبة غير المتزوجين = (غير المتزوجين ÷ سكان سن الأساس) × 100؛ تغيّر المقام يغيّر النسبة بلا تغيّر في السلوك",
            "never-married share = (never married ÷ base population) × 100; a change of base moves the share without any change in behaviour",
            "المقارنة الصحيحة عبر الجولات هي فئة عمرية ثابتة (٣٠–٣٤) لا النسبة الكلية.",
            "The valid comparison across rounds is a fixed age band (30-34), not the headline share.",
            f"لهذا فإن انخفاض نسبة غير المتزوجين بين {ys[0]} و{ys[-1]} لا يعني تبكير الزواج؛ مؤشر النساء ٣٠–٣٤ هو الذي يقيس السلوك فعلاً.",
            f"So the fall in the headline never-married share between {ys[0]} and {ys[-1]} does not mean earlier marriage; the women 30-34 measure is the one that tracks behaviour.",
            "الجدول ٢٣، أعمدة السن لكل جولة.",
            "Table 23, age columns of each round.")
    # indicators a country lacks
    lack = []
    for c in CN:
        missing = [k for k in ("lfpr", "hhsize", "ceb", "illit", "foreigner", "tertiary") if c not in S.get(k, {})]
        if len(missing) >= 3: lack.append((c, missing))
    if lack:
        CUR[0] = lack[0][0]
        add(9, "مؤشرات لا ينشرها التعداد في بعض الدول",
            "Indicators some censuses do not publish",
            f"{len(lack)} دولة تفتقد ثلاثة مؤشرات أو أكثر في هذه المجموعة",
            f"{len(lack)} countries lack three or more of the six indicators checked; the worst lacks {max(len(m) for c, m in lack)} of 6",
            [[CN[c]['ar'], CN[c]['en'], str(len(m)) + " / 6", ", ".join(m)] for c, m in lack[:8]],
            "الغياب هنا يعني أن الجدول غير منشور في قاعدة الأمم المتحدة، وليس أن القيمة صفر",
            "Absence here means the table is not published in the UN database, not that the value is zero",
            "لا يجوز تعويض الغياب بالصفر أو بالتقدير؛ الصفحات تترك الخانة فارغة وتسمي السنة.",
            "A missing value must never be filled with zero or an estimate; the app leaves the cell empty and names the year.",
            f"{CN[lack[0][0]]['en']} مثلاً لا تنشر {', '.join(lack[0][1])}، فأي مقارنة إقليمية تشملها يجب أن تستخدم مؤشرات مشتركة فقط.",
            f"{CN[lack[0][0]]['en']}, for example, does not publish {', '.join(lack[0][1])}, so any regional comparison must use only shared indicators.",
            "جداول ٢٣ و٣٠ و٣١ و٣٢ و٤٠ و٥٠ و١٢٦، تغطية كل دولة.",
            "Tables 23, 30, 31, 32, 40, 50 and 126, coverage by country.")
    # the Egypt 2006 literacy fault
    CUR[0] = "EG"
    add(9, "خطأ في بيانات الأمية المصرية ٢٠٠٦", "A fault in Egypt's 2006 illiteracy data",
        "الجدول يضع ١٧.٠ مليون «قارئ» و٤٠.٤ مليون «أمّي» من أصل ٥٧.٤ مليون في سن ١٠+، أي أمية ٧٠.٣٪",
        "The table puts 17.0 million 'literate' against 40.4 million 'illiterate' out of 57.4 million aged 10+, i.e. 70.3% illiteracy",
        [["سكان ١٠+ ٢٠٠٦", "Population 10+, 2006", "57,434,884", "نسمة", "people"],
         ["«قارئ» في الجدول", "'Literate' in the table", "17,023,517", "نسمة", "people"],
         ["«أمّي» في الجدول", "'Illiterate' in the table", "40,365,422", "نسمة", "people"],
         ["الأمية ٢٠١٧", "Illiteracy 2017", "25.8%", "", ""],
         ["الأمية ٢٠٠٦ المنشورة رسمياً", "Officially published 2006 rate", "≈29.6%", "", ""]],
        "لو كان ٧٠.٣٪ أميّين في ٢٠٠٦ لكان من المستحيل الوصول إلى ٢٥.٨٪ في ٢٠١٧ مع بقاء نفس تعريف الأمية",
        "A 70.3% rate in 2006 could not fall to 25.8% in 2017 under the same definition",
        "الرقمان ١٧.٠ و٤٠.٤ مليون هما بالضبط قيمتا الأمي والقارئ في تعداد ٢٠٠٦ الرسمي، لكن مقلوبتين في هذا الملف.",
        "The two numbers, 17.0 and 40.4 million, are exactly the official 2006 illiterate and literate counts, but swapped in this file.",
        "لذلك استُبعدت سنة ٢٠٠٦ من سلسلة الأمية في هذا التطبيق، وبقيت ٢٠١٧؛ ولم تُصحَّح بالقيمة المقلوبة لأن التصحيح ليس من حق أي طرف غير المصدر.",
        "The year 2006 is therefore excluded from the illiteracy series here and 2017 stands alone; it was not silently corrected, because reversing a publisher's labels is not the analyst's call.",
        "الجدول ٣١، مصر ٢٠٠٦، سطر Literate وIlliterate لسن ١٠+.",
        "Table 31, Egypt 2006, the Literate and Illiterate rows at age 10+.")

# -*- coding: utf-8 -*-
"""Sections 1-3: population growth, sex and age structure, dependency and ageing."""
from an_lib import *

def sec1():
    # 1.1 census-to-census growth for every country with at least two rounds
    for c in sorted(S["pop"]):
        CUR[0] = c
        ys = [int(y) for y in yrs("pop", c)]
        if len(ys) < 2: continue
        y0, y1 = ys[0], ys[-1]
        p0, p1 = v("pop", c, y0), v("pop", c, y1)
        g = cagr(p0, p1, y1 - y0); dbl = doubling(g)
        na, ne = n(c)
        add(0, f"نمو سكان {na} بين تعدادي {y0} و{y1}",
            f"Population growth of {ne} between the {y0} and {y1} censuses",
            f"{f0(p1)} نسمة في {y1} مقابل {f0(p0)} في {y0}، بمعدل سنوي مركّب {pct(g,2)}",
            f"{f0(p1)} people in {y1} against {f0(p0)} in {y0}, a compound annual rate of {pct(g,2)}",
            [["عدد السكان " + str(y0), f"Population {y0}", f0(p0), "نسمة", "people"],
             ["عدد السكان " + str(y1), f"Population {y1}", f0(p1), "نسمة", "people"],
             ["الزيادة المطلقة", "Absolute increase", f0(p1 - p0), "نسمة", "people"],
             ["المعدل السنوي المركّب", "Compound annual rate", pct(g, 2), "سنوياً", "per year"],
             ["مدة التضاعف", "Doubling time", (f1(dbl) + " سنة") if dbl else "—", "سنة", "years"]],
            f"المعدل = (({f0(p1)} ÷ {f0(p0)})^(1 ÷ {y1-y0}) − 1) × 100 = {pct(g,2)}",
            f"rate = (({f0(p1)} ÷ {f0(p0)})^(1 ÷ {y1-y0}) − 1) × 100 = {pct(g,2)}",
            "التعدادان يقيسان السكان المقيمين في نفس البلد، ولو تغيّر مفهوم التعداد بين الجولتين (حاضر/مقيم) فالفرق جزء من التغيّر.",
            "Both rounds count the resident population of the same country; if the census concept changed between them (de facto/de jure) part of the difference is definitional.",
            f"{na} كسب {f0(p1-p0)} نسمة بين التعدادين، أي {pct(g,2)} سنوياً؛ بمعدل التضاعف {f1(dbl) if dbl else '—'} سنة يحتاج السكان للوصول إلى الضعف.",
            f"{ne} added {f0(p1-p0)} people between the two rounds, {pct(g,2)} a year; at that pace the population doubles in about {f1(dbl) if dbl else '—'} years.",
            *src(1, c, y1))
    # 1.2 the fastest and slowest census interval inside each country
    for c in sorted(S["pop"]):
        CUR[0] = c
        ys = [int(y) for y in yrs("pop", c)]
        if len(ys) < 3: continue
        segs = []
        for a, b in zip(ys, ys[1:]):
            g = cagr(v("pop", c, a), v("pop", c, b), b - a)
            if g is not None: segs.append((a, b, g, v("pop", c, b) - v("pop", c, a)))
        if len(segs) < 2: continue
        hi = max(segs, key=lambda x: x[2]); lo = min(segs, key=lambda x: x[2])
        na, ne = n(c)
        add(0, f"أسرع وأبطأ فترة نمو في تعدادات {na}",
            f"Fastest and slowest census interval in {ne}",
            f"{hi[0]}–{hi[1]}: {pct(hi[2],2)} سنوياً مقابل {lo[0]}–{lo[1]}: {pct(lo[2],2)}",
            f"{hi[0]}–{hi[1]}: {pct(hi[2],2)} a year against {lo[0]}–{lo[1]}: {pct(lo[2],2)}",
            [["أسرع فترة", "Fastest interval", f"{hi[0]}–{hi[1]}", "", ""],
             ["معدلها السنوي", "Its annual rate", pct(hi[2], 2), "سنوياً", "per year"],
             ["أبطأ فترة", "Slowest interval", f"{lo[0]}–{lo[1]}", "", ""],
             ["معدلها السنوي", "Its annual rate", pct(lo[2], 2), "سنوياً", "per year"],
             ["الفارق بين المعدلين", "Gap between the two", sgn(hi[2] - lo[2], 2), "نقطة مئوية", "percentage points"]],
            f"المعدل السنوي = ((سكان نهاية الفترة ÷ سكان بدايتها)^(1 ÷ عدد السنوات) − 1) × 100؛ أسرع فترة: (({f0(hi[3]+v('pop',c,hi[0]))} ÷ {f0(v('pop',c,hi[0]))})^(1 ÷ {hi[1]-hi[0]}) − 1) × 100 = {pct(hi[2],2)}",
            f"annual rate = ((end ÷ start)^(1 ÷ years) − 1) × 100; fastest: (({f0(hi[3]+v('pop',c,hi[0]))} ÷ {f0(v('pop',c,hi[0]))})^(1 ÷ {hi[1]-hi[0]}) − 1) × 100 = {pct(hi[2],2)}",
            "الفترات كلها بين تعدادات فعلية لا تقديرات، وطول الفترة يختلف من جولة لأخرى، لذلك تقارن المعدلات السنوية لا الزيادات المطلقة.",
            "Every interval is between actual censuses, not estimates; intervals differ in length, so annual rates are compared rather than absolute gains.",
            f"الفرق {sgn(hi[2]-lo[2],2)} نقطة مئوية بين أسرع وأبطأ فترة يعني أن مسار النمو في {na} غير مستقر، وليس خطاً واحداً صاعداً.",
            f"A gap of {sgn(hi[2]-lo[2],2)} points between the fastest and slowest interval means growth in {ne} is not a single steady line.",
            *src(1, c, hi[1]))
    # 1.3 share of the region's census population held by the largest country
    latest_year = {}
    for c in S["pop"]:
        ys = yrs("pop", c)
        if ys: latest_year[c] = (int(ys[-1]), v("pop", c, ys[-1]))
    if latest_year:
        tot = sum(vv[1] for vv in latest_year.values())
        top = sorted(latest_year.items(), key=lambda kv: -kv[1][1])
        lead = top[0]
        add(0, "تركّز سكان المنطقة في أكبر دولة",
            "How concentrated the region's census population is in its largest country",
            f"{CN[lead[0]]['ar']} وحدها {pct(100*lead[1][1]/tot)} من سكان الدول العشرين في آخر تعداد لكل دولة",
            f"{CN[lead[0]]['en']} alone holds {pct(100*lead[1][1]/tot)} of the twenty countries' population at each one's latest census",
            [["إجمالي سكان الدول العشرين", "Total across the twenty countries", f0(tot), "نسمة", "people"],
             ["أكبر دولة", "Largest country", CN[lead[0]]['ar'] if False else CN[lead[0]]['en'], "", ""],
             ["نصيبها", "Its share", pct(100*lead[1][1]/tot), "", ""],
             ["أول ثلاث دول", "Top three countries", pct(100*sum(x[1][1] for x in top[:3])/tot), "", ""]],
            f"النصيب = (سكان الدولة ÷ مجموع سكان الدول) × 100 = ({f0(lead[1][1])} ÷ {f0(tot)}) × 100 = {pct(100*lead[1][1]/tot)}",
            f"share = (country ÷ total) × 100 = ({f0(lead[1][1])} ÷ {f0(tot)}) × 100 = {pct(100*lead[1][1]/tot)}",
            "السنة تختلف من دولة لأخرى لأن كل دولة تُجمع في آخر تعداد لها، والمجموع لا يمثل سنة واحدة بل أقرب نقطة متاحة لكل دولة.",
            "The year differs by country because each enters at its own latest census, so the total is not one single year.",
            f"أول ثلاث دول تحمل {pct(100*sum(x[1][1] for x in top[:3])/tot)} من السكان؛ أي قرار إقليمي مبني على متوسط بسيط سيتأثر بثلاث دول فقط.",
            f"The top three countries carry {pct(100*sum(x[1][1] for x in top[:3])/tot)} of the population, so any regional average is dominated by three countries.",
            "الجدول ١، آخر تعداد متاح لكل دولة من الدول العشرين.",
            "Table 1, latest available census for each of the twenty countries.")

def sec2():
    # 2.1 sex ratio at the latest census
    for c in sorted(S["sexratio"]):
        CUR[0] = c
        y, val = latest("sexratio", c)
        if val is None: continue
        na, ne = n(c)
        m, f = v("male", c, y), v("female", c, y)
        if not m or not f: continue
        add(1, f"نسبة النوع في {na} سنة {y}",
            f"Sex ratio in {ne}, {y}",
            f"{f1(val)} ذكر لكل ١٠٠ أنثى ({f0(m)} ذكر مقابل {f0(f)} أنثى)",
            f"{f1(val)} males per 100 females ({f0(m)} males against {f0(f)} females)",
            [["الذكور", "Males", f0(m), "نسمة", "people"],
             ["الإناث", "Females", f0(f), "نسمة", "people"],
             ["نسبة النوع", "Sex ratio", f1(val), "لكل ١٠٠ أنثى", "per 100 females"],
             ["الفرق عن التعادل", "Gap from parity", sgn(val - 100, 1), "لكل ١٠٠", "per 100"]],
            f"نسبة النوع = (الذكور ÷ الإناث) × 100 = ({f0(m)} ÷ {f0(f)}) × 100 = {f1(val)}",
            f"sex ratio = (males ÷ females) × 100 = ({f0(m)} ÷ {f0(f)}) × 100 = {f1(val)}",
            "التعداد يسجل الجنس كما أُعلن في الاستمارة، ولا يصحح أي اختلاف في التسجيل بين الجنسين.",
            "The census records sex as declared on the form and does not correct for differential reporting.",
            f"{'زيادة في الذكور' if val > 100 else 'زيادة في الإناث'} بمقدار {f1(abs(val-100))} لكل مائة؛ " + ("المصدر الأرجح هجرة عمل ذكورية أو تسجيل ناقص للإناث." if val > 102 else "النسبة قريبة من التعادل الطبيعي."),
            f"{'A male surplus' if val > 100 else 'A female surplus'} of {f1(abs(val-100))} per hundred; " + ("the likely driver is male labour migration or under-registration of women." if val > 102 else "the ratio is close to natural parity."),
            *src(1, c, y))
    # 2.2 young-adult sex ratio (20-34), migration signal
    for c in sorted(S["sexratio2034"]):
        CUR[0] = c
        y, val = latest("sexratio2034", c)
        if val is None: continue
        y2, tot = latest("sexratio", c)
        if tot is None or y2 != y: continue
        na, ne = n(c)
        add(1, f"اختلال النوع في سن ٢٠–٣٤ في {na} ({y})",
            f"Sex ratio at ages 20-34 in {ne} ({y})",
            f"{f1(val)} في سن العمل الشاب مقابل {f1(tot)} للسكان كلهم",
            f"{f1(val)} at young working ages against {f1(tot)} for the whole population",
            [["نسبة النوع ٢٠–٣٤", "Sex ratio 20-34", f1(val), "لكل ١٠٠ أنثى", "per 100 females"],
             ["نسبة النوع الكلية", "Overall sex ratio", f1(tot), "لكل ١٠٠ أنثى", "per 100 females"],
             ["الفارق", "Difference", sgn(val - tot, 1), "نقطة", "points"]],
            f"نسبة النوع ٢٠–٣٤ = (ذكور ٢٠–٣٤ ÷ إناث ٢٠–٣٤) × 100 = {f1(val)}",
            f"sex ratio 20-34 = (males 20-34 ÷ females 20-34) × 100 = {f1(val)}",
            "السن المجمّع من فئات التعداد الخمسية (٢٠–٢٤، ٢٥–٢٩، ٣٠–٣٤) لكلا الجنسين.",
            "Age aggregated from the census five-year bands (20-24, 25-29, 30-34) for both sexes.",
            f"الفارق {sgn(val-tot,1)} نقطة بين الشباب والسكان كلهم يحدد ما إذا كان الخلل في النوع ناتجاً عن هجرة عمل في سن الشباب أم عن تسجيل.",
            f"The {sgn(val-tot,1)} point gap between young adults and the whole population shows whether the imbalance is a young-labour migration effect or a registration effect.",
            *src(22, c, y))
    # 2.3 children share change (0-14)
    for c in sorted(S["pct014"]):
        CUR[0] = c
        ys = yrs("pct014", c)
        if len(ys) < 2: continue
        y0, y1 = int(ys[0]), int(ys[-1])
        a0, a1 = v("pct014", c, y0), v("pct014", c, y1)
        na, ne = n(c)
        add(1, f"نصيب الأطفال (٠–١٤) في {na}: {y0} ← {y1}",
            f"Share of children (0-14) in {ne}: {y0} → {y1}",
            f"من {pct(a0)} إلى {pct(a1)}، تغيّر {sgn(a1-a0)} نقطة مئوية",
            f"from {pct(a0)} to {pct(a1)}, a change of {sgn(a1-a0)} points",
            [["نصيب ٠–١٤ في " + str(y0), f"Share 0-14 in {y0}", pct(a0), "", ""],
             ["نصيب ٠–١٤ في " + str(y1), f"Share 0-14 in {y1}", pct(a1), "", ""],
             ["التغيّر", "Change", sgn(a1 - a0), "نقطة مئوية", "percentage points"]],
            f"النصيب = (سكان ٠–١٤ ÷ إجمالي السكان) × 100؛ {y1}: {pct(a1)} مقابل {y0}: {pct(a0)}",
            f"share = (population 0-14 ÷ total) × 100; {y1}: {pct(a1)} against {y0}: {pct(a0)}",
            "مجموع الفئات الخمسية من ٠–٤ إلى ١٠–١٤ من الجدول ٢٢، والمقام هو إجمالي التعداد بما فيه السن غير المعلوم.",
            "Sum of the five-year bands 0-4 to 10-14 from table 22; the denominator is the census total including unknown age.",
            f"{'تراجع' if a1 < a0 else 'ارتفاع'} نصيب الأطفال {abs(a1-a0):.1f} نقطة يعني أن الهرم السكاني يتحرك نحو {'شيخوخة نسبية' if a1 < a0 else 'فتوة أكبر'}، وهذا يغيّر الطلب على المدارس بعد ٥–١٠ سنوات.",
            f"A {abs(a1-a0):.1f} point {'fall' if a1 < a0 else 'rise'} in the child share means the age pyramid is moving toward {'relative ageing' if a1 < a0 else 'a younger structure'}, which shifts demand for schools within five to ten years.",
            *src(22, c, y1))
    # 2.4 median age
    for c in sorted(S["median_age"]):
        CUR[0] = c
        ys = yrs("median_age", c)
        if len(ys) < 2: continue
        y0, y1 = int(ys[0]), int(ys[-1])
        m0, m1 = v("median_age", c, y0), v("median_age", c, y1)
        na, ne = n(c)
        add(1, f"السن الوسيط في {na}: {y0} ← {y1}",
            f"Median age in {ne}: {y0} → {y1}",
            f"ارتفع من {f1(m0)} إلى {f1(m1)} سنة ({sgn(m1-m0)} سنة)",
            f"rose from {f1(m0)} to {f1(m1)} years ({sgn(m1-m0)} years)",
            [["السن الوسيط " + str(y0), f"Median age {y0}", f1(m0), "سنة", "years"],
             ["السن الوسيط " + str(y1), f"Median age {y1}", f1(m1), "سنة", "years"],
             ["التغيّر", "Change", sgn(m1 - m0), "سنة", "years"],
             ["سنوات لكل عقد", "Years per decade", f1((m1 - m0) / max(1, (y1 - y0) / 10.0)), "سنة", "years"]],
            f"السن الوسيط يُحسب من التوزيع الخمسي بتراكم الأعداد حتى نصف السكان، ثم الاستيفاء داخل الفئة: {f1(m1)} سنة في {y1}",
            f"The median is found by accumulating the five-year distribution to half the population and interpolating inside the band: {f1(m1)} years in {y1}",
            "الاستيفاء الخطي داخل فئة الخمس سنوات يفترض توزيعاً منتظماً للسن داخل الفئة، والفئة المفتوحة العليا تُعامل كخمس سنوات.",
            "Linear interpolation inside each five-year band assumes an even spread within the band; the open top band is treated as five years wide.",
            f"ارتفاع السن الوسيط {f1(m1-m0)} سنة خلال {y1-y0} سنة يعني أن المجتمع {'يشيخ' if m1>m0 else 'يتجدد'} بوتيرة {f1((m1-m0)/max(1,(y1-y0)/10.0))} سنة لكل عقد.",
            f"A rise of {f1(m1-m0)} years over {y1-y0} years means the population is {'ageing' if m1>m0 else 'getting younger'} at {f1((m1-m0)/max(1,(y1-y0)/10.0))} years per decade.",
            *src(22, c, y1))

def sec3():
    # 3.1 dependency ratio change
    for c in sorted(S["depratio"]):
        CUR[0] = c
        ys = yrs("depratio", c)
        if len(ys) < 2: continue
        y0, y1 = int(ys[0]), int(ys[-1])
        d0, d1 = v("depratio", c, y0), v("depratio", c, y1)
        na, ne = n(c)
        add(2, f"نسبة الإعالة في {na}: {y0} ← {y1}",
            f"Dependency ratio in {ne}: {y0} → {y1}",
            f"من {f1(d0)} إلى {f1(d1)} معال لكل ١٠٠ في سن العمل ({sgn(d1-d0)})",
            f"from {f1(d0)} to {f1(d1)} dependants per 100 of working age ({sgn(d1-d0)})",
            [["نسبة الإعالة " + str(y0), f"Dependency {y0}", f1(d0), "لكل ١٠٠", "per 100"],
             ["نسبة الإعالة " + str(y1), f"Dependency {y1}", f1(d1), "لكل ١٠٠", "per 100"],
             ["إعالة الأطفال " + str(y1), f"Child dependency {y1}", f1(v("childdep", c, y1)), "لكل ١٠٠", "per 100"],
             ["إعالة المسنين " + str(y1), f"Old-age dependency {y1}", f1(v("olddep", c, y1)), "لكل ١٠٠", "per 100"]],
            f"نسبة الإعالة = ((سكان ٠–١٤ + سكان ٦٥+) ÷ سكان ١٥–٦٤) × 100 = {f1(d1)} في {y1}",
            f"dependency = ((population 0-14 + 65+) ÷ population 15-64) × 100 = {f1(d1)} in {y1}",
            "سن العمل يُؤخذ ١٥–٦٤ كما في التصنيف الدولي، مع أن كثيراً من الشبان فوق ١٥ خارج قوة العمل فعلياً.",
            "Working age is taken as 15-64 by international convention, although many people over 15 are outside the labour force in practice.",
            f"{'انخفاض' if d1<d0 else 'ارتفاع'} الإعالة {abs(d1-d0):.1f} نقطة يغيّر العبء على كل ١٠٠ شخص في سن العمل؛ والمكوّن الغالب الآن هو {'الأطفال' if (v('childdep',c,y1) or 0) > (v('olddep',c,y1) or 0) else 'المسنون'}.",
            f"A {abs(d1-d0):.1f} point {'fall' if d1<d0 else 'rise'} changes the load on every 100 people of working age; the dominant component now is {'children' if (v('childdep',c,y1) or 0) > (v('olddep',c,y1) or 0) else 'older people'}.",
            *src(22, c, y1))
    # 3.2 ageing index
    for c in sorted(S["aging"]):
        CUR[0] = c
        y, a = latest("aging", c)
        if a is None: continue
        na, ne = n(c)
        add(2, f"مؤشر الشيخوخة في {na} ({y})",
            f"Ageing index in {ne} ({y})",
            f"{f1(a)} مسنّاً (٦٥+) لكل ١٠٠ طفل، أي أن {'الأطفال أكثر' if a < 100 else 'المسنون أكثر'}",
            f"{f1(a)} people aged 65+ per 100 children, so {'children outnumber older people' if a < 100 else 'older people outnumber children'}",
            [["نصيب ٦٥+", "Share 65+", pct(v("pct65p", c, y)), "", ""],
             ["نصيب ٠–١٤", "Share 0-14", pct(v("pct014", c, y)), "", ""],
             ["مؤشر الشيخوخة", "Ageing index", f1(a), "لكل ١٠٠ طفل", "per 100 children"]],
            f"مؤشر الشيخوخة = (سكان ٦٥+ ÷ سكان ٠–١٤) × 100 = {f1(a)}",
            f"ageing index = (65+ ÷ 0-14) × 100 = {f1(a)}",
            "المؤشر يقارن طرفي الهرم فقط ولا يعبّر عن حجم السكان في سن العمل.",
            "The index compares the two ends of the pyramid only and says nothing about the size of the working-age population.",
            f"{'طفل واحد لكل مسن تقريباً' if 80 < a < 125 else ('الأطفال يغلبون بوضوح' if a < 80 else 'المسنون يغلبون')}؛ عند تجاوز ١٠٠ يصبح عدد المسنين أكبر من عدد الأطفال، وهو تحوّل لا رجعة فيه عملياً.",
            f"{'roughly one child per older person' if 80 < a < 125 else ('children clearly dominate' if a < 80 else 'older people dominate')}; once the index passes 100 there are more older people than children, a shift that is practically irreversible.",
            *src(22, c, y))
    # 3.3 old-age dependency ranking across countries at latest census
    rows = []
    for c in S["olddep"]:
        y, val = latest("olddep", c)
        if val is not None: rows.append((c, y, val))
    rows.sort(key=lambda r: -r[2])
    if len(rows) >= 4:
        hi, lo = rows[0], rows[-1]
        add(2, "أعلى وأدنى إعالة للمسنين بين الدول",
            "Highest and lowest old-age dependency across the countries",
            f"{CN[hi[0]]['en']} {f1(hi[2])} مقابل {CN[lo[0]]['en']} {f1(lo[2])} لكل ١٠٠ في سن العمل",
            f"{CN[hi[0]]['en']} at {f1(hi[2])} against {CN[lo[0]]['en']} at {f1(lo[2])} per 100 of working age",
            [["أعلى دولة", "Highest", CN[hi[0]]['ar'], "سنة " + str(hi[1]), "year " + str(hi[1])],
             ["قيمتها", "Its value", f1(hi[2]), "لكل ١٠٠", "per 100"],
             ["أدنى دولة", "Lowest", CN[lo[0]]['ar'], "سنة " + str(lo[1]), "year " + str(lo[1])],
             ["قيمتها", "Its value", f1(lo[2]), "لكل ١٠٠", "per 100"],
             ["الفارق", "Gap", f1(hi[2] - lo[2]), "لكل ١٠٠", "per 100"]],
            f"إعالة المسنين = (سكان ٦٥+ ÷ سكان ١٥–٦٤) × 100؛ الفارق = {f1(hi[2])} − {f1(lo[2])} = {f1(hi[2]-lo[2])}",
            f"old-age dependency = (65+ ÷ 15-64) × 100; gap = {f1(hi[2])} − {f1(lo[2])} = {f1(hi[2]-lo[2])}",
            "كل دولة في سنتها الخاصة، فالمقارنة تصف ترتيباً لا سنة واحدة مشتركة.",
            "Each country is at its own census year, so the comparison describes an ordering rather than one shared year.",
            f"الفارق {f1(hi[2]-lo[2])} لكل ١٠٠ يعني أن ضغط التقاعد على المالية العامة يختلف بين الدول بأكثر من {'الضعف' if hi[2] > 2*lo[2] else 'النصف'}.",
            f"A gap of {f1(hi[2]-lo[2])} per 100 means the pension pressure on public finance differs by more than {'a factor of two' if hi[2] > 2*lo[2] else 'half'}.",
            "الجدول ٢٢، آخر تعداد لكل دولة.",
            "Table 22, latest census of each country.")

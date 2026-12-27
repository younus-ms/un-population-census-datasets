/* ---------- simulation ---------- */
function simCard(title_ar, title_en, body, key) {
  return '<div class="card sim"><h3>' + esc(t(title_ar, title_en)) + "</h3>" + body + "</div>";
}
function measuredVsProjected(pts, lastY, dec, big) {
  /* pts: [[y, v, measured?]] drawn solid while measured, dashed after */
  var meas = pts.filter(function (p) { return p[2]; }).map(function (p) { return [p[0], p[1]]; });
  var proj = pts.filter(function (p) { return !p[2]; }).map(function (p) { return [p[0], p[1]]; });
  if (meas.length) proj.unshift([meas[meas.length - 1][0], meas[meas.length - 1][1]]);
  var lines = [{ label: t("مقاس", "Measured"), color: COLORS[0], pts: meas }];
  if (proj.length > 1) lines.push({ label: t("محسوب", "Projected"), color: COLORS[2], pts: proj, dash: true });
  return svgLine(lines, { dec: dec, abbr: big, height: 280, aria: t("مقاس ومحسوب", "Measured and projected") }) + legend(lines);
}
function viewSimulate() {
  var h = '<h2>' + esc(t("المحاكاة", "Simulation")) + "</h2>";
  h += ex("screen:simulate");
  h += note(t("كل بطاقة تبدأ من آخر تعداد مقاس وتقول بصراحة إيه المقاس وإيه المحسوب. المعادلة مكتوبة بالأرقام، والرسم يفصل الخط المتصل (مقاس) عن المتقطع (محسوب).",
    "Every card starts from the last measured census and states plainly what is measured and what is computed. The formula is printed with real numbers, and the chart separates the solid measured line from the dashed computed one."));

  /* A. population */
  var c = "EG", l = latest("pop", c), p0 = l.v, y0 = l.y;
  var r = state.simPopRate / 100, n = state.simPopYear - y0;
  var pN = p0 * Math.pow(1 + r, n);
  var tgt = state.simPopTarget;
  var yrsTo = (tgt > p0 && r > 0) ? Math.log(tgt / p0) / Math.log(1 + r) : null;
  var body = '<div class="ctls">' +
    ctl("simPopRate", t("معدل النمو السنوي %", "Annual growth rate %"), '<input type="range" id="simPopRate" min="0" max="4" step="0.1" value="' + state.simPopRate + '"><output id="simPopRateV">' + f1(state.simPopRate) + "%</output>", "ctl:sim") +
    ctl("simPopYear", t("سنة الهدف", "Target year"), '<input type="range" id="simPopYear" min="' + (y0 + 1) + '" max="2075" step="1" value="' + state.simPopYear + '"><output id="simPopYearV">' + state.simPopYear + "</output>", "ctl:sim") +
    "</div>";
  body += figRow([[t("آخر تعداد مقاس", "Last measured census"), f0(p0), "", y0 + ""],
                  [t("السكان المحسوبون", "Projected population"), f0(pN), "", state.simPopYear + ""],
                  [t("الزيادة", "Increase"), f0(pN - p0), "", ""],
                  [t("معامل التضاعف", "Multiplier"), f2(pN / p0) + "×", "", ""]]);
  body += formula(t("السكان(س) = " + f0(p0) + " × (١ + " + f2(r) + ")^(س − " + y0 + ")؛ عند س = " + state.simPopYear + ": " + f0(p0) + " × (١ + " + f2(r) + ")^" + n + " = " + f0(pN),
    "Population(y) = " + f0(p0) + " × (1 + " + f2(r) + ")^(y − " + y0 + "); at y = " + state.simPopYear + ": " + f0(p0) + " × (1 + " + f2(r) + ")^" + n + " = " + f0(pN)));
  body += '<div class="ctls">' + ctl("simPopTarget", t("حساب عكسي: عدد السكان المستهدف", "Reverse: target population"),
    '<input type="number" id="simPopTarget" min="50000000" max="400000000" step="1000000" value="' + tgt + '"><output id="simPopTargetV">' + (yrsTo ? t("يُبلغ في ", "reached in ") + (y0 + yrsTo).toFixed(1) : t("غير ممكن بهذا المعدل", "impossible at this rate")) + "</output>", "ctl:sim") + "</div>";
  body += formula(t("عدد السنوات = لوغاريتم(" + f0(tgt) + " ÷ " + f0(p0) + ") ÷ لوغاريتم(١ + " + f2(r) + ") = " + (yrsTo ? f1(yrsTo) + " سنة" : "—"),
    "years = log(" + f0(tgt) + " ÷ " + f0(p0) + ") ÷ log(1 + " + f2(r) + ") = " + (yrsTo ? f1(yrsTo) + " years" : "—")));
  var pts = years("pop", c).map(function (y) { return [y, val("pop", c, y), true]; });
  for (var k = 1; k <= 3; k++) { var yy = state.simPopYear + (k - 1) * 10; pts.push([yy, p0 * Math.pow(1 + r, yy - y0), false]); }
  body += measuredVsProjected(pts, y0, 0, true);
  h += simCard("١. إسقاط السكان", "1. Population projection", body, "sim:pop");

  /* B. urban population */
  var lu = latest("urbanshare", c), up = latest("urbanpop", c);
  var share0 = lu.v / 100, ur = state.simUrbRate / 100, nu = state.simUrbYear - lu.y;
  var upN = up.v * Math.pow(1 + ur, nu);
  var totN = p0 * Math.pow(1 + r, nu);
  var shareN = 100 * upN / totN;
  var b2 = '<div class="ctls">' +
    ctl("simUrbRate", t("نمو سكان الحضر % سنوياً", "Urban population growth % a year"), '<input type="range" id="simUrbRate" min="-1" max="5" step="0.1" value="' + state.simUrbRate + '"><output id="simUrbRateV">' + f1(state.simUrbRate) + "%</output>", "ctl:sim") +
    ctl("simUrbYear", t("سنة الهدف", "Target year"), '<input type="range" id="simUrbYear" min="' + (lu.y + 1) + '" max="2075" step="1" value="' + state.simUrbYear + '"><output id="simUrbYearV">' + state.simUrbYear + "</output>", "ctl:sim") + "</div>";
  b2 += figRow([[t("سكان الحضر " + lu.y, "Urban population " + lu.y), f0(up.v), "", pct(lu.v)],
                [t("سكان الحضر المحسوبون", "Projected urban population"), f0(upN), "", state.simUrbYear + ""],
                [t("نصيب الحضر المحسوب", "Projected urban share"), pct(shareN), "", ""],
                [t("الزيادة في الحضر", "Urban increase"), f0(upN - up.v), "", ""]]);
  b2 += formula(t("الحضر(س) = " + f0(up.v) + " × (١ + " + f2(ur) + ")^" + nu + " = " + f0(upN) + "؛ والنصيب = " + f0(upN) + " ÷ " + f0(totN) + " = " + pct(shareN),
    "Urban(y) = " + f0(up.v) + " × (1 + " + f2(ur) + ")^" + nu + " = " + f0(upN) + "; share = " + f0(upN) + " ÷ " + f0(totN) + " = " + pct(shareN)));
  b2 += note(t("نمو الحضر هنا معدل مستقل تختاره أنت، وليس استنتاجاً من سلسلة التحضر السابقة؛ التعدادات السابقة تعطي ثلاث إلى سبع نقاط فقط.",
    "Urban growth here is a rate you choose, not a fitted trend; past censuses give only three to seven points."));
  h += simCard("٢. سكان الحضر", "2. Urban population", b2, "sim:urb");

  /* C. ageing */
  var la = latest("pct65p", c);
  var sh0 = la.v / 100, diff = state.simAgeRate / 100, na = state.simAgeTarget;
  var shN = sh0 * Math.pow(1 + diff, state.simUrbYear - la.y) * 100;
  var yrsAge = (na / 100 > sh0 && diff > 0) ? Math.log((na / 100) / sh0) / Math.log(1 + diff) : null;
  var b3 = '<div class="ctls">' +
    ctl("simAgeRate", t("نمو سكان ٦٥+ أسرع من الإجمالي بـ%", "Growth of 65+ above total, % a year"), '<input type="range" id="simAgeRate" min="0" max="6" step="0.1" value="' + state.simAgeRate + '"><output id="simAgeRateV">' + f1(state.simAgeRate) + "%</output>", "ctl:sim") +
    ctl("simAgeTarget", t("حساب عكسي: نصيب ٦٥+ المستهدف %", "Reverse: target 65+ share %"), '<input type="number" id="simAgeTarget" min="1" max="40" step="0.5" value="' + na + '"><output id="simAgeTargetV">' + (yrsAge ? t("يُبلغ في ", "reached in ") + (la.y + yrsAge).toFixed(0) : t("غير ممكن", "not reached")) + "</output>", "ctl:sim") + "</div>";
  b3 += figRow([[t("نصيب ٦٥+ " + la.y, "65+ share " + la.y), pct(la.v), "", ""],
                [t("النصيب المحسوب " + state.simUrbYear, "Projected share " + state.simUrbYear), pct(shN), "", ""],
                [t("فارق النمو السنوي", "Annual growth gap"), pct(state.simAgeRate), "", ""]]);
  b3 += formula(t("النصيب(س) = " + f2(sh0) + " × (١ + " + f2(diff) + ")^" + (state.simUrbYear - la.y) + " = " + pct(shN) + "؛ والعكس: لوغاريتم(" + f2(na / 100) + " ÷ " + f2(sh0) + ") ÷ لوغاريتم(١ + " + f2(diff) + ") = " + (yrsAge ? f1(yrsAge) + " سنة" : "—"),
    "Share(y) = " + f2(sh0) + " × (1 + " + f2(diff) + ")^" + (state.simUrbYear - la.y) + " = " + pct(shN) + "; reverse: log(" + f2(na / 100) + " ÷ " + f2(sh0) + ") ÷ log(1 + " + f2(diff) + ") = " + (yrsAge ? f1(yrsAge) + " years" : "—")));
  b3 += note(t("المعادلة تفترض أن سكان ٦٥+ ينمون بمعدل أعلى من الإجمالي بنسبة ثابتة، وهو تبسيط لأن التعداد لا ينشر سلسلة سنوية.",
    "The formula assumes the 65+ population grows at a fixed margin above the total, a simplification because the census publishes no annual series."));
  h += simCard("٣. الشيخوخة", "3. Ageing", b3, "sim:age");

  /* D. illiteracy */
  var li = latest("illit", c);
  var rate = state.simIllRate, yi = state.simUrbYear, yearsLeft = yi - li.y;
  var illN = Math.max(0, li.v - rate * yearsLeft);
  var needRate = yearsLeft > 0 ? (li.v - state.simIllTarget) / yearsLeft : null;
  var b4 = '<div class="ctls">' +
    ctl("simIllRate", t("انخفاض سنوي في نقاط الأمية", "Annual fall, percentage points"), '<input type="range" id="simIllRate" min="0" max="3" step="0.05" value="' + rate + '"><output id="simIllRateV">' + f2(rate) + "</output>", "ctl:sim") +
    ctl("simIllTarget", t("حساب عكسي: الهدف %", "Reverse: target %"), '<input type="number" id="simIllTarget" min="0" max="40" step="0.5" value="' + state.simIllTarget + '"><output id="simIllTargetV">' + (needRate !== null ? t("يلزم ", "needs ") + f2(needRate) + t(" نقطة سنوياً", " points a year") : "—") + "</output>", "ctl:sim") + "</div>";
  b4 += figRow([[t("الأمية " + li.y, "Illiteracy " + li.y), pct(li.v), "", ""],
                [t("المحسوبة " + yi, "Projected " + yi), pct(illN), "", ""],
                [t("نقطة كل سنة", "Points a year"), f2(rate), "", ""],
                [t("سنوات للوصول لصفر", "Years to zero"), rate > 0 ? f1(li.v / rate) : "—", "", ""]]);
  b4 += formula(t("الأمية(س) = " + f1(li.v) + " − " + f2(rate) + " × " + yearsLeft + " = " + pct(illN) + "؛ والعكس: (" + f1(li.v) + " − " + f1(state.simIllTarget) + ") ÷ " + yearsLeft + " = " + (needRate !== null ? f2(needRate) : "—") + " نقطة سنوياً",
    "Illiteracy(y) = " + f1(li.v) + " − " + f2(rate) + " × " + yearsLeft + " = " + pct(illN) + "; reverse: (" + f1(li.v) + " − " + f1(state.simIllTarget) + ") ÷ " + yearsLeft + " = " + (needRate !== null ? f2(needRate) : "—") + " points a year"));
  b4 += note(t("هذا حساب خطي على نقاط مئوية، وليس نمواً أسياً: يفيد كسقف متفائل لأن الأمية تتركز في الفئات الأكبر التي لا تخرج من السكان بسرعة.",
    "This is linear arithmetic in percentage points, not exponential growth: it is an optimistic ceiling because illiteracy concentrates in older cohorts that leave the population slowly."));
  h += simCard("٤. إزالة الأمية", "4. Eliminating illiteracy", b4, "sim:ill");

  /* E. households */
  var lh = latest("hhsize", "PS") || latest("hhsize", "JO");
  var popLast = latest("pop", "PS") || latest("pop", "JO");
  if (lh) {
    var hhCount = popLast.v / state.simHhSize;
    var needSize = popLast.v / (popLast.v / lh.v * 1.2);
    var b5 = '<div class="ctls">' + ctl("simHhSize", t("متوسط حجم الأسرة المفترض", "Assumed mean household size"), '<input type="range" id="simHhSize" min="2" max="8" step="0.1" value="' + state.simHhSize + '"><output id="simHhSizeV">' + f2(state.simHhSize) + "</output>", "ctl:sim") + "</div>";
    b5 += figRow([[t("سكان فلسطين " + popLast.y, "Palestine population " + popLast.y), f0(popLast.v), "", ""],
                  [t("الأسر المطلوبة", "Households implied"), f0(hhCount), t("أسرة", "households"), ""],
                  [t("المقاس فعلاً " + lh.y, "Measured " + lh.y), f0(HH["PS"] ? HH["PS"][String(lh.y)].households : null), t("أسرة", "households"), ""],
                  [t("الفرق", "Difference"), f0(hhCount - (HH["PS"] ? HH["PS"][String(lh.y)].households : 0)), t("أسرة", "households"), ""]]);
    b5 += formula(t("عدد الأسر = عدد السكان ÷ متوسط الحجم = " + f0(popLast.v) + " ÷ " + f2(state.simHhSize) + " = " + f0(hhCount) + " أسرة",
      "households = population ÷ mean size = " + f0(popLast.v) + " ÷ " + f2(state.simHhSize) + " = " + f0(hhCount)));
    b5 += note(t("حجم الأسرة المقاس في آخر تعداد هو نقطة البداية؛ تحريك المؤشر يوضح أثر تغيّر حجم الأسرة على عدد المساكن المطلوبة وليس على عدد السكان.",
      "The measured household size is the starting point; moving the slider shows how a change in household size moves the number of dwellings needed, not the population."));
    h += simCard("٥. الأسر والمساكن", "5. Households and dwellings", b5, "sim:hh");
  }
  return h;
}

/* ---------- analyses ---------- */
function viewAnalyses() {
  var h = '<h2>' + esc(t("التحليلات", "Analyses")) + "</h2>";
  h += '<p class="lede">' + esc(t("كل تحليل بيجاوب سؤال واحد، وبعرض أرقامه ومعادلته بالأرقام الحقيقية والافتراض اللي وراه، وبينتهي بخلاصة مكتوبة.",
    "Each analysis answers one question, shows its figures and its formula with the real numbers, states the assumption behind it, and ends with a written conclusion.")) + "</p>";
  h += ex("screen:analyses");
  h += '<div class="card idx"><h3>' + esc(t("فهرس التحليلات", "Index of analyses")) + '</h3><div class="idx-grid">';
  SECS.forEach(function (s, si) {
    var items = ANA.filter(function (a) { return a.sec === si; });
    h += '<div class="idx-sec"><div class="idx-t">' + esc(t(s.ar, s.en)) + " (" + items.length + ")</div>" +
      items.map(function (a) { return '<a href="#ana-' + a.n + '" data-ana="' + a.n + '"><span class="toc-n">' + a.n + "</span>" + esc(t(a.t_ar, a.t_en)) + "</a>"; }).join("") + "</div>";
  });
  h += "</div></div>";
  ANA.forEach(function (a) {
    h += '<article class="ana" id="ana-' + a.n + '"><div class="ana-h"><div class="ana-n">' + a.n + "</div>" +
      '<div class="ana-ht"><div class="ana-t">' + esc(t(a.t_ar, a.t_en)) + '</div><div class="ana-s">' + esc(t(a.s_ar, a.s_en)) + "</div></div></div>" +
      '<div class="ana-b">' +
      figRow(a.figs.map(function (f) { return [esc(isAr() ? f[0] : f[1]), esc(f[2]), esc(isAr() ? f[3] : f[4])]; })) +
      '<div class="lbl">' + t("المعادلة", "Formula") + "</div>" + formula(t(a.f_ar, a.f_en)) +
      '<div class="lbl">' + t("الافتراض", "Assumption") + "</div>" + note(esc(t(a.a_ar, a.a_en))) +
      concl(esc(t(a.c_ar, a.c_en))) +
      prov(t(a.prov_ar, a.prov_en), a.prov_en) +
      "</div></article>";
  });
  return h;
}

/* ---------- sources ---------- */
function viewSources() {
  var M = D.meta || {};
  var h = '<h2>' + esc(t("المصادر والمنهج", "Sources and method")) + "</h2>";
  h += ex("screen:sources");
  h += '<div class="card"><h3>' + esc(t("المصدر", "The source")) + "</h3>";
  h += '<div class="ind-list">' +
    '<div class="ind-row"><div><b>' + esc(t("الجهة", "Publisher")) + "</b></div><div>" + esc(t("شعبة الإحصاء بالأمم المتحدة — قاعدة البيانات الديموغرافية (POP)", "United Nations Statistics Division — Demographic Statistics Database (POP)")) + '</div><div class="prov">' + nd("data.un.org") + "</div></div>" +
    '<div class="ind-row"><div><b>' + esc(t("صفحة المنتج", "Product page")) + "</b></div><div>" + nd("https://unstats.un.org/unsd/demographic-social/products/dyb/dybcensusdata/") + "</div><div class=\"prov\">" + esc(t("تعدادات ١٩٩٥ حتى الآن", "censuses 1995 to present")) + "</div></div>" +
    '<div class="ind-row"><div><b>' + esc(t("مسار التنزيل المستخدم", "Download path used")) + "</b></div><div>" + nd("https://data.un.org/legacy/Handlers/DownloadHandler.ashx?DataFilter=tableCode:N;countryCode:…&DataMartId=POP&Format=csv") + "</div><div class=\"prov\">" + esc(t("٢٦ ديسمبر ٢٠٢٦", "26 December 2026")) + "</div></div>" +
    '<div class="ind-row"><div><b>' + esc(t("الجداول", "Tables")) + "</b></div><div>" + esc(t("١، ٢٢، ٢٣، ٢٤، ٢٨، ٢٩، ٣٠، ٣١، ٣٢، ٤٠، ٤٤، ٥٠، ١٢٦", "1, 22, 23, 24, 28, 29, 30, 31, 32, 40, 44, 50, 126")) + "</div><div class=\"prov\">" + esc(t("١٣ جدولاً", "13 tables")) + "</div></div>" +
    "</div></div>";
  h += '<div class="card"><h3>' + esc(t("الترخيص وحدود الاستخدام التجاري", "Licence and commercial-use restriction")) + "</h3>";
  h += note("<b>" + esc(t("الترخيص كما تعلنه الأمم المتحدة", "Licence as the United Nations states it")) + ":</b> " +
    esc(t("بيانات ومعلومات موقع الأمم المتحدة متاحة للاستخدام غير التجاري مع ذكر المصدر؛ ويُطلب الإذن الكتابي للاستخدام التجاري أو لإعادة النشر مقابل مقابل مالي. الملف ده أداة تحليل شخصية، مش بينشر البيانات ولا بيبيعها.",
      "United Nations website data and metadata may be used for non-commercial purposes with attribution; written permission is required for commercial use or resale. This file is a personal analysis tool; it does not republish or sell the data.")), "warn");
  h += "</div>";
  h += '<div class="card"><h3>' + esc(t("المنهج والتحقق", "Method and checks")) + "</h3><ul class=\"plain\">" +
    "<li>" + esc(t("استُخدمت صفوف التعداد فقط (Census…) واستُبعدت صفوف التقديرات (Estimate…) تماماً، فالسلسلة تعدادات فعلية.", "Only Census rows were used; Estimate rows were excluded entirely, so every series is actual censuses.")) + "</li>" +
    "<li>" + esc(t("لكل دولة وسنة مفهوم تعداد واحد (حاضر أو مقيم)، ولا تُخلط الجولات المختلفة المفهوم في نقطة واحدة.", "Each country-year keeps one census concept (de facto or de jure); rounds with different concepts are never merged into one point.")) + "</li>" +
    "<li>" + esc(t("توزيع الأعمار يُبنى من عائلة واحدة (فئات خمسية أو سنوات مفردة)، ويُرفض أي جدول لا تجمع أجزاؤه إلى الإجمالي المطبوع.", "The age distribution is built from a single family (five-year bands or single years); a table whose parts do not add to its printed total is rejected.")) + "</li>" +
    "<li>" + esc(t("سكربت تحقق مستقل بيعيد حساب ثلاثين رقماً من ملفات CSV الخام بكود منفصل، ويقارنها بما الصفحة بتطبعه في متصفح حقيقي.", "An independent verification script recomputes thirty figures from the raw CSV files with separate code and compares them with what the page prints in a real browser.")) + "</li>" +
    "<li>" + esc(t("اختبار ذاتي بيفتح الشاشات الست في اللغتين، ويمشي على كل مؤشر وكل تحليل وكل شرح، ويبلّغ عن أي خطأ JavaScript.", "A built-in self-test opens all six screens in both languages, walks every indicator, every analysis and every explanation, and reports any JavaScript error.")) + "</li>" +
    "</ul></div>";
  h += '<div class="card"><h3>' + esc(t("الحدود — ما لا تقوله هذه البيانات", "Limits — what these data do not say")) + "</h3><ul class=\"plain\">" +
    "<li>" + esc(t("نقاط قليلة: أكثر المؤشرات لها نقطة إلى ثلاث نقاط لكل دولة، فلا يمكن استخراج اتجاه إحصائي موثوق منها.", "Few points: most indicators have one to three points per country, so no reliable statistical trend can be fitted.")) + "</li>" +
    "<li>" + esc(t("السنة تختلف بين الدول، وأي مجموع إقليمي هو مجموع تقديري لا سنة واحدة.", "Years differ by country, and any regional total is an indicative sum, not a single year.")) + "</li>" +
    "<li>" + esc(t("سن الأساس يختلف: جدول الحالة الزواجية قد يكون ١٥+ أو ١٦+ أو ١٨+ حسب الدولة والجولة، والمقارنة الصحيحة هي فئة عمرية ثابتة.", "The base age differs: the marital-status table may be 15+, 16+ or 18+ by country and round, so the valid comparison is a fixed age band.")) + "</li>" +
    "<li>" + esc(t("الغياب ليس صفراً: الخانة الفارغة تعني أن الجدول غير منشور، ولم تُقدَّر أو تُستوفَ بالقيم.", "Absence is not zero: an empty cell means the table is not published, and nothing was estimated or interpolated.")) + "</li>" +
    "<li>" + esc(t("سنة ٢٠٠٦ للأمية المصرية مستبعدة لخطأ واضح في الملف المصدر (تبديل القارئ والأمي)، ومذكورة في التحليل ١٢٢.", "Egypt's 2006 illiteracy year is excluded for a clear fault in the source file (literate and illiterate swapped), and is documented in analysis 122.")) + "</li>" +
    "</ul></div>";
  h += '<div class="card"><h3>' + esc(t("تنزيل البيانات", "Download the data")) + "</h3>" +
    '<button type="button" class="btn" id="btnAll">' + esc(t("تنزيل كل المؤشرات (CSV)", "Download every indicator (CSV)")) + "</button>" + ex("ctl:export") + "</div>";
  return h;
}

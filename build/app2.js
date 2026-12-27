/* ===== explanations ===== */
var EX = {};
EX["screen:overview"] = {
  what: ["الصفحة دي بتعرض أهم ستة أرقام لتعداد مصر ٢٠١٧، ورسم لعدد سكان مصر في كل تعداد من ١٩٦٠، وجدول بيقول كل مؤشر متاح في كام دولة وفي أنهي جدول.",
         "This screen shows the six headline numbers of Egypt's 2017 census, a chart of Egypt's population at every census since 1960, and a table saying how many countries each indicator covers and which table it comes from."],
  ana: ["زي غلاف تقرير: أول صفحة بتوريك أهم أرقام وبتقولك باقي التقرير فين، مش بتحاول تقول كل حاجة.",
        "Like the cover of a report: it shows the numbers that matter most and tells you where the rest lives, without trying to say everything."],
  where: ["كل رقم من جداول تعدادات الأمم المتحدة في قاعدة البيانات الديموغرافية (data.un.org)، ورقم الجدول مكتوب تحت كل رقم. تاريخ التنزيل وصيغة الطلب مكتوبين في صفحة المصادر.",
          "Every number comes from the UN Demographic Statistics Database tables on data.un.org, with the table number printed under each figure. The download date and request path are on the sources screen."],
  why: ["عشان تاخد صورة سريعة عن مصر في نص دقيقة، وفي نفس الوقت تقدر ترجع لأي رقم وتعرف جدوله وسنته.",
        "So you get a quick picture of Egypt in half a minute while still being able to trace any number back to its table and year."]
};
EX["screen:series"] = {
  what: ["الصفحة دي بتعرض مؤشر واحد سنة بسنة لدولة واحدة. المؤشرات معظمها موجودة في تعدادات قليلة، والسنة الغائبة بتفضل فاضية ومكتوب إنها غائبة.",
         "This screen shows one indicator year by year for one country. Most indicators exist for only a few census rounds, and a missing year stays empty and is named as missing."],
  ana: ["زي شهادة ميلاد: فيها تاريخ واحد. لو عايز تعرف الشخص كبر إزاي لازم شهادات من سنين تانية. هنا كل تعداد شهادة واحدة، وعدد الشهادات بيختلف من مؤشر لمؤشر.",
        "Like a birth certificate: it carries one date. To see how someone grew you need certificates from other years. Here each census is one certificate, and the number of certificates differs by indicator."],
  where: ["من جدول الأمم المتحدة الخاص بالمؤشر؛ الجدول مكتوب تحت الرسم، وسنة كل نقطة هي سنة التعداد كما أبلغتها الدولة.",
          "From the UN table for that indicator; the table number is printed under the chart, and each point's year is the census year the country reported."],
  why: ["عشان تفرّق بين «القيمة صفر» و«القيمة مش منشورة». الفراغ مش صفر، والسنة الغائبة مكتوب اسمها صريح.",
        "So you can tell a published zero from an unpublished value. An empty cell is not zero, and the missing year is named explicitly."]
};
EX["screen:compare"] = {
  what: ["الصفحة دي بتقارن الدول العشرين في مؤشر واحد، كل دولة في آخر تعداد لها، مرتّبة من الأعلى للأقل.",
         "This screen compares the twenty countries on one indicator, each at its own latest census, ranked from highest to lowest."],
  ana: ["زي ترتيب فصول المدرسة في امتحان واحد: الترتيب بيوريك مين فوق ومين تحت، لكنه مش بيقولك ليه.",
        "Like ranking school classes on one exam: the order shows who is above and below, but not why."],
  where: ["من نفس جدول المؤشر، بأحدث سنة متاحة لكل دولة على حدة، والسنة مكتوبة جنب كل دولة في الجدول.",
          "From the same indicator table, using each country's own latest available year, with the year printed beside each country in the table."],
  why: ["عشان تشوف حجم الفرق بين الدول برقم. الفرق بين أعلى دولة وأقل دولة هو أهم سطر في الصفحة.",
        "So you can see the size of the gap as a number. The difference between the top and bottom country is the most important line here."]
};
EX["screen:simulate"] = {
  what: ["الصفحة دي بتحوّل الأرقام المقاسة إلى حسابات مستقبلية بمعادلة ظاهرة: تختار معدل نمو أو هدف، والتطبيق يحسب النتيجة ويقولك إيه اللي مقاس وإيه اللي محسوب.",
         "This screen turns measured numbers into forward arithmetic with a visible formula: you pick a growth rate or a target, and the app computes the result while marking what is measured and what is calculated."],
  ana: ["زي ما تحسب مدة الوصول بالعربية على طريق سريع: المسافة الحقيقية معروفة، والسرعة اختيارك، والزمن نتيجة حساب لا وعد.",
        "Like estimating a car trip: the distance is real, the speed is your choice, and the time is arithmetic rather than a promise."],
  where: ["نقطة البداية دايماً آخر تعداد مقاس. أي نقطة بعدها محسوبة بمعادلة مكتوبة على الشاشة، ومعلّمة بخط متقطع في الرسم.",
          "The starting point is always the last measured census. Any later point is computed with the formula printed on screen and drawn as a dashed line."],
  why: ["عشان تشوف أثر قرار: لو النمو استمر كده، أو لو الأمية نزلت بالمعدل ده، النتيجة كام سنة. والعكس: الهدف بيقولك المعدل المطلوب.",
        "So you can see what a rate implies: if growth continues, or illiteracy falls at a given pace, how many years it takes. And the reverse: a target tells you the rate required."]
};
EX["screen:analyses"] = {
  what: ["الصفحة دي فيها كل التحليلات مرقّمة في أقسام. كل تحليل بيجاوب سؤال واحد ويعرض أرقامه ومعادلته بالأرقام الحقيقية والافتراض اللي وراه، وينتهي بخلاصة.",
         "This screen holds every numbered analysis in sections. Each answers one question, shows its figures, its formula with the real numbers, the assumption behind it, and ends with a conclusion."],
  ana: ["زي صفحة في تقرير إحصائي: سؤال، جدول صغير، معادلة، ثم سطر يقولك يعني إيه.",
        "Like a page in a statistical report: a question, a small table, a formula, then a line saying what it means."],
  where: ["كل تحليل بيذكر جدوله وسنته في آخر سطر، والأرقام كلها من نفس قاعدة بيانات الأمم المتحدة المستخدمة في باقي الشاشات.",
          "Each analysis names its table and year on its last line, and every number comes from the same UN database used on the other screens."],
  why: ["عشان تقدر تتحقق من أي استنتاج: الأرقام والمعادلة والافتراض كلهم مكتوبين، فتقدر تعيد الحساب بنفسك.",
        "So any conclusion can be checked: the figures, the formula and the assumption are all printed, and you can redo the arithmetic yourself."]
};
EX["screen:sources"] = {
  what: ["الصفحة دي بتقول الأرقام جت من فين، وإيه ترخيص المصدر، وإيه اللي التطبيق مش قادر يقوله، وإزاي اتأكدنا من الأرقام.",
         "This screen says where the numbers come from, what the source's licence is, what the app cannot say, and how the numbers were checked."],
  ana: ["زي صفحة المراجع في آخر كتاب: مش الجزء الممتع، لكنها اللي تخلي الكتاب ينفع كمرجع.",
        "Like the references page of a book: not the fun part, but the part that makes it usable as a reference."],
  where: ["من صفحة تعدادات الأمم المتحدة نفسها، ومن ملفات التنزيل المسجّلة بالاسم والتاريخ والحجم.",
          "From the UN census-datasets page itself, and from the download files recorded by name, date and size."],
  why: ["عشان تعرف بالظبط إيه اللي تقدر تنشره وإيه اللي محتاج إذن، وإيه اللي الأرقام دي مش بتقيسه أصلاً.",
        "So you know exactly what you may publish, what needs permission, and what these numbers do not measure at all."]
};
EX["ctl:ind"] = {
  what: ["اختيار المؤشر بيغيّر السلسلة المعروضة كلها: اسم الوحدة والكسور العشرية والجدول المصدر.",
         "Choosing an indicator changes the whole series shown: its unit, its decimals and its source table."],
  ana: ["زي ما تختار عمود في جدول كبير: نفس الجدول، عمود مختلف.",
        "Like picking a different column in a large table: same table, different column."],
  where: ["قائمة المؤشرات مبنية من الجداول اللي اتزّلت، ومفيش مؤشر محسوب من غير رقم خام تحته.",
          "The indicator list is built from the downloaded tables; no indicator exists without a raw figure behind it."],
  why: ["عشان تتنقل بين الأبعاد بسرعة من غير ما تفتح ملفات.",
        "So you can move between dimensions quickly without opening files."]
};
EX["ctl:ent"] = {
  what: ["اختيار الدولة بيحدد مين السكان المعروضين؛ كل دولة لها سنوات تعدادها الخاصة.",
         "Choosing a country sets whose population is shown; each country has its own census years."],
  ana: ["زي ما تختار مدينة في تطبيق طقس: نفس المؤشر، مكان مختلف.",
        "Like choosing a city in a weather app: same measure, different place."],
  where: ["أسماء الدول كما وردت في قاعدة الأمم المتحدة، بدون تغيير.",
          "Country names as they appear in the UN database, unchanged."],
  why: ["عشان تقارن مسار دولة بمسار دولة تانية بنفس المؤشر.",
        "So you can follow one country's path against another on the same measure."]
};
EX["ctl:export"] = {
  what: ["الزرار بينزّل البيانات المعروضة كملف CSV يفتح في إكسل، بالعربي والإنجليزي في نفس الملف.",
         "The button downloads the data on screen as a CSV file that opens in Excel, with Arabic and English in the same file."],
  ana: ["زي ما تاخد نسخة من الجدول معاك بدل ما تصوره.",
        "Like taking a copy of the table with you instead of photographing it."],
  where: ["من نفس البيانات المحفوظة داخل الملف، بدون أي اتصال بالإنترنت.",
          "From the same data stored inside the file, with no internet connection."],
  why: ["عشان تقدر تعمل حسابك الخاص في إكسل وتتحقق من أي رقم.",
        "So you can do your own arithmetic in Excel and check any figure."]
};
EX["ctl:lang"] = {
  what: ["التبديل بين العربية والإنجليزية بيغيّر كل النصوص والاتجاه، والأرقام تفضل زي ما هي.",
         "Switching between Arabic and English changes every label and the text direction; the numbers stay the same."],
  ana: ["زي ما تقلب كتاب مترجم: نفس الصفحة بلغة تانية.",
        "Like turning a translated book: the same page in another language."],
  where: ["الترجمة مكتوبة يدوياً لكل نص، مش مترجمة آلياً، والأرقام مشتركة بين اللغتين.",
          "Every label is written by hand in both languages rather than machine-translated, and the numbers are shared."],
  why: ["عشان تقدر تقرا وتشارك بنفس اللغة اللي تناسبك أو تناسب اللي هتشاركه معاه.",
        "So you can read and share in whichever language suits you or the person you send it to."]
};

/* ---------- tabs and state ---------- */
var TABS = [
  { id: "overview", ar: "نظرة عامة", en: "Overview" },
  { id: "series", ar: "السلاسل", en: "Series" },
  { id: "compare", ar: "المقارنة", en: "Comparison" },
  { id: "simulate", ar: "المحاكاة", en: "Simulation" },
  { id: "analyses", ar: "التحليلات", en: "Analyses" },
  { id: "sources", ar: "المصادر والمنهج", en: "Sources and method" }
];
var state = { tab: "overview", ind: "pop", ent: "EG", cmp: "median_age", simPopRate: 1.8, simPopYear: 2040,
  simPopTarget: 150000000, simUrbRate: 0.6, simUrbYear: 2040, simAgeTarget: 10, simAgeRate: 3,
  simIllTarget: 10, simIllRate: 1.0, simHhSize: 3.6, simGap: "illit" };

function renderTabs() {
  var h = "";
  TABS.forEach(function (tb) {
    h += '<button type="button" role="tab" data-tab="' + tb.id + '" aria-selected="' + (state.tab === tb.id) + '">' + esc(t(tb.ar, tb.en)) + "</button>";
  });
  el("tabs").innerHTML = h;
}
function renderHead() {
  el("appTitle").textContent = t("تعدادات الأمم المتحدة", "UN population census datasets");
  el("appSub").textContent = t("قاعدة البيانات الديموغرافية — ٢٠ دولة، تعدادات ١٩٤٨ إلى ٢٠٢٤", "Demographic Statistics Database — 20 countries, censuses 1948 to 2024");
  document.documentElement.lang = LANG;
  document.documentElement.dir = isAr() ? "rtl" : "ltr";
  var segs = document.querySelectorAll(".seg button");
  for (var i = 0; i < segs.length; i++) segs[i].setAttribute("aria-pressed", String(segs[i].getAttribute("data-lang") === LANG));
  var dl = document.querySelector("[data-deflang]");
  if (dl) dl.value = DEFLANG;
  el("lblDefault").textContent = t("اللغة الافتراضية", "Default language");
}
function setLang(l) { LANG = l === "en" ? "en" : "ar"; lsSet("unc.lang", LANG); render(); }
function setDefLang(l) { DEFLANG = l === "en" ? "en" : "ar"; lsSet("unc.deflang", DEFLANG); renderHead(); }
function ctl(id, label, inner, key) {
  return '<div class="ctl"><label for="' + id + '">' + esc(label) + "</label>" + inner + ex(key) + "</div>";
}
function sel(id, opts, cur) {
  var h = '<select id="' + id + '">';
  opts.forEach(function (o) { h += '<option value="' + o[0] + '"' + (o[0] === cur ? " selected" : "") + ">" + esc(o[1]) + "</option>"; });
  return h + "</select>";
}

/* ---------- overview ---------- */
var KPI = ["pop", "urbanshare", "median_age", "illit", "depratio", "foreigner"];
function kpiCard(k) {
  var l = latest(k, "EG");
  var prev = null, ys = years(k, "EG");
  if (ys.length > 1) prev = { y: ys[ys.length - 2], v: val(k, "EG", ys[ys.length - 2]) };
  var h = '<div class="kpi"><div class="kpi-l">' + esc(iname(k)) + '</div><div class="kpi-v">' + (l ? ival(k, l.v) : "—") +
    '<span class="kpi-u">' + esc(iunit(k)) + "</span></div>";
  h += '<div class="kpi-n">' + (l ? t("مصر · تعداد ", "Egypt · census ") + l.y : t("غير منشور", "Not published"));
  if (prev) h += " · " + t("سابقاً ", "previously ") + ival(k, prev.v) + " (" + prev.y + ")";
  return h + "</div></div>";
}
function viewOverview() {
  var h = '<h2>' + esc(t("تعدادات الأمم المتحدة — نظرة عامة", "UN population census datasets — overview")) + "</h2>";
  h += '<p class="lede">' + esc(t("عشرون دولة، من تعداد ١٩٤٨ إلى تعداد ٢٠٢٤، كل رقم منسوب إلى جدوله وسنته. مصر أولاً ثم السعودية والمغرب والأردن وتركيا وجنوب أفريقيا والدول المجاورة.",
    "Twenty countries, from the 1948 census to the 2024 census, every figure tied to its table and year. Egypt first, then Saudi Arabia, Morocco, Jordan, Türkiye, South Africa and the neighbouring countries.")) + "</p>";
  h += ex("screen:overview");
  h += '<div class="grid g4">' + KPI.map(kpiCard).join("") + "</div>";
  h += '<div class="card"><h3>' + esc(t("سكان مصر في كل تعداد", "Egypt's population at every census")) + "</h3>";
  var ys = years("pop", "EG");
  h += svgLine([{ label: t("عدد السكان", "Population"), color: COLORS[0], pts: ys.map(function (y) { return [y, val("pop", "EG", y)]; }) }],
    { dec: 0, abbr: true, height: 300, aria: t("سكان مصر", "Egypt population") });
  h += prov("الجدول ١ — تعدادات مصر ١٩٦٠، ١٩٦٦، ١٩٧٦، ١٩٨٦، ١٩٩٦، ٢٠٠٦، ٢٠١٧", "Table 1 — Egyptian censuses 1960, 1966, 1976, 1986, 1996, 2006, 2017");
  h += "</div>";
  var rows = [];
  IKEYS.forEach(function (k) {
    var cs = Object.keys(SER[k] || {});
    if (!cs.length) return;
    var pts = 0; cs.forEach(function (c) { pts += years(k, c).length; });
    rows.push([esc(iname(k)), String(cs.length), String(pts), "t" + IND[k].tab]);
  });
  h += '<div class="card"><h3>' + esc(t("تغطية المؤشرات", "Indicator coverage")) + "</h3>";
  h += tbl([t("المؤشر", "Indicator"), t("عدد الدول", "Countries"), t("عدد النقاط", "Data points"), t("الجدول", "Table")], rows);
  h += note(t("الغطاء يختلف: مؤشرات مثل عدد السكان موجودة لكل الدول، ومؤشرات مثل حجم الأسرة منشورة في خمس دول فقط. الخانة الفارغة تعني غير منشور، وليست صفراً.",
    "Coverage differs: population exists for every country, while household size is published for five only. An empty cell means unpublished, never zero."));
  h += "</div>";
  return h;
}

/* ---------- series ---------- */
function viewSeries() {
  var k = state.ind, c = state.ent;
  var h = '<h2>' + esc(t("السلاسل", "Series")) + "</h2>";
  h += ex("screen:series");
  h += '<div class="ctls">' +
    ctl("selInd", t("المؤشر", "Indicator"), sel("selInd", IKEYS.map(function (x) { return [x, iname(x)]; }), k), "ctl:ind") +
    ctl("selEnt", t("الدولة", "Country"), sel("selEnt", CLIST.map(function (x) { return [x.c, cname(x.c)]; }), c), "ctl:ent") +
    "</div>";
  var ys = years(k, c);
  if (!ys.length) {
    return h + note(t("هذا المؤشر غير منشور لهذه الدولة في قاعدة الأمم المتحدة. لم يتم تقديره أو تعويضه.",
      "This indicator is not published for this country in the UN database. It has not been estimated or filled in."), "warn");
  }
  var pts = ys.map(function (y) { return [y, val(k, c, y)]; });
  var v0 = val(k, c, ys[0]), v1 = val(k, c, ys[ys.length - 1]);
  var g = ys.length > 1 ? cagr(v0, v1, ys[ys.length - 1] - ys[0]) : null;
  h += '<div class="card"><h3>' + esc(iname(k) + " — " + cname(c)) + "</h3>";
  h += figRow([[t("آخر قيمة", "Latest"), ival(k, v1) + " " + esc(iunit(k)), "", ys[ys.length - 1] + ""],
               [t("أول قيمة", "First"), ival(k, v0), "", ys[0] + ""],
               [t("التغيّر السنوي", "Annual change"), g === null ? "—" : sgn(g, 2) + "%", "", ""],
               [t("عدد التعدادات", "Censuses"), String(ys.length), "", ""]]);
  h += svgLine([{ label: iname(k), color: COLORS[0], pts: pts }], { dec: IND[k].dec, abbr: !!IND[k].big, height: 300, aria: iname(k) });
  h += prov("t" + IND[k].tab + " — " + (isAr() ? IND[k].ar : IND[k].en), "Table " + IND[k].tab + " — " + IND[k].en);
  var rows = ys.map(function (y) { return [String(y), '<span data-v="' + k + "|" + c + "|" + y + '">' + ival(k, val(k, c, y)) + "</span>"]; });
  h += tbl([t("سنة التعداد", "Census year"), t("القيمة", "Value") + " (" + esc(iunit(k)) + ")"], rows);
  h += note(t("كل سطر تعداد فعلي. السنوات غير الموجودة في الجدول غير منشورة ولا تُستنتج بالاستيفاء.",
    "Every row is an actual census. Years absent from the table are unpublished and are not interpolated."));
  h += "</div>";
  return h;
}

/* ---------- comparison ---------- */
function viewCompare() {
  var k = state.cmp;
  var h = '<h2>' + esc(t("المقارنة بين الدول", "Comparison across countries")) + "</h2>";
  h += ex("screen:compare");
  h += '<div class="ctls">' + ctl("selCmp", t("المؤشر", "Indicator"), sel("selCmp", IKEYS.map(function (x) { return [x, iname(x)]; }), k), "ctl:ind") + "</div>";
  var rows = [];
  CLIST.forEach(function (cc) {
    var l = latest(k, cc.c);
    if (l && l.v !== null) rows.push({ c: cc.c, y: l.y, v: l.v });
  });
  if (!rows.length) return h + note(t("لا توجد بيانات لهذا المؤشر.", "No data for this indicator."), "warn");
  rows.sort(function (a, b) { return b.v - a.v; });
  var hi = rows[0], lo = rows[rows.length - 1];
  h += '<div class="card"><h3>' + esc(iname(k)) + "</h3>";
  h += figRow([[t("أعلى دولة", "Highest"), cname(hi.c), "", hi.y + ""],
               [t("قيمتها", "Value"), ival(k, hi.v) + " " + esc(iunit(k)), "", ""],
               [t("أدنى دولة", "Lowest"), cname(lo.c), "", lo.y + ""],
               [t("المدى", "Range"), fmt(hi.v - lo.v, IND[k].dec), "", ""]]);
  h += svgBars(rows.map(function (r) {
    return { label: cname(r.c), v: r.v, color: r.c === "EG" ? COLORS[2] : COLORS[0] };
  }), { dec: IND[k].dec, aria: iname(k) });
  h += prov("t" + IND[k].tab + " — " + (isAr() ? "آخر تعداد لكل دولة" : "latest census of each country"),
    "Table " + IND[k].tab + " — latest census of each country");
  h += tbl([t("الدولة", "Country"), t("سنة التعداد", "Census year"), t("القيمة", "Value")],
    rows.map(function (r) { return [esc(cname(r.c)), String(r.y), ival(k, r.v) + " " + esc(iunit(k))]; }));
  h += note(t("السنة تختلف من دولة لأخرى، فالمقارنة ترتيب لا سنة واحدة. الدولة الملوّنة هي مصر.",
    "The year differs by country, so this is a ranking rather than one single year. Egypt is the highlighted bar."));
  h += "</div>";
  return h;
}

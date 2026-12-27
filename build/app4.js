EX["ctl:sim"] = {
  what: ["المتحكم بيفيّر رقم في معادلة مكتوبة؛ مفيش أي رقم مخفي أو نموذج صندوق أسود.",
         "The control changes a number inside a printed formula; there is no hidden figure and no black-box model."],
  ana: ["زي ما تغيّر السرعة في حاسبة الطريق: المعادلة ثابتة والنتيجة تتحرك.",
        "Like changing the speed in a trip calculator: the formula is fixed and the result moves."],
  where: ["نقطة البداية من آخر تعداد مقاس في الجدول المذكور فوق البطاقة.",
          "The starting point is the last measured census in the table named above the card."],
  why: ["عشان تشوف حساسية النتيجة للمعدل: إيه اللي يتغير لو النمو زاد نصف نقطة.",
        "So you can see how sensitive the result is to the rate: what changes if growth moves half a point."]
};

/* ---------- render ---------- */
function render() {
  renderHead(); renderTabs();
  var v = el("view"), h = "";
  if (state.tab === "overview") h = viewOverview();
  else if (state.tab === "series") h = viewSeries();
  else if (state.tab === "compare") h = viewCompare();
  else if (state.tab === "simulate") h = viewSimulate();
  else if (state.tab === "analyses") h = viewAnalyses();
  else h = viewSources();
  v.innerHTML = h;
  window.scrollTo(0, 0);
}
function allRows() {
  var rows = [[t("المؤشر", "Indicator"), t("الدولة", "Country"), t("السنة", "Year"), t("القيمة", "Value"), t("الوحدة", "Unit"), t("الجدول", "Table")]];
  IKEYS.forEach(function (k) {
    Object.keys(SER[k] || {}).forEach(function (c) {
      years(k, c).forEach(function (y) { rows.push([IND[k].en, CN[c] ? CN[c].en : c, y, val(k, c, y), IND[k].ue, "t" + IND[k].tab]); });
    });
  });
  return rows;
}
function csvDownload(name, rows) {
  var out = rows.map(function (r) {
    return r.map(function (c) {
      var s = c === null || c === undefined ? "" : String(c);
      return /[",\r\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
    }).join(",");
  }).join("\r\n");
  var blob = new Blob(["\ufeff" + out], { type: "text/csv;charset=utf-8" });
  var a = document.createElement("a");
  a.href = URL.createObjectURL(blob); a.download = name;
  document.body.appendChild(a); a.click();
  setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1200);
}

/* ---------- events ---------- */
function bind() {
  document.addEventListener("click", function (e) {
    var tabBtn = e.target.closest ? e.target.closest("#tabs button") : null;
    if (tabBtn) { state.tab = tabBtn.getAttribute("data-tab"); render(); return; }
    var lb = e.target.closest ? e.target.closest(".seg button[data-lang]") : null;
    if (lb) { setLang(lb.getAttribute("data-lang")); return; }
    var an = e.target.closest ? e.target.closest("a[data-ana]") : null;
    if (an) {
      var id = "ana-" + an.getAttribute("data-ana");
      var node = document.getElementById(id);
      if (node) { node.scrollIntoView({ block: "start" }); }
      return;
    }
    var b = e.target.closest ? e.target.closest("button#btnAll") : null;
    if (b) { csvDownload("un-census-indicators.csv", allRows()); }
  });
  document.addEventListener("change", function (e) {
    var id = e.target.id;
    if (id === "selInd") { state.ind = e.target.value; render(); }
    else if (id === "selEnt") { state.ent = e.target.value; render(); }
    else if (id === "selCmp") { state.cmp = e.target.value; render(); }
    else if (id === "simPopRate") { state.simPopRate = +e.target.value; render(); }
    else if (id === "simPopYear") { state.simPopYear = +e.target.value; render(); }
    else if (id === "simPopTarget") { state.simPopTarget = +e.target.value; render(); }
    else if (id === "simUrbRate") { state.simUrbRate = +e.target.value; render(); }
    else if (id === "simUrbYear") { state.simUrbYear = +e.target.value; render(); }
    else if (id === "simAgeRate") { state.simAgeRate = +e.target.value; render(); }
    else if (id === "simAgeTarget") { state.simAgeTarget = +e.target.value; render(); }
    else if (id === "simIllRate") { state.simIllRate = +e.target.value; render(); }
    else if (id === "simIllTarget") { state.simIllTarget = +e.target.value; render(); }
    else if (id === "simHhSize") { state.simHhSize = +e.target.value; render(); }
    else if (e.target.hasAttribute("data-deflang")) { setDefLang(e.target.value); }
  });
  document.addEventListener("input", function (e) {
    var id = e.target.id;
    var map = { simPopRate: "simPopRateV", simPopYear: "simPopYearV", simUrbRate: "simUrbRateV", simUrbYear: "simUrbYearV",
      simAgeRate: "simAgeRateV", simIllRate: "simIllRateV", simHhSize: "simHhSizeV", simPopTarget: "simPopTargetV",
      simAgeTarget: "simAgeTargetV", simIllTarget: "simIllTargetV" };
    if (map[id] && el(map[id])) el(map[id]).textContent = e.target.value;
  });
}

/* ---------- self test ---------- */
function selftest() {
  var errs = [], checks = 0;
  var prevErr = window.onerror;
  window.onerror = function (m, s, l) { errs.push(m + " @" + l); };
  function chk(c, msg) { checks++; if (!c) errs.push("FAIL: " + msg); }
  function click(e) { if (!e) return false; e.dispatchEvent(new MouseEvent("click", { bubbles: true, cancelable: true })); return true; }
  function setv(id, v) { var e = el(id); if (!e) return false; e.value = String(v); e.dispatchEvent(new Event("change", { bubbles: true })); return true; }
  chk(ANA.length >= 100, "analyses count " + ANA.length);
  chk(TABS.length === 6, "screen count " + TABS.length);
  ["ar", "en"].forEach(function (lg) {
    var segs = document.querySelectorAll(".seg button");
    chk(segs.length >= 2, "language buttons " + lg);
    click(segs[lg === "ar" ? 0 : 1]);
    chk(LANG === lg, "language switch " + lg);
    TABS.forEach(function (tb) {
      var b = document.querySelector('#tabs button[data-tab="' + tb.id + '"]');
      chk(click(b), "tab " + tb.id + " " + lg);
      chk(el("view").children.length > 0, "empty view " + tb.id + " " + lg);
      var dets = document.querySelectorAll("details.explain");
      chk(dets.length > 0, "explanations " + tb.id + " " + lg);
      for (var i = 0; i < dets.length; i++) dets[i].open = true;
      if (tb.id === "overview") chk(document.querySelectorAll(".kpi").length === KPI.length, "kpi " + lg);
      if (tb.id === "series" || tb.id === "compare" || tb.id === "overview") chk(document.querySelectorAll("svg.chart").length >= 1 || /not published|غير منشور/.test(el("view").textContent), "chart " + tb.id + " " + lg);
      if (tb.id === "simulate") chk(document.querySelectorAll(".card.sim").length >= 4, "sim cards " + lg);
    });
    state.tab = "analyses"; render();
    var arts = document.querySelectorAll("article.ana");
    chk(arts.length === ANA.length, "analyses rendered " + arts.length + " " + lg);
    var links = document.querySelectorAll("a[data-ana]");
    chk(links.length === ANA.length, "index links " + lg);
    for (var a = 0; a < arts.length; a++) {
      var art = arts[a], body = art.querySelector(".ana-b");
      chk(!!body && body.textContent.replace(/\s/g, "").length > 80, "body " + (a + 1) + " " + lg);
      chk(!!art.querySelector(".figs"), "figures " + (a + 1) + " " + lg);
      chk(!!art.querySelector(".formula"), "formula " + (a + 1) + " " + lg);
      chk(!!art.querySelector(".concl"), "conclusion " + (a + 1) + " " + lg);
      chk(/\d/.test(body.textContent), "number " + (a + 1) + " " + lg);
      if (a % 23 === 0) click(links[a]);
    }
    IKEYS.forEach(function (k) {
      state.tab = "series"; render();
      chk(setv("selInd", k), "series select " + k + " " + lg);
      chk(el("view").textContent.length > 60, "series " + k + " " + lg);
      state.tab = "compare"; render();
      chk(setv("selCmp", k), "compare select " + k + " " + lg);
      chk(el("view").textContent.length > 60, "compare " + k + " " + lg);
    });
    CLIST.forEach(function (cc) {
      state.tab = "series"; render();
      chk(setv("selEnt", cc.c), "entity " + cc.c + " " + lg);
      chk(el("view").textContent.length > 60, "series entity " + cc.c + " " + lg);
    });
    [["simPopRate", "2.2"], ["simPopYear", "2050"], ["simPopTarget", "180000000"], ["simUrbRate", "1.4"],
     ["simUrbYear", "2060"], ["simAgeRate", "2.5"], ["simAgeTarget", "15"], ["simIllRate", "0.8"],
     ["simIllTarget", "5"], ["simHhSize", "3.1"]].forEach(function (p) {
      state.tab = "simulate"; render();
      chk(setv(p[0], p[1]), "control " + p[0] + " " + lg);
      chk(el("view").textContent.length > 200, "sim after " + p[0] + " " + lg);
      chk(document.querySelectorAll("svg.chart").length >= 1, "sim chart after " + p[0] + " " + lg);
    });
    state.tab = "sources"; render();
    chk(click(el("btnAll")), "csv button " + lg);
    var dl = document.querySelector("[data-deflang]");
    if (dl) { dl.value = lg === "ar" ? "en" : "ar"; dl.dispatchEvent(new Event("change", { bubbles: true })); chk(DEFLANG === (lg === "ar" ? "en" : "ar"), "deflang " + lg); }
    else chk(false, "deflang control " + lg);
    state.simPopRate = 1.8; state.simPopYear = 2040; state.simPopTarget = 150000000; state.simUrbRate = 0.6;
    state.simUrbYear = 2040; state.simAgeRate = 3; state.simAgeTarget = 10; state.simIllRate = 1; state.simIllTarget = 10; state.simHhSize = 3.6;
  });
  try { var rows = allRows(); chk(rows.length > 200, "allRows " + rows.length); } catch (e) { errs.push("allRows " + e.message); }
  window.onerror = prevErr;
  LANG = DEFLANG; lsSet("unc.lang", LANG);
  state.tab = "overview"; state.ind = "pop"; state.ent = "EG"; state.cmp = "median_age"; render();
  var out = { ok: errs.length === 0, errors: errs.slice(0, 30), errorCount: errs.length, checks: checks,
    analyses: ANA.length, screens: TABS.length, languages: 2, indicators: IKEYS.length, countries: CLIST.length,
    explanations: Object.keys(EX).length };
  var pre = document.createElement("pre");
  pre.id = "selftest-out";
  pre.textContent = "SELFTEST " + JSON.stringify(out);
  document.body.appendChild(pre);
  document.title = (out.ok ? "SELFTEST-PASS " : "SELFTEST-FAIL ") + JSON.stringify(out);
  return out;
}

/* ---------- verification export: the exact strings the page prints ---------- */
function verifyDump() {
  /* every analysis figure as rendered, plus the series values on the series screen */
  var out = { analyses: [], series: {}, meta: {} };
  state.tab = "analyses"; render();
  var arts = document.querySelectorAll("article.ana");
  for (var i = 0; i < arts.length; i++) {
    var n = i + 1;
    var figs = [];
    var f = arts[i].querySelectorAll(".fig");
    for (var j = 0; j < f.length; j++) figs.push([f[j].querySelector(".fl").textContent, f[j].querySelector(".fv").textContent]);
    out.analyses.push({ n: n, figs: figs });
  }
  IKEYS.forEach(function (k) {
    CLIST.forEach(function (cc) {
      if (!years(k, cc.c).length) return;
      state.tab = "series"; state.ind = k; state.ent = cc.c; render();
      var nodes = document.querySelectorAll("[data-v]");
      for (var i2 = 0; i2 < nodes.length; i2++) out.series[nodes[i2].getAttribute("data-v")] = nodes[i2].textContent;
    });
  });
  var pre = document.createElement("pre");
  pre.id = "verify-out";
  pre.textContent = "VERIFY " + JSON.stringify(out);
  document.body.appendChild(pre);
  document.title = "VERIFY-READY";
}

/* ---------- boot ---------- */
function boot() {
  try {
    var q = location.search.match(/[?&]lang=(ar|en)/);
    if (q) LANG = q[1];
    var tb = location.search.match(/[?&]tab=(overview|series|compare|simulate|analyses|sources)/);
    if (tb) state.tab = tb[1];
    bind();
    render();
    if (/[?&]selftest=1/.test(location.search)) selftest();
    else if (/[?&]verify=1/.test(location.search)) verifyDump();
  } catch (err) {
    var pre = document.createElement("pre");
    pre.id = "boot-error";
    pre.textContent = "BOOT-ERROR " + err.message + "\n" + (err.stack || "");
    document.body.appendChild(pre);
    document.title = "BOOT-ERROR " + err.message;
  }
}
if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
else boot();

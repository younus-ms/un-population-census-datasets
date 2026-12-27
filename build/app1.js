/* ===== UN census datasets explorer — core ===== */
var D = JSON.parse(document.getElementById("app-data").textContent);
var SER = D.series, AGE = D.age, HH = D.hh || {}, ORIGIN = D.origin || {}, RELIGION = D.religion || {}, MARBASE = D.marbase || {}, CN = {}, CLIST = D.countries.slice();
CLIST.forEach(function (c) { CN[c.c] = c; });
var ANA = D.analyses.items, SECS = D.analyses.sections;

var LS = window.localStorage;
function lsGet(k, d) { try { var v = LS.getItem(k); return v === null ? d : v; } catch (e) { return d; } }
function lsSet(k, v) { try { LS.setItem(k, v); } catch (e) {} }
var DEFLANG = lsGet("unc.deflang", "ar") === "en" ? "en" : "ar";
var LANG = lsGet("unc.lang", DEFLANG) === "en" ? "en" : "ar";
function isAr() { return LANG === "ar"; }
function t(a, b) { return LANG === "ar" ? a : b; }
function el(id) { return document.getElementById(id); }
function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
function nd(s) { return '<bdi class="nd">' + s + "</bdi>"; }

function fmt(v, d) {
  if (v === null || v === undefined || !isFinite(v)) return "—";
  var s = Math.abs(v).toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d });
  return (v < 0 ? "−" : "") + s;
}
function f0(v) { return fmt(v, 0); }
function f1(v) { return fmt(v, 1); }
function f2(v) { return fmt(v, 2); }
function pct(v, d) { return v === null || v === undefined || !isFinite(v) ? "—" : fmt(v, d === undefined ? 1 : d) + "%"; }
function sgn(v, d) { if (v === null || v === undefined || !isFinite(v)) return "—"; return (v > 0 ? "+" : v < 0 ? "−" : "") + fmt(Math.abs(v), d === undefined ? 1 : d); }
function years(ind, c) { return Object.keys((SER[ind] || {})[c] || {}).map(Number).sort(function (a, b) { return a - b; }); }
function val(ind, c, y) { var o = (SER[ind] || {})[c]; return o ? o[String(y)] : null; }
function latest(ind, c) { var ys = years(ind, c); return ys.length ? { y: ys[ys.length - 1], v: val(ind, c, ys[ys.length - 1]) } : null; }
function first(ind, c) { var ys = years(ind, c); return ys.length ? { y: ys[0], v: val(ind, c, ys[0]) } : null; }
function cname(c) { return isAr() ? CN[c].ar : CN[c].en; }
function cagr(a, b, n) { if (!a || !b || n <= 0) return null; return (Math.pow(b / a, 1 / n) - 1) * 100; }

/* ---------- indicator catalogue ---------- */
var IND = {
  pop:       { ar: "عدد السكان", en: "Population", ua: "نسمة", ue: "people", dec: 0, tab: 1, big: 1 },
  urbanshare:{ ar: "نصيب سكان الحضر", en: "Urban share", ua: "%", ue: "%", dec: 1, tab: 1 },
  urbanpop:  { ar: "سكان الحضر", en: "Urban population", ua: "نسمة", ue: "people", dec: 0, tab: 1, big: 1 },
  sexratio:  { ar: "نسبة النوع", en: "Sex ratio", ua: "لكل ١٠٠ أنثى", ue: "per 100 females", dec: 1, tab: 1 },
  median_age:{ ar: "السن الوسيط", en: "Median age", ua: "سنة", ue: "years", dec: 1, tab: 22 },
  pct014:    { ar: "نصيب ٠–١٤ سنة", en: "Share aged 0-14", ua: "%", ue: "%", dec: 1, tab: 22 },
  pct1564:   { ar: "نصيب ١٥–٦٤ سنة", en: "Share aged 15-64", ua: "%", ue: "%", dec: 1, tab: 22 },
  pct65p:    { ar: "نصيب ٦٥+", en: "Share aged 65+", ua: "%", ue: "%", dec: 1, tab: 22 },
  depratio:  { ar: "نسبة الإعالة", en: "Dependency ratio", ua: "لكل ١٠٠", ue: "per 100", dec: 1, tab: 22 },
  aging:     { ar: "مؤشر الشيخوخة", en: "Ageing index", ua: "لكل ١٠٠ طفل", ue: "per 100 children", dec: 1, tab: 22 },
  sexratio2034:{ ar: "نسبة النوع ٢٠–٣٤", en: "Sex ratio 20-34", ua: "لكل ١٠٠ أنثى", ue: "per 100 females", dec: 1, tab: 22 },
  illit:     { ar: "الأمية بين ١٠+", en: "Illiteracy, 10+", ua: "%", ue: "%", dec: 1, tab: 31 },
  illit_f:   { ar: "أمية النساء ١٠+", en: "Female illiteracy, 10+", ua: "%", ue: "%", dec: 1, tab: 31 },
  illit_m:   { ar: "أمية الرجال ١٠+", en: "Male illiteracy, 10+", ua: "%", ue: "%", dec: 1, tab: 31 },
  illit_gap: { ar: "فارق الأمية بين الجنسين", en: "Illiteracy sex gap", ua: "نقطة", ue: "points", dec: 1, tab: 31 },
  illit1524: { ar: "أمية الشباب ١٥–٢٤", en: "Youth illiteracy 15-24", ua: "%", ue: "%", dec: 1, tab: 31 },
  tertiary:  { ar: "نصيب التعليم العالي (١٥+)", en: "Tertiary share, 15+", ua: "%", ue: "%", dec: 1, tab: 30 },
  noedu:     { ar: "بلا تعليم (١٥+)", en: "No education, 15+", ua: "%", ue: "%", dec: 1, tab: 30 },
  neverm_f3034:{ ar: "غير المتزوجات ٣٠–٣٤", en: "Never married women 30-34", ua: "%", ue: "%", dec: 1, tab: 23 },
  neverm_f:  { ar: "غير المتزوجات (سن الأساس)", en: "Never married women", ua: "%", ue: "%", dec: 1, tab: 23 },
  widowed_f: { ar: "ترمّل النساء", en: "Widowhood, women", ua: "%", ue: "%", dec: 1, tab: 23 },
  hhsize:    { ar: "متوسط حجم الأسرة", en: "Mean household size", ua: "فرد", ue: "people", dec: 2, tab: 50 },
  lfpr:      { ar: "المشاركة في قوة العمل", en: "Labour force participation", ua: "%", ue: "%", dec: 1, tab: 32 },
  lfpr_f:    { ar: "مشاركة النساء في قوة العمل", en: "Female labour force participation", ua: "%", ue: "%", dec: 1, tab: 32 },
  unemp:     { ar: "البطالة", en: "Unemployment", ua: "%", ue: "%", dec: 1, tab: 32 },
  ceb:       { ar: "أطفال لكل امرأة", en: "Children per woman", ua: "طفل", ue: "children", dec: 2, tab: 40 },
  attend614: { ar: "الالتحاق ٦–١٤", en: "Attendance 6-14", ua: "%", ue: "%", dec: 1, tab: 29 },
  foreigner: { ar: "غير المواطنين", en: "Non-citizens", ua: "%", ue: "%", dec: 1, tab: 126 },
  foreignborn:{ ar: "المولودون في الخارج", en: "Foreign-born", ua: "%", ue: "%", dec: 1, tab: 24 }
};
var IKEYS = Object.keys(IND);
function iname(k) { return isAr() ? IND[k].ar : IND[k].en; }
function iunit(k) { return isAr() ? IND[k].ua : IND[k].ue; }
function ival(k, v) { return IND[k].big ? f0(v) : fmt(v, IND[k].dec); }

/* ---------- fragments ---------- */
function figRow(items) {
  var h = '<div class="figs">';
  items.forEach(function (f) {
    h += '<div class="fig"><div class="fl">' + f[0] + '</div><div class="fv">' + f[1] +
      (f[2] ? '<span class="fu">' + f[2] + "</span>" : "") + "</div>" + (f[3] ? '<div class="fn">' + f[3] + "</div>" : "") + "</div>";
  });
  return h + "</div>";
}
function prov(ar, en) { return '<div class="prov">' + esc(isAr() ? ar : en) + "</div>"; }
function note(txt, cls) { return '<div class="note' + (cls ? " " + cls : "") + '">' + txt + "</div>"; }
function formula(txt) { return '<div class="formula">' + esc(txt) + "</div>"; }
function concl(txt) { return '<div class="concl"><span class="cl">' + t("الخلاصة", "Conclusion") + "</span>" + txt + "</div>"; }
function tbl(head, rows) {
  var h = '<div class="scroll"><table><thead><tr>';
  head.forEach(function (x) { h += "<th>" + x + "</th>"; });
  h += "</tr></thead><tbody>";
  rows.forEach(function (r) {
    h += "<tr>";
    r.forEach(function (cell, i) { h += "<td" + (i ? ' class="num"' : "") + ">" + cell + "</td>"; });
    h += "</tr>";
  });
  return h + "</tbody></table></div>";
}
function ex(key) {
  var e = EX[key];
  if (!e) return "";
  return '<details class="explain"><summary>' + t("شرح مبسط", "Plain explanation") + '</summary><div class="ex-body">' +
    '<p><span class="ex-l">' + t("ما الذي يقيسه", "What it measures") + "</span>" + t(e.what[0], e.what[1]) + "</p>" +
    '<p><span class="ex-l">' + t("مثال من الحياة", "An everyday analogy") + "</span>" + t(e.ana[0], e.ana[1]) + "</p>" +
    '<p><span class="ex-l">' + t("من أين تأتي الأرقام", "Where the numbers come from") + "</span>" + t(e.where[0], e.where[1]) + "</p>" +
    '<p><span class="ex-l">' + t("لماذا يهم", "Why it matters") + "</span>" + t(e.why[0], e.why[1]) + "</p>" +
    "</div></details>";
}

/* ---------- charts (hand-written SVG, no libraries) ---------- */
function niceTicks(lo, hi, n) {
  var span = hi - lo || 1, step = Math.pow(10, Math.floor(Math.log(span / n) / Math.LN10));
  var err = span / n / step;
  if (err >= 7.5) step *= 10; else if (err >= 3.5) step *= 5; else if (err >= 1.5) step *= 2;
  var out = [], v = Math.ceil(lo / step) * step;
  for (; v <= hi + step * 0.001; v += step) out.push(Math.round(v * 1e6) / 1e6);
  return out;
}
function abbr(v) {
  var a = Math.abs(v);
  if (a >= 1e9) return f1(v / 1e9) + "bn";
  if (a >= 1e6) return fmt(v / 1e6, a >= 1e7 ? 0 : 1) + "m";
  if (a >= 1e3) return fmt(v / 1e3, 0) + "k";
  return fmt(v, a < 10 ? 1 : 0);
}
function svgLine(lines, o) {
  o = o || {};
  var W = 940, H = o.height || 330, ml = 62, mr = 18, mt = 14, mb = 38;
  var all = [];
  lines.forEach(function (L) { L.pts.forEach(function (p) { if (p[1] !== null && p[1] !== undefined) all.push(p[1]); }); });
  if (!all.length) return note(t("لا توجد بيانات للرسم.", "No data to plot."));
  var y0 = o.y0, y1 = o.y1;
  if (!y0 || !y1) {
    lines.forEach(function (L) { L.pts.forEach(function (p) { if (p[1] != null) { if (y0 === undefined || p[0] < y0) y0 = p[0]; if (y1 === undefined || p[0] > y1) y1 = p[0]; } }); });
  }
  var lo = Math.min.apply(null, all), hi = Math.max.apply(null, all);
  var pad = (hi - lo) * 0.1 || Math.abs(hi) * 0.1 || 1;
  lo = o.zero ? Math.min(0, lo) : Math.max(0, lo - pad); hi = hi + pad;
  var ticks = niceTicks(lo, hi, 5);
  lo = Math.min(lo, ticks[0]); hi = Math.max(hi, ticks[ticks.length - 1]);
  function X(y) { return ml + ((y - y0) / Math.max(1, y1 - y0)) * (W - ml - mr); }
  function Y(v) { return mt + (1 - (v - lo) / (hi - lo)) * (H - mt - mb); }
  var s = '<svg class="chart" viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + esc(o.aria || "") + '">';
  ticks.forEach(function (v) {
    s += '<line x1="' + ml + '" x2="' + (W - mr) + '" y1="' + Y(v).toFixed(1) + '" y2="' + Y(v).toFixed(1) + '" stroke="#e4e9ec"/>';
    s += '<text x="' + (ml - 8) + '" y="' + (Y(v) + 4).toFixed(1) + '" text-anchor="end" font-size="11" fill="#5a6a76">' + esc(o.abbr ? abbr(v) : fmt(v, Math.abs(v) < 10 ? 1 : 0)) + "</text>";
  });
  var step = 5;
  if (y1 - y0 > 40) step = 10; if (y1 - y0 > 80) step = 20;
  for (var yy = y0; yy <= y1; yy += step) {
    s += '<text x="' + X(yy).toFixed(1) + '" y="' + (H - mb + 18) + '" text-anchor="middle" font-size="11" fill="#5a6a76">' + yy + "</text>";
  }
  lines.forEach(function (L) {
    var d = "", open = false;
    L.pts.forEach(function (p) {
      if (p[1] === null || p[1] === undefined) { open = false; return; }
      d += (open ? "L" : "M") + X(p[0]).toFixed(1) + " " + Y(p[1]).toFixed(1) + " "; open = true;
    });
    s += '<path d="' + d + '" fill="none" stroke="' + L.color + '" stroke-width="' + (L.width || 2.3) + '"' +
      (L.dash ? ' stroke-dasharray="6 5"' : "") + ' stroke-linejoin="round"/>';
    L.pts.forEach(function (p) {
      if (p[1] === null || p[1] === undefined) return;
      s += '<circle cx="' + X(p[0]).toFixed(1) + '" cy="' + Y(p[1]).toFixed(1) + '" r="2.7" fill="' + L.color + '"><title>' +
        esc(L.label + " · " + p[0] + ": " + fmt(p[1], (o.dec === undefined ? 1 : o.dec))) + "</title></circle>";
    });
  });
  s += '<line x1="' + ml + '" x2="' + (W - mr) + '" y1="' + (H - mb) + '" y2="' + (H - mb) + '" stroke="#d5dde2"/>';
  return s + "</svg>";
}
function legend(lines) {
  var h = '<div class="legend">';
  lines.forEach(function (L) {
    h += '<span><i style="background:' + L.color + (L.dash ? ";background:repeating-linear-gradient(90deg," + L.color + " 0 5px,transparent 5px 9px)" : "") + '"></i>' + esc(L.label) + "</span>";
  });
  return h + "</div>";
}
var COLORS = ["#0d6b62", "#1f4e79", "#a9551a", "#6b4c9a", "#2b7a3d", "#8c2f39", "#0f6f8f", "#7a5c1e"];
function svgBars(items, o) {
  o = o || {};
  var dec = o.dec === undefined ? 1 : o.dec;
  var W = 940, rowH = o.rowH || 28, ml = 176, mr = 96, mt = 8, mb = 24;
  var H = mt + items.length * rowH + mb;
  var hi = Math.max.apply(null, items.map(function (x) { return x.v; })) || 1;
  var s = '<svg class="chart" viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + esc(o.aria || "") + '">';
  items.forEach(function (it, i) {
    var y = mt + i * rowH + 5, w = Math.max(1, (it.v / hi) * (W - ml - mr));
    s += '<text x="' + (ml - 10) + '" y="' + (y + 14) + '" text-anchor="end" font-size="12" fill="#2f404b">' + esc(it.label) + "</text>";
    s += '<rect x="' + ml + '" y="' + y + '" width="' + w.toFixed(1) + '" height="18" rx="3" fill="' + it.color + '"><title>' + esc(it.label + " · " + fmt(it.v, dec)) + "</title></rect>";
    s += '<text x="' + (ml + w + 8).toFixed(1) + '" y="' + (y + 13) + '" font-size="11.5" fill="#2f404b">' + fmt(it.v, dec) + "</text>";
  });
  s += '<line x1="' + ml + '" x2="' + ml + '" y1="' + mt + '" y2="' + (H - mb) + '" stroke="#d5dde2"/>';
  return s + "</svg>";
}
function svgPyramid(bins, o) {
  /* bins: [[label, both, male, female], ...] drawn as horizontal back-to-back bars */
  o = o || {};
  var rows = bins.filter(function (b) { return b[2] != null && b[3] != null; });
  if (!rows.length) return note(t("لا يوجد تفصيل بالجنس لهذا التعداد.", "No sex breakdown for this census."));
  var W = 940, rowH = 22, ml = 470, mt = 10, mb = 26, maxv = 0;
  rows.forEach(function (b) { maxv = Math.max(maxv, b[2], b[3]); });
  var H = mt + rows.length * rowH + mb, half = 420;
  var s = '<svg class="chart" viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + esc(o.aria || "") + '">';
  rows.forEach(function (b, i) {
    var y = mt + i * rowH;
    var wm = (b[2] / maxv) * half, wf = (b[3] / maxv) * half;
    s += '<rect x="' + (ml - wm).toFixed(1) + '" y="' + (y + 2) + '" width="' + wm.toFixed(1) + '" height="16" fill="#1f4e79" rx="2"><title>' + esc(b[0] + " ♂ " + f0(b[2])) + "</title></rect>";
    s += '<rect x="' + ml + '" y="' + (y + 2) + '" width="' + wf.toFixed(1) + '" height="16" fill="#a9551a" rx="2"><title>' + esc(b[0] + " ♀ " + f0(b[3])) + "</title></rect>";
    s += '<text x="' + ml + '" y="' + (y + 14) + '" text-anchor="middle" font-size="10" fill="#5a6a76">' + esc(b[0]) + "</text>";
  });
  s += '<line x1="' + ml + '" x2="' + ml + '" y1="' + mt + '" y2="' + (H - mb) + '" stroke="#d5dde2"/>';
  return s + "</svg>";
}

# -*- coding: utf-8 -*-
"""Assemble the single-file app."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
style = open(os.path.join(HERE, "style.html"), encoding="utf-8").read()
js = "\n".join(open(os.path.join(HERE, f"app{i}.js"), encoding="utf-8").read() for i in (1, 2, 3, 4))
data = json.load(open(os.path.join(ROOT, "out", "data.json"), encoding="utf-8"))
ana = json.load(open(os.path.join(ROOT, "out", "analyses.json"), encoding="utf-8"))
data["analyses"] = ana
data["meta"] = {
    "source": "United Nations Statistics Division — Demographic Statistics Database (POP)",
    "page": "https://unstats.un.org/unsd/demographic-social/products/dyb/dybcensusdata/",
    "download": "https://data.un.org/legacy/Handlers/DownloadHandler.ashx?DataFilter=tableCode:N;countryCode:...&DataMartId=POP&Format=csv",
    "retrieved": "2026-12-26",
    "tables": [1, 22, 23, 24, 28, 29, 30, 31, 32, 40, 44, 50, 126],
}
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
html = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; font-src data:; connect-src 'none'; form-action 'none'; base-uri 'none'">
<title>تعدادات الأمم المتحدة — UN population census datasets</title>
""" + style + """
</head>
<body>
<a class="skip" href="#main">تخطَّ إلى المحتوى · Skip to content</a>
<div class="topstack" id="topstack">
  <header class="top">
    <div class="top-in">
      <div class="brand">
        <h1 id="appTitle">تعدادات الأمم المتحدة</h1>
        <span class="sub" id="appSub"></span>
      </div>
      <div class="tools">
        <div class="seg" role="group" aria-label="اللغة / Language">
          <button type="button" data-lang="ar" lang="ar">العربية</button>
          <button type="button" data-lang="en" lang="en">English</button>
        </div>
        <label class="deflang"><span id="lblDefault">اللغة الافتراضية</span>
          <select data-deflang aria-labelledby="lblDefault">
            <option value="ar">العربية</option>
            <option value="en">English</option>
          </select>
        </label>
      </div>
    </div>
  </header>
  <nav class="tabs" aria-label="أقسام التطبيق / Sections"><div class="tabs-in" id="tabs" role="tablist"></div></nav>
</div>
<main id="main" tabindex="-1"><div class="wrap" id="view"></div></main>
<footer class="wrap foot" id="foot"><p>المصدر: شعبة الإحصاء بالأمم المتحدة — قاعدة البيانات الديموغرافية (POP) · Source: United Nations Statistics Division, Demographic Statistics Database (POP) · data.un.org</p></footer>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script id="app-data" type="application/json">""" + blob + """</script>
<script>
(function(){
""" + js + """
})();
</script>
</body>
</html>
"""
out = os.path.join(ROOT, "dist", "UN-Census.html")
open(out, "w", encoding="utf-8").write(html)
print("wrote", out, len(html), "bytes")

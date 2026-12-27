import subprocess, os
views = [("overview", "ar"), ("series", "ar"), ("compare", "ar"), ("simulate", "ar"),
         ("analyses", "ar"), ("sources", "ar"), ("overview", "en"), ("simulate", "en")]
out = "."
os.makedirs(out, exist_ok=True)
for tab, lang in views:
    path = f"{out}/{tab}-{lang}.png"
    url = f"file://.?tab={tab}&lang={lang}"
    r = subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox",
                        "--hide-scrollbars", "--window-size=1400,2200", "--virtual-time-budget=8000",
                        f"--screenshot={path}", url], capture_output=True, text=True, timeout=90)
    print(tab, lang, os.path.getsize(path) if os.path.exists(path) else "MISSING")

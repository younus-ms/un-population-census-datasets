import re, subprocess, sys
subprocess.run([sys.executable, '.'], check=True)
url = "file://.?selftest=1"
out = subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox",
                      "--virtual-time-budget=20000", "--dump-dom", url],
                     capture_output=True, text=True, timeout=110).stdout
open('/tmp/st.html', 'w', encoding='utf-8').write(out)
m = re.search(r'<pre id="selftest-out">(.*?)</pre>', out, re.S)
print(m.group(1)[:1500] if m else 'NO SELFTEST OUT')
m2 = re.search(r'<pre id="boot-error">(.*?)</pre>', out, re.S)
print('BOOT:', m2.group(1)[:400] if m2 else 'none')

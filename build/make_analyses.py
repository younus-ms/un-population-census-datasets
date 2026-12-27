# -*- coding: utf-8 -*-
"""Build analyses.json: run every generator, trim each section to a target count."""
import json, os
import an_lib
from an_lib import ANA, SECS
import an_a, an_b, an_c, an_d

PRIORITY = ["EG", "SA", "MA", "JO", "TR", "ZA", "DZ", "TN", "KW", "QA", "AE", "OM", "BH",
            "IQ", "LY", "SD", "YE", "PS", "SY", "LB"]
TARGET = [18, 18, 14, 10, 12, 10, 10, 10, 11, 10]

def run():
    an_a.sec1(); an_a.sec2(); an_a.sec3()
    an_b.sec4(); an_b.sec5(); an_b.sec6(); an_b.sec7()
    an_c.sec8(); an_c.sec9(); an_c.sec10(); an_d.sec_extra()
    out = []
    for si in range(len(SECS)):
        items = [a for a in ANA if a["sec"] == si]
        def key(a):
            c = a.get("c")
            return PRIORITY.index(c) if c in PRIORITY else 99
        items.sort(key=key)
        out.extend(items[:TARGET[si]])
    # renumber sections and keep a stable order
    for i, a in enumerate(out, 1):
        a["n"] = i
    return out

if __name__ == "__main__":
    out = run()
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "analyses.json")
    json.dump({"sections": [{"ar": s[0], "en": s[1]} for s in SECS], "items": out},
              open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    from collections import Counter
    print("total analyses:", len(out))
    print(Counter(a["sec"] for a in out))
    print("size:", os.path.getsize(path))
    for a in out[:3]:
        print(a["n"], a["t_en"], "|", a["s_en"][:100])

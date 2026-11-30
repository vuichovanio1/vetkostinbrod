import glob
import json
import os
import re

os.chdir(os.path.join(os.path.dirname(__file__), ".."))
for f in sorted(glob.glob("*.html")):
    h = open(f, encoding="utf-8").read()
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        d = json.loads(b)
        print(f, "JSON-LD OK", [x["@type"] for x in d.get("@graph", [d])])
    print(f, "h1:", len(re.findall("<h1", h)), "title:", re.search("<title>(.*?)</title>", h).group(1))
    for src in set(re.findall(r'(?:src|srcset|href)="(/[^"#?]+)', h)):
        for part in src.split(", "):
            p = part.split(" ")[0].lstrip("/") or "index.html"
            if not os.path.exists(p) and not p.endswith(".html") or (p.endswith(".html") and not os.path.exists(p)):
                print("  MISSING", p)

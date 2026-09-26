# -*- coding: utf-8 -*-
"""Validate JSON-LD blocks on all pages and count icons."""
import io, json, os, re, sys

ROOT = r"C:\Users\sunke\Desktop\cheapec2.com"
fails = 0
pages = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in ("_build", "_shots", ".sessions")]
    for fn in filenames:
        if fn.endswith(".html"):
            pages.append(os.path.join(dirpath, fn))

icon_dir = os.path.join(ROOT, "assets", "icons")
icons = set(os.listdir(icon_dir))
print("icons present:", len(icons))

for p in sorted(pages):
    rel = os.path.relpath(p, ROOT)
    with io.open(p, encoding="utf-8") as fh:
        html = fh.read()
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    for b in blocks:
        try:
            json.loads(b)
        except Exception as e:
            fails += 1
            print("JSON-LD FAIL:", rel, e)
    # icons referenced
    used = set(re.findall(r'\.\./assets/icons/(\w+)\.png', html))
    used |= set(re.findall(r'assets/icons/(\w+)\.png', html))
    missing = [u for u in used if u + ".png" not in icons]
    if missing:
        fails += 1
        print("MISSING ICON:", rel, missing)
    print(f"{rel}: ld+json={len(blocks)} icons_used={len(used)}")

print("FAILURES:", fails)
sys.exit(1 if fails else 0)

# -*- coding: utf-8 -*-
"""Final combined checks on flat site."""
import io, json, os, re, sys

ROOT = r"C:\Users\sunke\Desktop\cheapec2.com"
fails = 0

pages = [f for f in os.listdir(ROOT) if f.endswith(".html")]
print("flat html pages:", len(pages), sorted(pages))

for fn in sorted(pages):
    p = os.path.join(ROOT, fn)
    with io.open(p, encoding="utf-8") as fh:
        html = fh.read()
    issues = []
    # GA
    if "G-Q4DPSL72TH" not in html:
        issues.append("missing GA")
    if "googletagmanager.com/gtag/js" not in html:
        issues.append("missing gtag script")
    # email
    if "hello@cheapec2.com" in html:
        issues.append("leftover hello@")
    if "info@cheapec2.com" not in html and "mailto:" in html:
        issues.append("no info@ contact")
    # canonical
    m = re.search(r'<link rel="canonical" href="([^"]+)"', html)
    if m:
        if m.group(1).endswith("/"):
            issues.append("canonical trailing slash: " + m.group(1))
    # relative paths
    if "../" in html:
        issues.append("leftover ../")
    # JSON-LD
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            json.loads(b)
        except Exception as e:
            issues.append("bad JSON-LD: " + str(e))
    # slug-dir links
    for mm in re.finditer(r'(href|src)="([a-z0-9-]+)/"', html):
        issues.append("dir-style link: " + mm.group(2))
    if issues:
        fails += 1
        print(fn, "->", "; ".join(issues))
    else:
        print(fn, "OK")

print("FAILURES:", fails)
sys.exit(1 if fails else 0)

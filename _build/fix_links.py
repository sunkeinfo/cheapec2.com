# -*- coding: utf-8 -*-
"""Fix bare relative links on legacy pages (T3, solutions, faq)."""
import io, os, re

ROOT = r"C:\Users\sunke\Desktop\cheapec2.com"

# (file, [(bare prefix -> fixed prefix)])
FIXES = [
    ("cheap-t3-instance-aws-ec2/index.html", [('href="cheap-', 'href="../cheap-')]),
    ("aws-high-quota-ec2-sub-account/index.html", [('href="aws-', 'href="../aws-')]),
    ("prepaid-aws-account-no-credit-card/index.html", [('href="prepaid-', 'href="../prepaid-'), ('href="aws-', 'href="../aws-')]),
    ("aws-savings-plan-alternative/index.html", [('href="aws-', 'href="../aws-')]),
    ("faq/index.html", [('href="faq/"', 'href="../faq/"')]),
]

# add T3 footer series links (same pattern as dropdown) - covered by href="cheap-
# but T3 also has bare solution links? T3 template used ../aws-* (correct) - verify below.

for rel, subs in FIXES:
    path = os.path.join(ROOT, rel)
    with io.open(path, encoding="utf-8") as fh:
        html = fh.read()
    for old, new in subs:
        html = html.replace(old, new)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html)
    print("fixed", rel)

# sanity: no bare series/solution/faq hrefs remain anywhere except root index.html
bad = re.compile(r'href="(?!\.\./|\./|#|http|mailto|tel|javascript|data:)')
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in ("_build", "_shots", ".sessions")]
    for fn in filenames:
        if not fn.endswith(".html"):
            continue
        p = os.path.join(dirpath, fn)
        rel = os.path.relpath(p, ROOT)
        with io.open(p, encoding="utf-8") as fh:
            html = fh.read()
        for m in re.finditer(r'href="([^"]+)"', html):
            v = m.group(1)
            if v.startswith(("../", "./", "#", "http", "mailto", "tel", "javascript", "data:", "?sub")) :
                continue
            print("  CHECK:", rel, "->", v)
print("done")

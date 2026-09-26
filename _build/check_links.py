# -*- coding: utf-8 -*-
"""Static link/resource checker for the cheapec2.com site."""
import os, re, sys, io

ROOT = r"C:\Users\sunke\Desktop\cheapec2.com"
SKIP_PREFIX = ("http://", "https://", "mailto:", "data:", "#", "javascript:", "tel:")
SKIP_FILES = {"sample.html"}  # user's reference file, not part of the site

def check():
    problems = []
    pages = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in ("_build", "_shots", ".sessions")]
        for fn in filenames:
            if fn.endswith(".html") and fn not in SKIP_FILES:
                pages.append(os.path.join(dirpath, fn))
    print("HTML pages found:", len(pages))
    for p in sorted(pages):
        base = os.path.dirname(p)
        rel = os.path.relpath(p, ROOT)
        with io.open(p, encoding="utf-8") as fh:
            html = fh.read()
        refs = re.findall(r'(?:href|src)="([^"]+)"', html)
        for r in refs:
            if r.startswith(SKIP_PREFIX):
                continue
            # strip query/hash
            target = r.split("#")[0].split("?")[0]
            if not target:
                continue
            ap = os.path.normpath(os.path.join(base, target))
            if not os.path.exists(ap):
                problems.append(f"{rel}: missing -> {r} (resolved {ap})")
            else:
                # also catch dir links without index.html
                if os.path.isdir(ap):
                    if not os.path.exists(os.path.join(ap, "index.html")):
                        problems.append(f"{rel}: dir link without index -> {r}")
    # icon references inside css
    cssp = os.path.join(ROOT, "assets", "css", "style.css")
    if os.path.exists(cssp):
        with io.open(cssp, encoding="utf-8") as fh:
            css = fh.read()
        for m in re.findall(r'url\(([^)]+)\)', css):
            t = m.strip("'\"")
            if t.startswith(("http", "data:")):
                continue
            ap = os.path.normpath(os.path.join(ROOT, "assets", "css", t))
            if not os.path.exists(ap):
                problems.append(f"style.css: missing -> {t}")
    if problems:
        print("PROBLEMS (%d):" % len(problems))
        for pr in problems:
            print(" -", pr)
        return 1
    print("OK: all internal links and resources resolve.")
    return 0

sys.exit(check())

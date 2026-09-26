# -*- coding: utf-8 -*-
"""Replace the hamburger glyph with an inline SVG across all pages."""
import io, os, re

ROOT = r"C:\Users\sunke\Desktop\cheapec2.com"
SVG = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>'

count = 0
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in ("_build", "_shots", ".sessions")]
    for fn in filenames:
        if not fn.endswith(".html"):
            continue
        p = os.path.join(dirpath, fn)
        with io.open(p, encoding="utf-8") as fh:
            html = fh.read()
        new = html.replace('<span aria-hidden="true">&#9776;</span>', SVG)
        if new != html:
            with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(new)
            count += 1
            print("updated", os.path.relpath(p, ROOT))
print("files updated:", count)

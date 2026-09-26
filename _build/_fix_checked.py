# -*- coding: utf-8 -*-
import io

P = r"C:\Users\sunke\Desktop\cheapec2.com\register.html"
with io.open(P, encoding="utf-8") as fh:
    html = fh.read()
old = '<input type="checkbox" id="reg-agree" required>'
new = '<input type="checkbox" id="reg-agree" required checked>'
assert old in html, "anchor not found"
html = html.replace(old, new, 1)
with io.open(P, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(html)
print("ok")

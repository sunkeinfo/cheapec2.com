# -*- coding: utf-8 -*-
import io

p = r"C:\Users\sunke\Desktop\cheapec2.com\index.html"
with io.open(p, encoding="utf-8") as fh:
    html = fh.read()
old = '<a class="btn btn-ghost btn-lg" href="aws-high-quota-ec2-sub-account.html">Get a High-Quota Account</a>'
new = '<a class="btn btn-ghost btn-lg" href="register.html">Get a High-Quota Account</a>'
assert old in html, "anchor not found"
html = html.replace(old, new, 1)
with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(html)
print("ok")

# -*- coding: utf-8 -*-
import io

p = r"C:\Users\sunke\Desktop\cheapec2.com\sitemap.xml"
with io.open(p, encoding="utf-8") as fh:
    s = fh.read()
if "register.html" in s:
    print("already present")
else:
    entry = """  <url>
    <loc>https://cheapec2.com/register.html</loc>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
  </url>
"""
    s = s.replace("</urlset>", entry + "</urlset>", 1)
    with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(s)
    print("added")

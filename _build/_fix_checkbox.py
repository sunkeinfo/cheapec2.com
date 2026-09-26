# -*- coding: utf-8 -*-
"""Enlarge checkbox hit target (44px transparent input + styled box)."""
import io, sys

CSS_P = r"C:\Users\sunke\Desktop\cheapec2.com\assets\css\style.css"
HTML_P = r"C:\Users\sunke\Desktop\cheapec2.com\register.html"

with io.open(CSS_P, encoding="utf-8") as fh:
    css = fh.read()

old_css = ".agree{display:flex;align-items:flex-start;gap:10px;font-size:14px;color:var(--text-2)}\n.agree input{margin-top:3px;width:17px;height:17px;flex:0 0 auto;accent-color:var(--accent)}"
new_css = ".agree{display:flex;align-items:flex-start;gap:10px;font-size:14px;color:var(--text-2);cursor:pointer;position:relative}\n.agree input{position:absolute;left:0;top:0;width:44px;height:44px;opacity:0;margin:0;cursor:pointer}\n.agree .box{flex:0 0 auto;width:22px;height:22px;border:2px solid var(--line-2);border-radius:6px;background:#fff;position:relative;margin-top:1px;transition:background .15s,border-color .15s}\n.agree input:checked + .box{background:var(--accent);border-color:var(--accent)}\n.agree input:checked + .box::after{content:\"\";position:absolute;left:6px;top:2px;width:6px;height:11px;border:solid var(--accent-ink);border-width:0 2px 2px 0;transform:rotate(45deg)}\n.agree input:focus-visible + .box{outline:2px solid var(--accent);outline-offset:2px}"

assert old_css in css, "css anchor missing"
css = css.replace(old_css, new_css, 1)
with io.open(CSS_P, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(css)

with io.open(HTML_P, encoding="utf-8") as fh:
    html = fh.read()
old_html = '<label class="agree">\n            <input type="checkbox" id="reg-agree" required>\n            <span>I agree to the <a href="terms-of-service.html">Terms of Service</a> and <a href="privacy-policy.html">Privacy Policy</a>.</span>\n          </label>'
new_html = '<label class="agree">\n            <input type="checkbox" id="reg-agree" required>\n            <span class="box"></span>\n            <span>I agree to the <a href="terms-of-service.html">Terms of Service</a> and <a href="privacy-policy.html">Privacy Policy</a>.</span>\n          </label>'
assert old_html in html, "html anchor missing"
html = html.replace(old_html, new_html, 1)
with io.open(HTML_P, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(html)

print("ok")

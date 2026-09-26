# -*- coding: utf-8 -*-
import io

P = r"C:\Users\sunke\Desktop\cheapec2.com\register.html"
with io.open(P, encoding="utf-8") as fh:
    html = fh.read()

old = """            <option value="USDT">USDT (TRC20 / ERC20)</option>
            <option value="Other crypto">Other crypto</option>"""
new = """            <option value="USDT">USDT (TRC20 / ERC20)</option>
            <option value="Binance">Binance</option>
            <option value="Other crypto">Other crypto</option>"""

assert old in html, "funding select anchor not found"
html = html.replace(old, new, 1)
with io.open(P, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(html)
print("ok")

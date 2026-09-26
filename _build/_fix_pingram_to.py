# -*- coding: utf-8 -*-
import io

P = r"C:\Users\sunke\Desktop\cheapec2.com\register.html"
with io.open(P, encoding="utf-8") as fh:
    html = fh.read()

# Only the Pingram channel's recipient (WordPress channel has no inline recipient)
old = """        to: { email: 'info@cheapec2.com' },
        email: {
          subject: 'New CheapEC2 Registration - ' + snap.name,"""
new = """        to: { email: 'snaagk@gmail.com' },
        email: {
          subject: 'New CheapEC2 Registration - ' + snap.name,"""

assert old in html, "Pingram recipient anchor not found"
html = html.replace(old, new, 1)
with io.open(P, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(html)
print("ok")

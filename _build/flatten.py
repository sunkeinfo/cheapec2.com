# -*- coding: utf-8 -*-
"""Flatten site: folder/index.html -> root/slug.html; fix emails; insert GA."""
import io, os, re, sys

ROOT = r"C:\Users\sunke\Desktop\cheapec2.com"

GA = """<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-Q4DPSL72TH"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());

  gtag('config', 'G-Q4DPSL72TH');
</script>"""

# (source rel path, target file name at root)
PAGES = [
    ("index.html", "index.html"),
    ("cheap-t3-instance-aws-ec2/index.html", "cheap-t3-instance-aws-ec2.html"),
    ("cheap-t4g-instance-aws-ec2/index.html", "cheap-t4g-instance-aws-ec2.html"),
    ("cheap-m5-instance-aws-ec2/index.html", "cheap-m5-instance-aws-ec2.html"),
    ("cheap-c7g-instance-aws-ec2/index.html", "cheap-c7g-instance-aws-ec2.html"),
    ("cheap-c6in-instance-aws-ec2/index.html", "cheap-c6in-instance-aws-ec2.html"),
    ("cheap-r5-instance-aws-ec2/index.html", "cheap-r5-instance-aws-ec2.html"),
    ("aws-high-quota-ec2-sub-account/index.html", "aws-high-quota-ec2-sub-account.html"),
    ("prepaid-aws-account-no-credit-card/index.html", "prepaid-aws-account-no-credit-card.html"),
    ("aws-savings-plan-alternative/index.html", "aws-savings-plan-alternative.html"),
    ("faq/index.html", "faq.html"),
]

def transform(html):
    # 1) ../ -> flat root
    html = html.replace('href="../', 'href="').replace('src="../', 'src="')
    # 2) slug/ -> slug.html in href/src
    html = re.sub(r'(href|src)="([a-z0-9-]+)/"', r'\1="\2.html"', html)
    # 3) canonical / JSON-LD absolute urls: /slug/ -> /slug.html (home / stays)
    html = re.sub(r'https://cheapec2\.com/([a-z0-9-]+)/', r'https://cheapec2.com/\1.html', html)
    # 4) email
    html = html.replace('hello@cheapec2.com', 'info@cheapec2.com')
    # 5) GA after <head>
    if 'googletagmanager.com/gtag/js?id=G-Q4DPSL72TH' not in html:
        html = html.replace('<head>', '<head>\n' + GA, 1)
    return html

for src, dst in PAGES:
    with io.open(os.path.join(ROOT, src), encoding="utf-8") as fh:
        html = fh.read()
    out = transform(html)
    with io.open(os.path.join(ROOT, dst), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(out)
    print("wrote", dst, len(out))

# sanity checks
for src, dst in PAGES:
    with io.open(os.path.join(ROOT, dst), encoding="utf-8") as fh:
        t = fh.read()
    if 'href="../' in t or 'src="../' in t:
        print("  LEFTOVER ../ in", dst)
    if 'hello@cheapec2.com' in t:
        print("  LEFTOVER hello@ in", dst)
    if 'G-Q4DPSL72TH' not in t:
        print("  MISSING GA in", dst)
    if re.search(r'(href|src)="[a-z0-9-]+/"', t):
        print("  LEFTOVER slug/ in", dst)
print("done")

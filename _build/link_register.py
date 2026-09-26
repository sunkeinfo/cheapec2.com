# -*- coding: utf-8 -*-
"""Point all 'Get an Account' / account CTA buttons to register.html."""
import io, os, re, sys

ROOT = r"C:\Users\sunke\Desktop\cheapec2.com"
pages = [f for f in os.listdir(ROOT) if f.endswith(".html")]

count = 0
for fn in sorted(pages):
    p = os.path.join(ROOT, fn)
    with io.open(p, encoding="utf-8") as fh:
        html = fh.read()
    orig = html
    # 1) nav CTA (all pages except register.html which already points there)
    html = html.replace(
        'href="aws-high-quota-ec2-sub-account.html">Get an Account</a>',
        'href="register.html">Get an Account</a>')
    # 2) account-opening CTAs in hero / cta band (Get a High-Quota Account / Get High-Quota ... Now)
    html = re.sub(
        r'href="aws-high-quota-ec2-sub-account\.html">Get (?:a )?High-Quota [^<]*Account Now</a>',
        lambda m: m.group(0).replace('href="aws-high-quota-ec2-sub-account.html"', 'href="register.html"'),
        html)
    if html != orig:
        with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(html)
        count += 1
        print("updated", fn)

print("updated pages:", count)

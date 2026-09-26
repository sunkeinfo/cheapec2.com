# -*- coding: utf-8 -*-
"""Add Contact nav link + LEGAL footer column to the 11 existing pages (regex)."""
import io, os, re, sys

ROOT = r"C:\Users\sunke\Desktop\cheapec2.com"

EXISTING = ["index.html",
            "cheap-t3-instance-aws-ec2.html", "cheap-t4g-instance-aws-ec2.html",
            "cheap-m5-instance-aws-ec2.html", "cheap-c7g-instance-aws-ec2.html",
            "cheap-c6in-instance-aws-ec2.html", "cheap-r5-instance-aws-ec2.html",
            "aws-high-quota-ec2-sub-account.html", "prepaid-aws-account-no-credit-card.html",
            "aws-savings-plan-alternative.html", "faq.html"]

# nav: FAQ -> FAQ + Contact
NAV_RE = re.compile(r'(<a class="nav-link" href="faq\.html">FAQ</a>)')
NAV_ADD = '\n      <a class="nav-link" href="contact.html">Contact</a>'

# footer CONTACT div -> LEGAL div + CONTACT div (handles 'Back to home' and 'Back to top')
FOOT_RE = re.compile(
    r'(<div>\s*<h4>CONTACT</h4>.*?</div>)', re.S)
FOOT_NEW = """      <div>
        <h4>LEGAL</h4>
        <a href="privacy-policy.html">Privacy Policy</a>
        <a href="refund-policy.html">Refund Policy</a>
        <a href="terms-of-service.html">Terms of Service</a>
      </div>
      <div>
        <h4>CONTACT</h4>
        <a href="contact.html">Contact Us</a>
        <a href="mailto:info@cheapec2.com">info@cheapec2.com</a>
        <a href="faq.html">Help Center</a>
        <a href="index.html">Back to home</a>
      </div>"""

changed = 0
for fn in EXISTING:
    p = os.path.join(ROOT, fn)
    with io.open(p, encoding="utf-8") as fh:
        html = fh.read()
    orig = html
    if 'href="contact.html"' not in html:
        html, n1 = NAV_RE.subn(NAV_ADD, html, count=1)
        if n1 == 0:
            print("  NAV anchor missing in", fn); sys.exit(1)
    if '<h4>LEGAL</h4>' not in html:
        html, n2 = FOOT_RE.subn(FOOT_NEW, html, count=1)
        if n2 == 0:
            print("  FOOTER anchor missing in", fn); sys.exit(1)
    if html != orig:
        with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(html)
        changed += 1
        print("updated", fn)
    else:
        print("no-change", fn)

print("changed:", changed)
sys.exit(0 if changed == len(EXISTING) else 1)

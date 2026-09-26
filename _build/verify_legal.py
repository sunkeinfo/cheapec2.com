# -*- coding: utf-8 -*-
import io, os, sys
root = r"C:\Users\sunke\Desktop\cheapec2.com"
pages = sorted(f for f in os.listdir(root) if f.endswith(".html"))
targets = ["contact.html", "privacy-policy.html", "refund-policy.html", "terms-of-service.html"]
issues = []
for fn in pages:
    t = io.open(os.path.join(root, fn), encoding="utf-8").read()
    for tg in targets:
        if 'href="%s"' % tg not in t:
            issues.append("%s missing link to %s" % (fn, tg))
    if "G-Q4DPSL72TH" not in t:
        issues.append("%s missing GA" % fn)
    if "chatwootSDK.run" not in t:
        issues.append("%s missing Chatwoot" % fn)
print("pages:", len(pages))
print("issues:", issues if issues else "none")
sys.exit(1 if issues else 0)

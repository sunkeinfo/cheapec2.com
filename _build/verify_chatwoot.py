# -*- coding: utf-8 -*-
import io, os, sys
root = r"C:\Users\sunke\Desktop\cheapec2.com"
pages = [f for f in os.listdir(root) if f.endswith(".html")]
bad = []
for fn in sorted(pages):
    t = io.open(os.path.join(root, fn), encoding="utf-8").read()
    if "chatwootSDK.run" not in t:
        bad.append(fn + " no-sdk")
    if "ccfyNp8gUgpsjkmnqfhy5U9D" not in t:
        bad.append(fn + " no-token")
    if t.index("chatwootSDK") > t.index("</body>"):
        bad.append(fn + " after-body")
print("pages:", len(pages), "| issues:", bad if bad else "none")
sys.exit(1 if bad else 0)

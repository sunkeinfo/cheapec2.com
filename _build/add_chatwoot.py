# -*- coding: utf-8 -*-
"""Insert the Chatwoot widget snippet into every page before </body>."""
import io, os, sys

ROOT = r"C:\Users\sunke\Desktop\cheapec2.com"

SNIPPET = """<script>
  (function(d,t) {
    var BASE_URL="https://app.chatwoot.com";
    var g=d.createElement(t),s=d.getElementsByTagName(t)[0];
    g.src=BASE_URL+"/packs/js/sdk.js";
    g.async = true;
    s.parentNode.insertBefore(g,s);
    g.onload=function(){
      window.chatwootSDK.run({
        websiteToken: 'ccfyNp8gUgpsjkmnqfhy5U9D',
        baseUrl: BASE_URL
      })
    }
  })(document,"script");
</script>"""

pages = [f for f in os.listdir(ROOT) if f.endswith(".html")]
count = 0
for fn in sorted(pages):
    p = os.path.join(ROOT, fn)
    with io.open(p, encoding="utf-8") as fh:
        html = fh.read()
    if "chatwootSDK" in html:
        print("already present:", fn)
        continue
    if "</body>" not in html:
        print("NO BODY:", fn)
        continue
    html = html.replace("</body>", SNIPPET + "\n</body>", 1)
    with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html)
    count += 1
    print("inserted:", fn)

print("inserted count:", count)
sys.exit(0 if count else 1)

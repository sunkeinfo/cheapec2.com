# -*- coding: utf-8 -*-
"""Retheme style.css: dark navy -> light blue-sky / white freshness."""
import io, sys

P = r"C:\Users\sunke\Desktop\cheapec2.com\assets\css\style.css"
with io.open(P, encoding="utf-8") as fh:
    css = fh.read()

PAIRS = [
# 1) design tokens
(""":root{
  --bg:#0A101F;
  --bg-2:#0D1626;
  --bg-3:#132037;
  --bg-4:#182540;
  --line:#223149;
  --line-2:#2E3F62;
  --text:#E9EEF8;
  --text-2:#A9B6D2;
  --text-3:#6D7FA3;
  --accent:#FF9900;
  --accent-2:#FFB14D;
  --accent-ink:#0A101F;
  --green:#3DD68C;
  --link:#7FB4FF;
  --disc-15:#3DD68C;
  --disc-20:#7BD88A;
  --disc-23:#A7D97B;
  --disc-25:#C9D369;
  --disc-30:#E6BE4D;
  --disc-35:#FF9900;""",
 """:root{
  --bg:#F2FAFF;
  --bg-2:#FFFFFF;
  --bg-3:#E8F3FE;
  --bg-4:#D8EAFB;
  --line:#D6E6F6;
  --line-2:#A9C9EA;
  --text:#16324F;
  --text-2:#49668F;
  --text-3:#7C93B6;
  --accent:#FF9900;
  --accent-2:#F08A00;
  --accent-ink:#1A2B44;
  --green:#0E9F6E;
  --link:#1E6FD9;
  --disc-15:#0E9F6E;
  --disc-20:#2E9E5C;
  --disc-23:#5E9A3E;
  --disc-25:#8B9A35;
  --disc-30:#C1872B;
  --disc-35:#F27E00;"""),
# 2) sky + clouds background
("""body::before{
  content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;
  background:
    radial-gradient(640px 420px at 50% -140px, rgba(255,153,0,.14), transparent 65%),
    radial-gradient(900px 500px at 88% 108%, rgba(61,214,140,.07), transparent 60%),
    radial-gradient(700px 460px at 6% 78%, rgba(127,180,255,.05), transparent 60%);
}""",
 """body::before{
  content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;
  background:
    radial-gradient(240px 130px at 13% 8%, rgba(255,255,255,.98), transparent 72%),
    radial-gradient(360px 180px at 25% 5%, rgba(255,255,255,.9), transparent 72%),
    radial-gradient(250px 135px at 80% 9%, rgba(255,255,255,.95), transparent 72%),
    radial-gradient(380px 190px at 70% 4%, rgba(255,255,255,.85), transparent 72%),
    linear-gradient(180deg,#8FC6F8 0%,#C9E6FC 40%,#EFF9FF 74%,#FFFFFF 100%);
}"""),
# 3) nav frosted white
("""  background:rgba(10,16,31,.82);backdrop-filter:blur(14px);""",
 """  background:rgba(255,255,255,.86);backdrop-filter:blur(14px);"""),
# 4) nav link hover
(""".nav-link:hover{color:var(--text);background:rgba(255,255,255,.05);text-decoration:none}""",
 """.nav-link:hover{color:var(--text);background:rgba(30,111,217,.08);text-decoration:none}"""),
# 5) dropdown shadow
("""box-shadow:0 18px 44px rgba(0,0,0,.45);""",
 """box-shadow:0 18px 44px rgba(36,90,150,.18);"""),
# 6) dropdown hover
(""".dropdown a:hover{background:rgba(255,153,0,.1);color:var(--accent-2);text-decoration:none}""",
 """.dropdown a:hover{background:rgba(255,153,0,.14);color:var(--accent-2);text-decoration:none}"""),
# 7) switch track
(""".switch{
  display:inline-flex;border:1px solid var(--line-2);border-radius:999px;padding:4px;gap:4px;
  background:var(--bg-2);
}""",
 """.switch{
  display:inline-flex;border:1px solid var(--line-2);border-radius:999px;padding:4px;gap:4px;
  background:var(--bg-3);
}"""),
# 8) pricing row hover
("""table.pricing tbody tr:hover{background:rgba(255,153,0,.05)}""",
 """table.pricing tbody tr:hover{background:rgba(255,153,0,.07)}"""),
# 9) strikethrough red
("""text-decoration-color:rgba(242,92,84,.55)""",
 """text-decoration-color:rgba(214,48,49,.55)"""),
# 10-16) savings badges (deeper greens/orange for light bg)
(""".sav{display:inline-flex;align-items:center;justify-content:center;font-family:var(--font-m);font-size:12.5px;font-weight:600;border-radius:999px;padding:4px 11px;white-space:nowrap;background:rgba(61,214,140,.12);color:var(--green)}""",
 """.sav{display:inline-flex;align-items:center;justify-content:center;font-family:var(--font-m);font-size:12.5px;font-weight:600;border-radius:999px;padding:4px 11px;white-space:nowrap;background:rgba(14,159,110,.13);color:var(--green)}"""),
(""".sav--20{background:rgba(123,216,138,.13);color:#8FE0A4}""",
 """.sav--20{background:rgba(46,158,92,.14);color:#1F8A4D}"""),
(""".sav--23{background:rgba(167,217,123,.14);color:#BFE58E}""",
 """.sav--23{background:rgba(94,154,62,.15);color:#5C8A36}"""),
(""".sav--25{background:rgba(201,211,105,.15);color:#DCE083}""",
 """.sav--25{background:rgba(139,154,53,.16);color:#7C8A2E}"""),
(""".sav--30{background:rgba(230,190,77,.16);color:#F0C96A}""",
 """.sav--30{background:rgba(193,135,43,.17);color:#A96F1E}"""),
(""".sav--35{background:rgba(255,153,0,.16);color:var(--accent-2)}""",
 """.sav--35{background:rgba(242,126,0,.16);color:#D97A00}"""),
# 17) trust pills -> white
("""background:rgba(19,32,55,.75);border:1px solid var(--line);border-radius:999px;""",
 """background:rgba(255,255,255,.9);border:1px solid var(--line-2);border-radius:999px;"""),
# 18) cta band soft orange
("""    linear-gradient(180deg,rgba(255,153,0,.1),transparent 60%),""",
 """    linear-gradient(180deg,rgba(255,153,0,.12),transparent 60%),"""),
# 19) footer light blue
(""".footer{border-top:1px solid var(--line);margin-top:24px;background:var(--bg-2)}""",
 """.footer{border-top:1px solid var(--line);margin-top:24px;background:var(--bg-3)}"""),
# 20) card shadows for fresh feel
(""".card{
  background:var(--bg-2);border:1px solid var(--line);border-radius:var(--radius);
  padding:26px;transition:border-color .18s,transform .18s;
}""",
 """.card{
  background:var(--bg-2);border:1px solid var(--line);border-radius:var(--radius);
  box-shadow:0 10px 30px rgba(36,90,150,.07);
  padding:26px;transition:border-color .18s,transform .18s;
}"""),
(""".series-card{
  background:var(--bg-2);border:1px solid var(--line);border-radius:var(--radius);
  padding:24px;display:flex;flex-direction:column;gap:10px;position:relative;overflow:hidden;
  transition:border-color .18s,transform .18s;
}""",
 """.series-card{
  background:var(--bg-2);border:1px solid var(--line);border-radius:var(--radius);
  box-shadow:0 10px 30px rgba(36,90,150,.07);
  padding:24px;display:flex;flex-direction:column;gap:10px;position:relative;overflow:hidden;
  transition:border-color .18s,transform .18s;
}"""),
(""".sol-card{
  background:var(--bg-2);border:1px solid var(--line);border-radius:var(--radius);
  padding:24px;display:flex;flex-direction:column;gap:10px;transition:border-color .18s,transform .18s;
}""",
 """.sol-card{
  background:var(--bg-2);border:1px solid var(--line);border-radius:var(--radius);
  box-shadow:0 10px 30px rgba(36,90,150,.07);
  padding:24px;display:flex;flex-direction:column;gap:10px;transition:border-color .18s,transform .18s;
}"""),
(""".table-card{background:var(--bg-2);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden}""",
 """.table-card{background:var(--bg-2);border:1px solid var(--line);border-radius:var(--radius);box-shadow:0 10px 30px rgba(36,90,150,.07);overflow:hidden}"""),
# 21) discount-box white
(""".discount-box{margin-top:20px;background:var(--bg-2);border:1px solid var(--line);border-radius:var(--radius);padding:20px 22px 26px}""",
 """.discount-box{margin-top:20px;background:var(--bg-2);border:1px solid var(--line);border-radius:var(--radius);box-shadow:0 10px 30px rgba(36,90,150,.07);padding:20px 22px 26px}"""),
]

missed = []
for old, new in PAIRS:
    if old not in css:
        missed.append(old[:60])
        continue
    css = css.replace(old, new, 1)

with io.open(P, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(css)

print("pairs:", len(PAIRS), "| missed:", len(missed))
for m in missed:
    print("  MISS:", m)
sys.exit(1 if missed else 0)

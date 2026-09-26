# -*- coding: utf-8 -*-
import io

P = r"C:\Users\sunke\Desktop\cheapec2.com\assets\css\style.css"
with io.open(P, encoding="utf-8") as fh:
    css = fh.read()

if "/* ---------- register form ---------- */" in css:
    print("already present")
else:
    block = """/* ---------- register form ---------- */
.field{margin-bottom:18px}
.field label{display:block;font-weight:600;font-size:14px;color:var(--text);margin-bottom:7px}
.field .hint{font-size:12.5px;color:var(--text-3);margin-top:5px}
.field input,.field select,.field textarea{
  width:100%;padding:11px 14px;border:1px solid var(--line-2);border-radius:10px;
  background:#fff;color:var(--text);font:inherit;font-size:15px;transition:border-color .15s,box-shadow .15s;
}
.field input:focus,.field select:focus,.field textarea:focus{
  outline:none;border-color:var(--accent);box-shadow:0 0 0 3px rgba(255,153,0,.18);
}
.field textarea{resize:vertical;min-height:92px}
.pick{display:flex;flex-wrap:wrap;gap:8px}
.pick button{
  border:1px solid var(--line-2);background:#fff;color:var(--text-2);
  border-radius:999px;padding:9px 15px;font:inherit;font-size:14px;cursor:pointer;
  min-height:44px;transition:background .15s,border-color .15s,color .15s;
}
.pick button:hover{border-color:var(--accent);color:var(--accent-2)}
.pick button.active{background:var(--accent);border-color:var(--accent);color:var(--accent-ink);font-weight:600}
.agree{display:flex;align-items:flex-start;gap:10px;font-size:14px;color:var(--text-2)}
.agree input{margin-top:3px;width:17px;height:17px;flex:0 0 auto;accent-color:var(--accent)}
.success-panel{text-align:center;padding:10px 6px}
.success-panel .ok{width:52px;height:52px;margin:0 auto 18px;display:flex;align-items:center;justify-content:center;background:rgba(14,159,110,.14);border-radius:50%}
.success-panel h2{margin-bottom:10px}
.success-panel p{color:var(--text-2);max-width:560px;margin:0 auto 14px}
.success-panel .sum{background:var(--bg-3);border:1px solid var(--line);border-radius:12px;padding:16px 20px;text-align:left;font-size:14px;line-height:1.9;color:var(--text-2);max-width:560px;margin:0 auto 18px}
.success-panel .sum b{color:var(--text);font-family:var(--font-m);font-weight:600}

/* ---------- utility ---------- */"""
    css = css.replace("/* ---------- utility ---------- */", block, 1)
    with io.open(P, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(css)
    print("inserted")

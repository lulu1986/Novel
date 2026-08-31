# -*- coding: utf-8 -*-
from pathlib import Path

p = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt")
out = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\流水线\logs\_dense_soft.txt")
lines = p.read_text(encoding="utf-8").splitlines()
hits = []
for i, l in enumerate(lines, 1):
    s = l.strip()
    if not s or s.startswith("【") or s.startswith("---"):
        continue
    if s.startswith('"') and s.count("，") < 5:
        continue  # dialogue OK unless very comma-heavy
    commas = s.count("，")
    if len(s) >= 70 and commas >= 3 and not s.startswith('"'):
        hits.append(f"{i}\tc={commas}\tlen={len(s)}\t{s[:140]}")
out.write_text("\n".join(hits), encoding="utf-8")
print("soft dense nar", len(hits))

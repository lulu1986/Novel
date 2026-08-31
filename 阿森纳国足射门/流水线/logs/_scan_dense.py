# -*- coding: utf-8 -*-
from pathlib import Path

p = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt")
out = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\流水线\logs\_dense_candidates.txt")
lines = p.read_text(encoding="utf-8").splitlines()
hits = []
for i, l in enumerate(lines, 1):
    s = l.strip()
    if not s:
        continue
    if s.startswith("【") or s.startswith("---"):
        continue
    if s.startswith("完成条件") or s.startswith("奖励"):
        continue
    if s.startswith("第") and "章" in s[:12] and len(s) < 30:
        continue
    commas = s.count("，")
    if (len(s) >= 85 and commas >= 3) or (len(s) >= 110 and commas >= 2):
        kind = "dlg" if s.startswith('"') else "nar"
        hits.append(f"{i}\t{kind}\tc={commas}\tlen={len(s)}\t{s}")
out.write_text("\n".join(hits), encoding="utf-8")
print("count", len(hits))
print("written", out)

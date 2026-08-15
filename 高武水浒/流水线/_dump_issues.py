# -*- coding: utf-8 -*-
from pathlib import Path
t = Path(r"C:\Users\xiaol\Desktop\小说\高武水浒\正文.txt").read_text(encoding="utf-8")
a = t.find("# 第九十四章")
ch = t[a:]
lines = ch.splitlines()
need = {77, 135, 147, 171, 175, 233, 237, 309, 435, 459, 481, 537}
out = []
for i in sorted(need):
    if i-1 < len(lines):
        out.append(f"{i}|{lines[i-1]}")
Path(r"C:\Users\xiaol\Desktop\小说\高武水浒\流水线\_issues_snip.txt").write_text("\n".join(out), encoding="utf-8")
print("wrote", len(out))

# -*- coding: utf-8 -*-
from pathlib import Path
t = Path(r"C:\Users\xiaol\Desktop\小说\高武水浒\正文.txt").read_text(encoding="utf-8")
a = t.find("# 第九十四章")
ch = t[a:]
for i, line in enumerate(ch.splitlines(), 1):
    if "——" in line:
        print(i, "DASH", line[:140])
    s = line.strip()
    if s.startswith('"') and s.endswith('"') and len(s) <= 12:
        print(i, "SHORT", s)

# -*- coding: utf-8 -*-
import json
from pathlib import Path

src = Path(r"c:\Users\xiaol\Desktop\小说\沙尔克射门\足球网文精读Map\A_paragraphs.jsonl")
outp = Path(r"c:\Users\xiaol\Desktop\小说\沙尔克射门\足球网文精读Map\03_A比赛动作链\_A2_list.txt")
rows = []
for line in src.open(encoding="utf-8"):
    r = json.loads(line)
    if r["book"] == "A" and r["chapter"] == 2:
        rows.append(f"{r['para']:03d} L{r['line']} {r['excerpt']}")
outp.write_text("\n".join(rows), encoding="utf-8")
print(len(rows))

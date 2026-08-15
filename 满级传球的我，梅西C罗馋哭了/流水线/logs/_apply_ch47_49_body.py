# -*- coding: utf-8 -*-
from pathlib import Path
import re

p = Path(__file__).resolve().parents[2] / "正文.txt"
text = p.read_text(encoding="utf-8")
start = text.find("----------------------------------------\n\n第四十七章")
if start < 0:
    start = text.find("第四十七章　没有被浪费")
    sep = text.rfind("----------------------------------------", 0, start)
    if sep >= 0 and start - sep < 80:
        start = sep

new = Path(__file__).with_name("_ch47_49_body.txt").read_text(encoding="utf-8")
text2 = text[:start] + new.rstrip() + "\n"
p.write_text(text2, encoding="utf-8")
for title in ["第四十七章", "第四十八章", "第四十九章"]:
    i = text2.find(title)
    nxt = None
    for t2 in ["第四十八章", "第四十九章", "第五十章"]:
        j = text2.find(t2, i + 5)
        if j > i:
            nxt = j
            break
    chunk = text2[i:nxt] if nxt else text2[i:]
    print(title, len(re.findall(r"[\u4e00-\u9fff]", chunk)))
print("lines", len(text2.splitlines()))

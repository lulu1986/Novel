# -*- coding: utf-8 -*-
from pathlib import Path
src = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\参考文章\足球球盲太子开局梭哈长传\足球球盲太子开局梭哈长传.txt")
out = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\流水线\logs\_ref_model_reject.txt")
t = src.read_text(encoding="gbk", errors="ignore")
for kw in ["女模特", "模特", "肯达尔", "加我", "微信", "电话", "拒绝"]:
    print(kw, t.count(kw))
# find 女模特 context
i = t.find("女模特")
parts = []
while i >= 0:
    parts.append(t[max(0,i-800):i+600])
    parts.append("\n=====\n")
    i = t.find("女模特", i+1)
out.write_text("".join(parts), encoding="utf-8")
print("parts", len(parts)//2)

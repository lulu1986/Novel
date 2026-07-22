# -*- coding: utf-8 -*-
from pathlib import Path
src = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\参考文章\足球球盲太子开局梭哈长传\足球球盲太子开局梭哈长传.txt")
out = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\流水线\logs\_ref_kendall.txt")
t = src.read_text(encoding="gbk", errors="ignore")
parts=[]
start=0
while True:
    i=t.find("肯达尔", start)
    if i<0: break
    parts.append("===== %d =====\n"%i)
    parts.append(t[max(0,i-500):min(len(t),i+2000)])
    parts.append("\n")
    start=i+3
# also 微信 contexts
start=0
while True:
    i=t.find("微信", start)
    if i<0: break
    parts.append("===== wechat %d =====\n"%i)
    parts.append(t[max(0,i-300):min(len(t),i+800)])
    parts.append("\n")
    start=i+2
out.write_text("".join(parts), encoding="utf-8")
print("kendall", t.count("肯达尔"), "wechat", t.count("微信"), "out", len(parts))

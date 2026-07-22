# -*- coding: utf-8 -*-
from pathlib import Path

src = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\参考文章\足球球盲太子开局梭哈长传\足球球盲太子开局梭哈长传.txt")
out = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\流水线\logs\_ref_ad_full.txt")
t = src.read_text(encoding="gbk", errors="ignore")
# dump every paragraph containing 广告/代言/模特/微信 with context
idxs = []
for kw in ["广告", "代言", "模特", "微信", "商业"]:
    start = 0
    while True:
        i = t.find(kw, start)
        if i < 0:
            break
        idxs.append(i)
        start = i + 1
idxs = sorted(set(idxs))
# merge nearby
clusters = []
for i in idxs:
    if not clusters or i - clusters[-1][1] > 1500:
        clusters.append([i, i])
    else:
        clusters[-1][1] = i
parts = []
for a, b in clusters:
    lo = max(0, a - 400)
    hi = min(len(t), b + 1500)
    parts.append(t[lo:hi])
    parts.append("\n\n----------\n\n")
out.write_text("".join(parts), encoding="utf-8")
print("clusters", len(clusters), "outchars", sum(len(p) for p in parts))

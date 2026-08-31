# -*- coding: utf-8 -*-
from pathlib import Path
import re

src = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\参考文章\足球球盲太子开局梭哈长传\足球球盲太子开局梭哈长传.txt")
out = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\流水线\logs\_ref_ad_excerpts.txt")
t = src.read_text(encoding="gbk", errors="ignore")
keys = ["广告", "代言", "模特", "拍摄", "微信", "名片", "联系方式", "商业", "代言费", "棚"]
# find chapter chunks containing ad keywords
hits = []
for m in re.finditer(r".{0,40}(广告|代言|模特|拍摄广告|拍广告|商业代言|联系方式|微信).{0,80}", t):
    hits.append((m.start(), m.group(0).replace("\n", " ")))

# unique nearby windows of ~800 chars around top keyword clusters
windows = []
seen = set()
for kw in ["拍广告", "广告拍摄", "代言", "模特", "加微信", "联系方式", "名片", "广告片", "拍摄日", "商业"]:
    start = 0
    while True:
        i = t.find(kw, start)
        if i < 0:
            break
        a = max(0, i - 200)
        b = min(len(t), i + 1200)
        key = (a // 500)
        if key not in seen:
            seen.add(key)
            windows.append((i, kw, t[a:b]))
        start = i + len(kw)
        if len(windows) > 40:
            break

windows.sort(key=lambda x: x[0])
parts = []
for i, (pos, kw, w) in enumerate(windows[:25]):
    parts.append("===== #%d pos=%d kw=%s =====\n%s\n" % (i + 1, pos, kw, w))
out.write_text("\n".join(parts), encoding="utf-8")
print("windows", len(windows), "written", out)
print("sample counts", {k: t.count(k) for k in ["广告", "代言", "模特", "微信", "名片"]})

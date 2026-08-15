# -*- coding: utf-8 -*-
import re
from pathlib import Path

text = Path("正文.txt").read_text(encoding="utf-8")
lines = text.splitlines()
# find ch41 start line
start = next(i for i, L in enumerate(lines) if L.startswith("第四十一章"))
chunk = "\n".join(lines[start:])
parts = re.split(r"(?=第[零一二三四五六七八九十百]+章)", chunk)
patterns = {
    "minutes": r"第\d+分钟",
    "hupu": r"虎扑",
    "wenger_ju": r"温格只说了几句",
    "phone": r"把手机扣|屏幕扣进",
    "stage": r"阶段目标",
    "window": r"窗外.*很静",
    "lisa_clip": r"你拿去看|前门柱|后门柱|热图",
    "forum_floor": r"一楼|二楼|三楼",
}
print("Ch41+ scan (line>=7765 area)")
print("chapter | min | hupu | wj | phone | stage | lisa | tot | len")
rows = []
for p in parts:
    m = re.match(r"(第[^\n]+章[^\n]*)", p)
    if not m:
        continue
    title = m.group(1)
    s = {k: len(re.findall(v, p)) for k, v in patterns.items()}
    total = sum(s.values())
    rows.append((s["minutes"], total, title, len(p), s))
rows.sort(reverse=True)
for mn, total, title, ln, s in rows:
    flag = total >= 2 or mn >= 4
    if flag or mn >= 1:
        print(
            f"{title[:18]:18s} | {s['minutes']:3d} | {s['hupu']:2d} | {s['wenger_ju']:2d} | "
            f"{s['phone']:2d} | {s['stage']:2d} | {s['lisa_clip']:2d} | {total:3d} | {ln:5d}"
        )

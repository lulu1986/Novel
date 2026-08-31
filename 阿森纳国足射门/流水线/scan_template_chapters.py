# -*- coding: utf-8 -*-
"""Scan 正文.txt per chapter for old-template density."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
text = (ROOT / "正文.txt").read_text(encoding="utf-8")
parts = re.split(r"(?=第[零一二三四五六七八九十百]+章)", text)
patterns = {
    "minutes": r"第\d+分钟",
    "hupu": r"虎扑",
    "floor": r"一楼|二楼|三楼",
    "wenger_ju": r"温格只说了几句",
    "phone": r"把手机扣|屏幕扣进",
    "window": r"窗外.*很静",
    "stage": r"阶段目标",
    "lisa_sms": r"剪了.*段|腿还好吗|先拉伸",
}
rows = []
for p in parts:
    m = re.match(r"(第[^\n]+章)", p)
    if not m:
        continue
    title = m.group(1)
    scores = {k: len(re.findall(v, p)) for k, v in patterns.items()}
    total = sum(scores.values())
    rows.append((total, scores, title, len(p)))
rows.sort(key=lambda x: (x[0], x[1]["minutes"]), reverse=True)
print("chapter | min | hupu | floor | wj | phone | chars")
for total, s, title, ln in rows:
    if total == 0 and s["minutes"] < 3:
        continue
    print(
        f"{title[:18]:18s} | {s['minutes']:3d} | {s['hupu']:2d} | {s['floor']:2d} | "
        f"{s['wenger_ju']:2d} | {s['phone']:2d} | {ln:5d}"
    )

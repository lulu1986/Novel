# -*- coding: utf-8 -*-
"""Fix Ch48-56 CSV attrs after Ch48 random reward correction."""
from __future__ import annotations

import csv
from pathlib import Path

p = Path(__file__).resolve().parents[2] / "Ch1-100_执行总表.csv"
rows = list(csv.reader(p.open(encoding="utf-8-sig", newline="")))
header = rows[0]
idx = {name: i for i, name in enumerate(header)}

for r in rows[1:]:
    if not r or not r[0].isdigit():
        continue
    n = int(r[0])
    if n == 48:
        r[idx["力量"]] = "65"
        r[idx["长传"]] = "69"
        r[idx["抢断"]] = "57"
        r[idx["拦截"]] = "62"
        r[idx["防守站位"]] = "61"
        r[idx["技能/奖励"]] = "随机属性提升"
        r[idx["本章属性Δ"]] = "关键直塞3/3；随机·抢断55→57；拦截60→62；防守站位59→61"
        if "青铜" in r[idx["本场贡献"]]:
            r[idx["本场贡献"]] = r[idx["本场贡献"]].replace("青铜箱+", "").replace("+青铜箱", "")
            r[idx["本场贡献"]] = r[idx["本场贡献"]].replace("青铜箱", "随机属性")
    elif 49 <= n <= 54:
        r[idx["力量"]] = "65"
        r[idx["长传"]] = "69"
        r[idx["抢断"]] = "57"
        r[idx["拦截"]] = "62"
        r[idx["防守站位"]] = "61"
    elif n == 55:
        r[idx["力量"]] = "65"
        r[idx["长传"]] = "69"
        r[idx["抢断"]] = "57"
        r[idx["拦截"]] = "63"
        r[idx["防守站位"]] = "61"
        r[idx["本章属性Δ"]] = "纽卡消耗；拦截62→63"
    elif n == 56:
        r[idx["力量"]] = "65"
        r[idx["长传"]] = "69"
        r[idx["抢断"]] = "57"
        r[idx["拦截"]] = "63"
        r[idx["防守站位"]] = "61"
        # strip fake half-season cap wording if present
        if "半程封顶" in r[idx["比分过程"]]:
            r[idx["比分过程"]] = (
                r[idx["比分过程"]]
                .replace("｜官方半程封顶", "")
                .replace("官方半程封顶", "真实球权链条·官方助攻记扎卡")
            )

with p.open("w", encoding="utf-8-sig", newline="") as f:
    csv.writer(f).writerows(rows)

print("CSV updated Ch48-56")
for r in rows[1:]:
    if not r or not r[0].isdigit():
        continue
    n = int(r[0])
    if 47 <= n <= 56:
        print(
            n,
            r[idx["力量"]],
            r[idx["长传"]],
            r[idx["抢断"]],
            r[idx["拦截"]],
            r[idx["防守站位"]],
            r[idx["本章属性Δ"]][:50],
        )

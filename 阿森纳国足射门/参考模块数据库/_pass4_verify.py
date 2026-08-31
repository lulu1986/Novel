# -*- coding: utf-8 -*-
"""Pass4 verify: lectures and 腿酸 must be near-zero from L5200."""
import re
from pathlib import Path

BODY = Path(__file__).resolve().parent.parent / "正文.txt"
lines = BODY.read_text(encoding="utf-8").splitlines()

BAN = [
    "冲我抬一眼",
    "冲我抬一下",
    "然后就去盯球",
    "点完就去盯球",
    "连一眼都不给",
    "别找我，我找你",
    "眼里只能有球",
    "别老惦记回头",
    "上场前记得朝摄像区",
    "朝摄像区看我一眼",
    "朝摄像区抬一下眼",
    "腿酸不酸",
    "谁腿酸",
    "小腿还酸不酸",
    "腿是不是又酸了",
    "肩膀还酸不酸",
    "腿比嗓子",
]

ok = True
print("=== Pass4 BAN hits from L5200 ===")
for i in range(5200, len(lines) + 1):
    t = lines[i - 1]
    for b in BAN:
        if b in t:
            print(f"FAIL L{i}: {b} | {t.strip()[:100]}")
            ok = False
if ok:
    print("PASS: no banned lecture/腿酸 templates from L5200")

# count remaining soft clusters
soft = {"压缩腿套": 0, "肌贴": 0, "机位旁": 0, "酸意": 0, "铁桶": 0}
for i in range(5200, len(lines) + 1):
    t = lines[i - 1]
    for k in soft:
        if k in t:
            soft[k] += 1
print("soft counts:", soft)

# -*- coding: utf-8 -*-
"""全文复读模板扫描"""
from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BODY = ROOT / "正文.txt"
OUT = Path(__file__).resolve().parent / "scan_全文复读模板.md"

lines = BODY.read_text(encoding="utf-8").splitlines()

ch_at = []
for i, l in enumerate(lines):
    if re.match(r"^第.+章", l.strip()):
        ch_at.append(i)


def chap(i: int) -> int:
    c = 0
    for j, s in enumerate(ch_at):
        if i >= s:
            c = j + 1
        else:
            break
    return c


PATS = [
    ("系鞋带/护踝", r"系鞋带|系紧护踝|整理护踝|鞋带又勒|低头系"),
    ("抬/扬下巴", r"抬了抬下巴|扬了扬下巴"),
    ("撞肩/拍肩/肘碰", r"撞了下?.{0,4}肩膀|拍了拍?.{0,4}肩|用力拍.{0,4}后背|手肘碰"),
    ("冰袋/冰敷", r"冰袋|冰敷"),
    ("倒稳叮嘱", r"倒稳|先把球倒"),
    ("别硬塞", r"别.{0,6}硬塞|中路别硬"),
    ("第一脚", r"第一脚"),
    ("传得漂亮", r"传得漂亮"),
    ("太棒了", r"太棒了"),
    ("摄像区挥/扬", r"摄像区"),
    ("拉伸", r"拉伸"),
    ("拧水瓶/瓶盖", r"拧.{0,4}水瓶|拧瓶盖"),
    ("竖拇指", r"竖.{0,4}拇指"),
    ("教女", r"教女"),
    ("腿酸/早点睡", r"腿.{0,4}酸|早点睡|别熬夜"),
    ("灌水", r"灌.{0,6}水"),
    ("系统叮", r"叮——"),
    ("把球传好类空叮嘱", r"把球传好|把球踢好|好好传球|传球要紧"),
]

out: list[str] = []
out.append("# 全文复读模板扫描\n")
out.append(f"正文行数 {len(lines)} · 章约 {len(ch_at)}\n")

for name, pat in PATS:
    hits = []
    for i, l in enumerate(lines):
        if re.search(pat, l):
            hits.append((chap(i), i + 1, l.strip()[:100]))
    out.append(f"## {name} ×{len(hits)}")
    cc = Counter(h[0] for h in hits)
    top = "；".join(f"Ch{k}×{v}" for k, v in cc.most_common(10))
    out.append(f"分章：{top}")
    for h in hits[:8]:
        out.append(f"- L{h[1]} Ch{h[0]}: {h[2]}")
    if len(hits) > 8:
        out.append(f"- …另有 {len(hits) - 8} 条")
    out.append("")

# exact dialogue repeats
dlg: Counter[str] = Counter()
for l in lines:
    s = l.strip()
    if len(s) >= 4 and s.startswith('"') and s.endswith('"') and len(s) <= 50:
        dlg[s] += 1

out.append("## 整行对白复读（≥3次）")
for s, n in dlg.most_common(60):
    if n >= 3:
        out.append(f"- ×{n} {s}")
out.append("")

# 系鞋带 detail
out.append("## 【重点】系鞋带全文位置")
for i, l in enumerate(lines):
    if "系鞋带" in l or "鞋带" in l:
        out.append(f"- L{i+1} Ch{chap(i)}: {l.strip()[:120]}")

OUT.write_text("\n".join(out), encoding="utf-8")
print(f"wrote {OUT}")
# summary top
for name, pat in PATS:
    n = sum(1 for l in lines if re.search(pat, l))
    if n >= 8:
        print(f"{n:3d} {name}")

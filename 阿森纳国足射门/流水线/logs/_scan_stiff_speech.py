# -*- coding: utf-8 -*-
"""扫全文：对人说话的生硬/机器/分析师腔"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BODY = ROOT / "正文.txt"
OUT = Path(__file__).resolve().parent / "scan_生硬机器腔.md"

lines = BODY.read_text(encoding="utf-8").splitlines()

# chapter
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
    ("时间戳/导出/对轨/备份", r"时间戳|导出|对轨|抽了轨|机位备份|留了轨"),
    ("标红对人说", r"标红"),
    ("看死/盯死口头禅", r"看死|盯死"),
    ("热图对人叮嘱", r"热图"),
    ("会很吵/很吵", r"会很吵|看台.{0,6}吵"),
    ("往近门柱挤/抢", r"往近门柱|爱往近|专抢近门柱"),
    ("视网膜/元解释", r"视网膜|显形|系统面板|高亮线"),
    ("半截分析词", r"空当找得|接球点|压迫链|出球窗口|停球窗口"),
    ("像两团/像两张网AI喻", r"像两团|像两张网|像两道"),
    ("你自己先翻/自己翻", r"你自己先?翻|自己翻"),
    ("闷头猜", r"闷头猜"),
    ("画面很好看派活", r"画面很好看"),
    ("把这些做对", r"把这些做对|做扎实"),
    ("红点堆在", r"红点堆在"),
]

out = ["# 生硬/机器腔扫描\n"]
all_hits = []
for name, pat in PATS:
    hits = []
    for i, l in enumerate(lines):
        s = l.strip()
        if not s:
            continue
        # focus dialogue-ish or lisa/coach
        if re.search(pat, s):
            is_dlg = s.startswith('"') or "：" in s[:20] or s.startswith("「")
            hits.append((chap(i), i + 1, is_dlg, s[:120]))
            all_hits.append((name, chap(i), i + 1, is_dlg, s[:120]))
    dlg_n = sum(1 for h in hits if h[2])
    out.append(f"## {name} ×{len(hits)}（对白约{dlg_n}）")
    for h in hits[:12]:
        tag = "对白" if h[2] else "旁白"
        out.append(f"- L{h[1]} Ch{h[0]} [{tag}] {h[3]}")
    if len(hits) > 12:
        out.append(f"- …另有 {len(hits)-12}")
    out.append("")

OUT.write_text("\n".join(out), encoding="utf-8")
print("wrote", OUT)
print("total tagged lines", len(all_hits))
# print dialogue priority
print("--- dialogue priority ---")
for name, ch, ln, is_dlg, snip in all_hits:
    if is_dlg and name in (
        "时间戳/导出/对轨/备份",
        "标红对人说",
        "看死/盯死口头禅",
        "热图对人叮嘱",
        "会很吵/很吵",
        "你自己先翻/自己翻",
        "闷头猜",
        "画面很好看派活",
    ):
        print(f"{name} L{ln}: {snip}")

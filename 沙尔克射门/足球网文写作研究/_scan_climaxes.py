# -*- coding: utf-8 -*-
"""Pull short climax windows: goals in A, system/coach beats in 满级传球."""
import json
from pathlib import Path

ROOT = Path(r"c:\Users\xiaol\Desktop\小说\沙尔克射门")
CRAFT = ROOT / "参考模块数据库" / "chapters_craft"
OUT = ROOT / "足球网文写作研究" / "_extracts"

A_CHS = [2, 4, 5, 8, 12, 16, 18, 24, 28, 32, 36, 40, 46, 50, 58, 66, 72, 80, 90, 100, 120, 140, 160, 180, 200]
M_CHS = [1, 2, 3, 5, 7, 8, 11, 15, 20, 27, 33, 40, 48, 55, 70, 85, 100, 116, 141, 150]


def slice_hits(lines, start, end, keys, radius=6, limit=3):
    body = []
    for i in range(start - 1, min(end, len(lines))):
        body.append((i + 1, lines[i].strip()))
    hits = []
    for idx, (ln, t) in enumerate(body):
        if any(k in t for k in keys) and len(t) > 4:
            lo = max(0, idx - radius)
            hi = min(len(body), idx + radius + 1)
            chunk = [(body[j][0], body[j][1]) for j in range(lo, hi) if body[j][1]]
            hits.append(chunk)
            if len(hits) >= limit:
                break
    return hits


def dump(label, craft_dir, src, chapters, keys):
    lines = src.read_text(encoding="utf-8").splitlines()
    parts = []
    for n in chapters:
        p = CRAFT / craft_dir / f"Ch{n:03d}.json"
        if not p.exists():
            parts.append(f"## MISSING Ch{n}\n")
            continue
        data = json.loads(p.read_text(encoding="utf-8"))
        start, end = int(data["start_line"]), int(data["end_line"])
        parts.append(f"## Ch{n} {data.get('title')} L{start}-L{end}")
        hits = slice_hits(lines, start, end, keys)
        if not hits:
            parts.append("(no key hit)")
        for h in hits:
            parts.append("---")
            for ln, t in h:
                parts.append(f"L{ln} {t[:120]}")
        parts.append("")
    (OUT / label).write_text("\n".join(parts), encoding="utf-8")
    print(label, "chars", sum(len(x) for x in parts))


dump(
    "A_goals.md",
    "A",
    ROOT / "参考文章" / "足球：国足开除，转身捧起欧洲杯.txt",
    A_CHS,
    ("进了", "球进", "嘭", "当！", "射门"),
)
dump(
    "M_system.md",
    "B",
    ROOT / "参考文章" / "满级传球的我，梅西C罗馋哭了.txt",
    M_CHS,
    ("叮", "合同", "训练", "教练", "面板"),
)

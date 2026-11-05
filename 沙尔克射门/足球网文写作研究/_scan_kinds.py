# -*- coding: utf-8 -*-
import json
from pathlib import Path
ROOT = Path(r"c:\Users\xiaol\Desktop\小说\沙尔克射门")
OUT = ROOT / "足球网文写作研究" / "_extracts" / "new_kinds.md"
keys = ("越位", "点球", "红牌", "中场休息", "换下", "伤退", "大巴")

def pull(src, craft, chapters, label):
    lines = src.read_text(encoding="utf-8").splitlines()
    parts = [f"# {label}"]
    n = 0
    for ch in chapters:
        p = craft / f"Ch{ch:03d}.json"
        if not p.exists():
            continue
        data = json.loads(p.read_text(encoding="utf-8"))
        start, end = int(data["start_line"]), int(data["end_line"])
        body = [(i+1, lines[i].strip()) for i in range(start-1, min(end, len(lines)))]
        for idx, (ln, t) in enumerate(body):
            if any(k in t for k in keys) and len(t) > 8:
                lo, hi = max(0, idx-3), min(len(body), idx+5)
                parts.append(f"## {label} Ch{ch} {data.get('title')} keyline L{ln}")
                for j in range(lo, hi):
                    if body[j][1]:
                        parts.append(f"L{body[j][0]} {body[j][1][:140]}")
                parts.append("")
                n += 1
                break
        if n >= 14:
            break
    return parts, n

a, na = pull(
    ROOT / "参考文章" / "足球：国足开除，转身捧起欧洲杯.txt",
    ROOT / "参考模块数据库" / "chapters_craft" / "A",
    [7, 9, 13, 15, 17, 19, 21, 26, 27, 29, 31, 34, 39, 41, 44, 48, 52, 54, 56, 61, 64, 68, 74, 76],
    "A",
)
m, nm = pull(
    ROOT / "参考文章" / "满级传球的我，梅西C罗馋哭了.txt",
    ROOT / "参考模块数据库" / "chapters_craft" / "B",
    [10, 14, 16, 17, 19, 21, 24, 26, 28, 32, 35, 38, 45, 50, 65, 75, 80],
    "M",
)
OUT.write_text("\n".join(a + m), encoding="utf-8")
print("A", na, "M", nm)

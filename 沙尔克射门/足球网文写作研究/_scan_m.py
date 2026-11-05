# -*- coding: utf-8 -*-
import json
from pathlib import Path
ROOT = Path(r"c:\Users\xiaol\Desktop\小说\沙尔克射门")
CRAFT = ROOT / "参考模块数据库" / "chapters_craft" / "B"
SRC = ROOT / "参考文章" / "满级传球的我，梅西C罗馋哭了.txt"
OUT = ROOT / "足球网文写作研究" / "_extracts" / "M_more.md"
lines = SRC.read_text(encoding="utf-8").splitlines()
keys = ("合同", "叮", "训练", "头儿", "放假")
parts = []
for n in (6, 9, 12, 13, 18, 22, 25, 30, 36, 42, 60, 90, 110, 130):
    p = CRAFT / f"Ch{n:03d}.json"
    if not p.exists():
        continue
    data = json.loads(p.read_text(encoding="utf-8"))
    start, end = int(data["start_line"]), int(data["end_line"])
    body = [(i+1, lines[i].strip()) for i in range(start-1, min(end, len(lines)))]
    hit = None
    for idx, (ln, t) in enumerate(body):
        if any(k in t for k in keys) and len(t) > 10:
            lo, hi = max(0, idx-3), min(len(body), idx+5)
            hit = [(body[j][0], body[j][1]) for j in range(lo, hi) if body[j][1]]
            break
    if not hit:
        continue
    parts.append(f"## Ch{n} {data.get('title')} L{start}-L{end}")
    for ln, t in hit:
        parts.append(f"L{ln} {t[:140]}")
    parts.append("")
OUT.write_text("\n".join(parts), encoding="utf-8")
print("blocks", parts.count("") )

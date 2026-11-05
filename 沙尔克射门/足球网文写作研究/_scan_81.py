# -*- coding: utf-8 -*-
import json
from pathlib import Path

ROOT = Path(r"c:\Users\xiaol\Desktop\小说\沙尔克射门")
CRAFT = ROOT / "参考模块数据库" / "chapters_craft"
OUT = ROOT / "足球网文写作研究" / "_extracts"
SRC = ROOT / "参考文章" / "足球：国足开除，转身捧起欧洲杯.txt"


def hits(lines, start, end, keys, radius=4, limit=1):
    body = [(i + 1, lines[i].strip()) for i in range(start - 1, min(end, len(lines)))]
    found = []
    for idx, (ln, t) in enumerate(body):
        if any(k in t for k in keys) and len(t) > 8:
            lo, hi = max(0, idx - radius), min(len(body), idx + radius + 1)
            found.append([(body[j][0], body[j][1]) for j in range(lo, hi) if body[j][1]])
            if len(found) >= limit:
                break
    return found


def main():
    lines = SRC.read_text(encoding="utf-8").splitlines()
    parts = ["# A_cross_81_200"]
    n = 0
    for ch in range(81, 201, 2):
        p = CRAFT / "A" / f"Ch{ch:03d}.json"
        if not p.exists():
            continue
        data = json.loads(p.read_text(encoding="utf-8"))
        start, end = int(data["start_line"]), int(data["end_line"])
        hs = hits(lines, start, end, ("传中", "下底", "反击开始", "斜塞"))
        if not hs:
            continue
        n += 1
        parts.append(f"\n## Ch{ch} {data.get('title')} L{start}-L{end}")
        for h in hs:
            parts.append("---")
            for ln, t in h:
                parts.append(f"L{ln} {t[:150]}")
        if n >= 18:
            break
    (OUT / "A_cross_81.md").write_text("\n".join(parts), encoding="utf-8")
    print("hits", n)


if __name__ == "__main__":
    main()

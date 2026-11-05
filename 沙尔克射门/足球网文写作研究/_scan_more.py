# -*- coding: utf-8 -*-
"""Find cross / counter windows in 国足开除, and dump outline-cited chapters from B/D/E."""
import json
from pathlib import Path

ROOT = Path(r"c:\Users\xiaol\Desktop\小说\沙尔克射门")
CRAFT = ROOT / "参考模块数据库" / "chapters_craft"
OUT = ROOT / "足球网文写作研究" / "_extracts"
SRC_A = ROOT / "参考文章" / "足球：国足开除，转身捧起欧洲杯.txt"
SRC_B = ROOT / "参考文章" / "开局点满球王属性，梅西惊呆了.txt"  # WF B = craft C
SRC_D = ROOT / "参考文章" / "天才中场，我入西班牙带飞世界杯.txt"  # craft G
SRC_E = ROOT / "参考文章" / "足球球盲太子开局梭哈长传.txt"


def hits(lines, start, end, keys, radius=5, limit=2):
    body = [(i + 1, lines[i].strip()) for i in range(start - 1, min(end, len(lines)))]
    found = []
    for idx, (ln, t) in enumerate(body):
        if any(k in t for k in keys) and len(t) > 6:
            lo, hi = max(0, idx - radius), min(len(body), idx + radius + 1)
            found.append([(body[j][0], body[j][1]) for j in range(lo, hi) if body[j][1]])
            if len(found) >= limit:
                break
    return found


def scan_book(label, lines, craft_dir, chapters, keys):
    parts = [f"# {label}"]
    n_hit = 0
    for n in chapters:
        p = CRAFT / craft_dir / f"Ch{n:03d}.json"
        if not p.exists():
            continue
        data = json.loads(p.read_text(encoding="utf-8"))
        start, end = int(data["start_line"]), int(data["end_line"])
        hs = hits(lines, start, end, keys)
        if not hs:
            continue
        n_hit += 1
        parts.append(f"\n## Ch{n} {data.get('title')} L{start}-L{end}")
        for h in hs:
            parts.append("---")
            for ln, t in h:
                parts.append(f"L{ln} {t[:140]}")
    (OUT / label).write_text("\n".join(parts), encoding="utf-8")
    print(label, "chapters_with_hits", n_hit)


def main():
    a = SRC_A.read_text(encoding="utf-8").splitlines()
    # spread chapters, search 传中 / 反击
    scan_book("A_cross.md", a, "A", list(range(1, 81, 2)), ("传中", "下底", "反击", "斜塞"))
    b = SRC_B.read_text(encoding="utf-8").splitlines()
    scan_book("B_cited.md", b, "C", [107, 120, 132, 154, 155, 156, 180, 186, 188], ("发布会", "防", "密集", "合同", "年轻人"))
    d = SRC_D.read_text(encoding="utf-8").splitlines()
    scan_book("D_cited.md", d, "G", [148, 159, 160, 169, 187, 200], ("训练", "代言", "合同", "生活", "冲突"))
    e = SRC_E.read_text(encoding="utf-8").splitlines()
    scan_book("E_cited.md", e, "E", [54, 55, 60, 64, 70, 71, 75, 77, 83], ("挖", "逼抢", "软", "报纸", "早饭", "泥", "动图", "教练"))


if __name__ == "__main__":
    main()

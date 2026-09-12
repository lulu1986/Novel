# -*- coding: utf-8 -*-
import json
from pathlib import Path

root = Path(r"c:\Users\xiaol\Desktop\小说\阿森纳国足射门\参考模块数据库\chapters_craft")
out = Path(r"c:\Users\xiaol\Desktop\小说\阿森纳国足射门\流水线\logs\_tmp_match_span.txt")
lines = []

for book in "ABCDEFG":
    d = root / book
    rows = []
    for f in d.glob("Ch*.json"):
        if f.name.startswith("_"):
            continue
        data = json.loads(f.read_text(encoding="utf-8"))
        ch = data.get("chapter")
        if ch is None or ch > 80:
            continue
        mods = data.get("modules_hit") or []
        m01 = any("M01" in str(m) for m in mods)
        title = (data.get("title") or "").replace("\n", " ").strip()
        func = (data.get("function") or "").replace("\n", " ").strip()
        rows.append((ch, title, m01, func))
    rows.sort()
    lines.append("=" * 80)
    lines.append(f"BOOK {book}  n={len(rows)}")
    for ch, title, m01, func in rows:
        mark = "M" if m01 else "."
        extra = f"  | {func}" if func else ""
        lines.append(f"{ch:3d} {mark} {title}{extra}")
    # consecutive M01 runs
    lines.append("-- M01 consecutive runs --")
    run_start = None
    prev = None
    titles = {ch: t for ch, t, m, _ in rows}
    m01s = {ch: m for ch, t, m, _ in rows}
    chs = [ch for ch, _, _, _ in rows]
    i = 0
    while i < len(chs):
        ch = chs[i]
        if m01s[ch]:
            j = i
            while j + 1 < len(chs) and m01s[chs[j + 1]] and chs[j + 1] == chs[j] + 1:
                j += 1
            a, b = chs[i], chs[j]
            n = b - a + 1
            t0 = titles[a][:20]
            t1 = titles[b][:20]
            lines.append(f"  Ch{a}-{b} = {n}ch  ({t0} ... {t1})")
            i = j + 1
        else:
            i += 1

out.write_text("\n".join(lines), encoding="utf-8")
print("wrote", out, "lines", len(lines))

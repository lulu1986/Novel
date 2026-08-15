# -*- coding: utf-8 -*-
from pathlib import Path

p = Path(r"C:\Users\xiaol\Desktop\小说\高武水浒\正文.txt")
t = p.read_text(encoding="utf-8")

reps = [
    ("— 武力精华 +3.5", "— 武力精华 +1.0"),
    ("武力：88.7", "武力：86.2"),  # will replace both ch93 and ch94
    (
        "【捡尸结算：为首校尉，武力+1.8；差役阵亡四人，精华合并，武力+0.4，本仗合计+2.2。】",
        "【捡尸结算：为首校尉，武力+0.3；差役阵亡四人，精华合并，武力+0.2，本仗合计+0.5。】",
    ),
    ("武力：90.9", "武力：86.7"),  # ch95 and ch96
]

for old, new in reps:
    n = t.count(old)
    if n == 0:
        raise SystemExit(f"missing: {old}")
    t = t.replace(old, new)
    print(old, "->", new, "x", n)

p.write_text(t, encoding="utf-8")
print("done")

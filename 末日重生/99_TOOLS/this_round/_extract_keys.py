# -*- coding: utf-8 -*-
import os, re
path = r"c:\Users\xiaol\Desktop\小说\末日重生\01_REFERENCES\全民公路求生：我的房车无限进化.txt"
raw = open(path, "rb").read()
text = raw.decode("utf-8-sig") if raw.startswith(b"\xef\xbb\xbf") else raw.decode("utf-8")
lines = text.splitlines()
heads = []
for i, line in enumerate(lines, 1):
    m = re.match(r"^第([0-9]+)章", line.strip())
    if m:
        heads.append((int(m.group(1)), i))
spans = {}
for n, (ch, start) in enumerate(heads):
    end = heads[n + 1][1] - 1 if n + 1 < len(heads) else len(lines)
    spans[ch] = (start, end)

keys = ("基因药剂", "体质", "注射", "防御：", "吨位", "获得：")
want = [7, 12, 13, 14, 15, 20, 31, 33, 35, 54, 55, 90, 94, 95]
out = []
for ch in want:
    a, b = spans[ch]
    hits = []
    for ln in range(a, b + 1):
        s = lines[ln - 1]
        if any(k in s for k in keys):
            hits.append(f"{ln}|{s.strip()[:200]}")
    out.append(f"\n## CH{ch} hits {len(hits)}")
    # keep informative lines, cap 25
    shown = 0
    for h in hits:
        if any(k in h for k in ("基因", "体质", "防御：", "吨位", "注射", "获得：")):
            out.append(h)
            shown += 1
            if shown >= 22:
                break
open(r"c:\Users\xiaol\Desktop\小说\末日重生\99_TOOLS\this_round\_extract_b.txt", "w", encoding="utf-8").write("\n".join(out))
print("ok", len(out))

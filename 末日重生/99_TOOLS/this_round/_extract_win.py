# -*- coding: utf-8 -*-
import os
path = r"c:\Users\xiaol\Desktop\小说\末日重生\01_REFERENCES\全民公路求生：我的房车无限进化.txt"
raw = open(path, "rb").read()
text = raw.decode("utf-8-sig") if raw.startswith(b"\xef\xbb\xbf") else raw.decode("utf-8")
lines = text.splitlines()
ranges = [
    (1550, 1680),
    (3337, 3395),
    (3638, 3670),
    (4560, 4655),
    (7608, 7725),
    (11840, 11940),
    (18940, 19020),
    (20140, 20240),
]
out = []
for a, b in ranges:
    out.append(f"\n## {a}-{b}")
    for i in range(a, b + 1):
        s = lines[i - 1].strip()
        if s:
            out.append(f"{i}|{s[:220]}")
open(r"c:\Users\xiaol\Desktop\小说\末日重生\99_TOOLS\this_round\_extract_c.txt", "w", encoding="utf-8").write("\n".join(out))
print("lines", len(out))

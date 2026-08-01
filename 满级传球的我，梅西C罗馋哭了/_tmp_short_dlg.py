# -*- coding: utf-8 -*-
from pathlib import Path
import re

lines = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt").read_text(encoding="utf-8").splitlines()
# start from 别光等球 vicinity ~7511
start = 7505  # 0-index ~7511
print("from", start + 1, "to", len(lines))

# extract quoted dialogue strings that are short
short = []
for i in range(start, len(lines)):
    for m in re.finditer(r'"([^"]+)"', lines[i]):
        q = m.group(1)
        # short: under 18 chars, or telegram-like (no 我/你完整因果, ends abruptly)
        if len(q) <= 18 or (len(q) <= 28 and ("——" in q or q.count("，") == 0 and "。" not in q)):
            # skip pure field shouts that are ok? user said expand - still flag short
            short.append((i + 1, q, lines[i][:140]))

print("SHORT COUNT", len(short))
for ln, q, full in short:
    print(f"L{ln}: [{q}]")
    print(f"    {full}")

# -*- coding: utf-8 -*-
"""Find likely split damage patterns."""
from pathlib import Path
import re

p = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt")
lines = p.read_text(encoding="utf-8").splitlines()
out = []
for i, l in enumerate(lines):
    s = l.strip()
    if not s:
        continue
    bad = False
    reason = ""
    if s.startswith('""') or s == '""' or s.startswith('""他') or s.startswith('""她'):
        bad, reason = True, "empty-quote"
    if re.match(r'^"[^"]{0,3}"$', s) and s != '""':
        pass
    if s.endswith("补了一句。") or s.endswith("接着说。") or s.endswith("抬高嗓门。") or s.endswith("冲场内喊。"):
        # check next nonempty is duplicate speaker+quote
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j < len(lines) and lines[j].strip().startswith(s[:-1]):
            bad, reason = True, "dup-speaker"
    if s in ("。", "，", "：", ":") or s.startswith("。"):
        bad, reason = True, "orphan-punct"
    if bad:
        out.append(f"{i+1}\t{reason}\t{s[:120]}")
print("damage", len(out))
Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\流水线\logs\_damage.txt").write_text("\n".join(out), encoding="utf-8")
for x in out[:40]:
    print(x)

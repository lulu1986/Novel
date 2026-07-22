# -*- coding: utf-8 -*-
"""Split long multi-sentence dialogue into separate quoted paragraphs."""
import re
from pathlib import Path

p = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt")
lines = p.read_text(encoding="utf-8").splitlines()

# Pure dialogue line: starts and ends with quote, possibly with trailing speaker tag after closing quote on same line - skip those
# Pattern A: "aaa。bbb。ccc。"
# Pattern B: "aaa。"他说，"bbb。ccc。"  -- more complex, skip for auto

SENT = re.compile(r"([^。！？]+[。！？])")


def split_pure_dialogue(s):
    s = s.strip()
    if not (s.startswith('"') and s.endswith('"')):
        return None
    inner = s[1:-1]
    # need at least 3 sentence endings
    ends = len(re.findall(r"[。！？]", inner))
    if ends < 3 or len(s) < 100:
        return None
    # don't split if only one long sentence with commas
    if ends < 3:
        return None
    parts = SENT.findall(inner)
    if len(parts) < 3:
        return None
    # Keep as separate quoted lines
    return ['"' + part.strip() + '"' for part in parts if part.strip()]


new_lines = []
changed = 0
for line in lines:
    pieces = split_pure_dialogue(line)
    if pieces and len(pieces) >= 3:
        for i, piece in enumerate(pieces):
            new_lines.append(piece)
            if i < len(pieces) - 1:
                new_lines.append("")
        changed += 1
        continue
    new_lines.append(line)

norm = []
blank = 0
for l in new_lines:
    if l.strip() == "":
        blank += 1
        if blank <= 2:
            norm.append("")
    else:
        blank = 0
        norm.append(l)

text = "\n".join(norm)
if not text.endswith("\n"):
    text += "\n"
p.write_text(text, encoding="utf-8")
print("dialogue splits:", changed)

# -*- coding: utf-8 -*-
"""Safe pass: split narrative paragraphs that already contain multiple sentence endings."""
import re
from pathlib import Path

p = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt")
text = p.read_text(encoding="utf-8")
paras = text.split("\n")

SENT_END = re.compile(r"(?<=[。！？])")


def is_narrative(s):
    s = s.strip()
    if not s:
        return False
    if s.startswith('"') or s.startswith("【") or s.startswith("---"):
        return False
    if s.startswith("完成条件") or s.startswith("奖励预告"):
        return False
    if s.startswith("第") and "章" in s[:12] and len(s) < 30:
        return False
    # attribute lines
    if "→" in s and len(s) < 40:
        return False
    return True


def split_multi_sentence(s):
    """Split a paragraph into one-sentence paragraphs if it has 2+ sentence endings."""
    s = s.strip()
    # Keep dialogue-containing mixed paras careful: if has quotes mid-para, skip auto
    if s.count('"') >= 2:
        return [s]
    parts = [x.strip() for x in SENT_END.split(s) if x.strip()]
    # Re-attach punctuation: split removes? Actually lookbehind keeps delimiter with left
    # With (?<=[。！？]) split, delimiter stays on left piece
    if len(parts) <= 1:
        return [s]
    # Filter empty
    out = []
    for part in parts:
        part = part.strip()
        if part:
            out.append(part)
    return out if len(out) > 1 else [s]


new_lines = []
changed = 0
for line in paras:
    raw = line
    if is_narrative(line) and line.count("，") >= 2 and len(line.strip()) >= 70:
        pieces = split_multi_sentence(line)
        if len(pieces) > 1:
            # insert blank line between for 叶辰 density? User style often has blank between.
            # Existing text sometimes no blank between short paras. Match Cologne fix: blank between.
            for i, piece in enumerate(pieces):
                new_lines.append(piece)
                if i < len(pieces) - 1:
                    new_lines.append("")
            changed += 1
            continue
    new_lines.append(raw)

# normalize: collapse 3+ blank lines to 2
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

out_text = "\n".join(norm)
if not out_text.endswith("\n"):
    out_text += "\n"
p.write_text(out_text, encoding="utf-8")
print("multi-sentence paras split:", changed)

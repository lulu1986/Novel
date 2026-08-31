# -*- coding: utf-8 -*-
"""Split lines that mix narration + quoted speech into separate paragraphs."""
import re
from pathlib import Path

p = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt")
lines = p.read_text(encoding="utf-8").splitlines()

# Find "..." segments and surrounding narration
QUOTE = re.compile(r'"[^"]+"')


def split_mixed(s):
    s = s.strip()
    if s.count('"') < 2:
        return None
    if s.startswith('"') and s.endswith('"') and s.count('"') == 2:
        return None  # pure dialogue
    # Must be reasonably long / dense
    if len(s) < 70 or s.count("，") + s.count("。") < 3:
        return None
    parts = []
    last = 0
    for m in QUOTE.finditer(s):
        before = s[last:m.start()].strip(" ，、；;")
        if before:
            # trim trailing colon-ish
            before = before.rstrip("：:")
            if before and not before.endswith(("。", "！", "？", "…")):
                # keep as is; speaker tags like 温格说 stay with quote preferably
                # If before ends with 说/喊/问/道/补了一句 etc, attach to quote
                if re.search(r"(说|喊|问|道|嚷|提醒|接着说|补了一句|抬高嗓门)[:：]?$", before):
                    parts.append(before + "：" if not before.endswith(("：", ":")) else before)
                    # will merge with quote below - actually append quote to last
                    if parts and not parts[-1].endswith('"'):
                        # store speaker+quote together
                        parts[-1] = parts[-1].rstrip("：:") + "：" + m.group(0) if False else parts[-1]
                    # simpler: one block "speaker：quote" then continue
                    sp = before
                    if not sp.endswith(("：", ":")):
                        sp = sp + "："
                    parts.append(sp + m.group(0))
                    last = m.end()
                    continue
            if before and not before.endswith(("。", "！", "？")):
                before = before + "。"
            parts.append(before)
        parts.append(m.group(0))
        last = m.end()
    after = s[last:].strip(" ，、；;")
    if after:
        if not after.endswith(("。", "！", "？", "…")):
            after = after + "。"
        parts.append(after)
    # clean empties / merge tiny
    out = [x.strip() for x in parts if x and x.strip()]
    if len(out) < 2:
        return None
    return out


new_lines = []
changed = 0
for line in lines:
    pieces = split_mixed(line)
    if pieces:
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
print("mixed splits:", changed)

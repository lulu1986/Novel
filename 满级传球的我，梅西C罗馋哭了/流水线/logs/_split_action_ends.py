# -*- coding: utf-8 -*-
"""Aggressive but guarded: split after completed-action endings before long next clauses."""
import re
from pathlib import Path

p = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt")
lines = p.read_text(encoding="utf-8").splitlines()

# left ends with aspect/result; right starts a new long clause
SPLIT = re.compile(
    r"(?<=[了着完开去来起住死紧响炸静出进回跑喊笑拍挥塞倒推抽蹭滚跳站坐跪趴])，(?=[^，。！？]{10,})"
)


def is_pure_nar(s):
    s = s.strip()
    if not s:
        return False
    if s.startswith('"') or s.startswith("【") or s.startswith("---"):
        return False
    if '"' in s:
        return False
    if s.startswith("完成条件") or s.startswith("奖励"):
        return False
    if s.startswith("第") and "章" in s[:12] and len(s) < 30:
        return False
    if "→" in s and len(s) < 40:
        return False
    return True


def finish(part, is_last):
    part = part.strip()
    if not part:
        return part
    if is_last:
        return part
    if part.endswith(("。", "！", "？", "…", "——", "：", ":")):
        return part
    return part + "。"


new_lines = []
changed = 0
for line in lines:
    s = line.strip()
    if is_pure_nar(line) and s.count("，") >= 3 and len(s) >= 80:
        parts = [x.strip() for x in SPLIT.split(s) if x.strip()]
        # only accept if we actually got multiple and none too tiny
        if len(parts) > 1 and all(len(x) >= 6 for x in parts):
            for i, part in enumerate(parts):
                new_lines.append(finish(part, i == len(parts) - 1))
                if i < len(parts) - 1:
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
print("action-end splits:", changed)

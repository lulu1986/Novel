# -*- coding: utf-8 -*-
"""Fix empty-quote speaker tags: ""X说...，"对话" -> X说...\n\n\"对话\""""
import re
from pathlib import Path

p = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt")
text = p.read_text(encoding="utf-8")

# Pattern: ""speaker tag，"dialogue"
pat = re.compile(r'^""([^"\n]+?)，"([^"\n]+)"\s*$', re.M)

def repl(m):
    speaker = m.group(1).strip()
    dlg = m.group(2).strip()
    # speaker should end with 说/喊/道 etc or keep as narration tag
    if not speaker.endswith(("。", "！", "？")):
        # keep comma-style as period-ended narration
        speaker = speaker + "。"
    return f'{speaker}\n\n"{dlg}"'

new_text, n = pat.subn(repl, text)
print("fixed empty-quote lines:", n)

# Fix Wilshere duplicate
old = (
    '威尔希尔在旁边补了一句。\n\n'
    '威尔希尔在旁边补了一句："红星会贴着抢第一脚，你别因为古迪逊刚进球就想自己往前冲——先倒稳。"'
)
new = (
    '威尔希尔在旁边补了一句：\n\n'
    '"红星会贴着抢第一脚，你别因为古迪逊刚进球就想自己往前冲——先倒稳。"'
)
if old in new_text:
    new_text = new_text.replace(old, new)
    print("fixed wilshere dup")
else:
    # try without blank
    old2 = '威尔希尔在旁边补了一句。\n威尔希尔在旁边补了一句："'
    if old2 in new_text:
        new_text = new_text.replace(
            '威尔希尔在旁边补了一句。\n威尔希尔在旁边补了一句："',
            '威尔希尔在旁边补了一句：\n\n"',
        )
        print("fixed wilshere dup v2")
    else:
        print("wilshere dup not found exact")

# Remove consecutive duplicate identical nonempty lines
lines = new_text.splitlines()
out = []
i = 0
removed_dup = 0
while i < len(lines):
    out.append(lines[i])
    if lines[i].strip():
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j < len(lines) and lines[j].strip() == lines[i].strip() and len(lines[i].strip()) > 8:
            # skip the duplicate and blanks between? keep one blank
            removed_dup += 1
            i = j + 1
            continue
    i += 1
print("removed identical consecutive:", removed_dup)

text2 = "\n".join(out)
if not text2.endswith("\n"):
    text2 += "\n"
p.write_text(text2, encoding="utf-8")

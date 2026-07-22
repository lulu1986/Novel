# -*- coding: utf-8 -*-
"""Split dense narrative clauses before new-subject anchors after commas."""
import re
from pathlib import Path

p = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt")
lines = p.read_text(encoding="utf-8").splitlines()

ANCHORS = (
    "温格|博尔德|詹俊|张路|客队|主场|替补席|摄像区|国内|虎扑|华国讨论|华国论坛|"
    "有人|拉卡泽特|扎卡|厄齐尔|普利斯|迪尼|鲁尼|切赫|法布雷加斯|坎特|阿扎尔|"
    "伊沃比|维尔贝克|穆斯塔菲|科斯切尔尼|默特萨克|吉鲁|沃尔科特|威尔希尔|"
    "法国人|德国人|丽莎|林越|他没|他只|他站|他退|他跑|他擦|他抬|他点|"
    "蓝白|红席|近端|普利斯|瓜迪奥拉|德布劳内|费尔南迪尼奥|斯特林|阿圭罗|"
    "第四官员|混合区|混采区|新闻发布|更衣室|大巴|通道|场边|看台"
)
SPLIT_RE = re.compile(r"，(?=(?:" + ANCHORS + r"))")


def is_nar(s):
    s = s.strip()
    if not s:
        return False
    if s.startswith('"') or s.startswith("【") or s.startswith("---"):
        return False
    if s.startswith("完成条件") or s.startswith("奖励"):
        return False
    if s.startswith("第") and "章" in s[:12] and len(s) < 30:
        return False
    if "→" in s and len(s) < 40:
        return False
    # skip if embeds dialogue mid-line (handle later manually)
    if s.count('"') >= 2:
        return False
    return True


def finish_clause(part, is_last):
    part = part.strip()
    if not part:
        return part
    if is_last:
        return part
    if part.endswith(("。", "！", "？", "…", "——", "：", ":", "；", ";")):
        return part
    if part.endswith('"'):
        return part
    return part + "。"


new_lines = []
changed = 0
for line in lines:
    s = line.strip()
    if is_nar(line) and s.count("，") >= 3 and len(s) >= 85:
        parts = [x.strip() for x in SPLIT_RE.split(s) if x.strip()]
        if len(parts) > 1:
            for i, part in enumerate(parts):
                piece = finish_clause(part, i == len(parts) - 1)
                new_lines.append(piece)
                if i < len(parts) - 1:
                    new_lines.append("")
            changed += 1
            continue
    new_lines.append(line)

# collapse excessive blanks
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
print("narrative clause splits:", changed)

# -*- coding: utf-8 -*-
"""Remove truncated pre-quote duplicates left by mixed splitter."""
from pathlib import Path

p = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt")
lines = p.read_text(encoding="utf-8").splitlines()

def nonempty_indices(ls):
    return [i for i, x in enumerate(ls) if x.strip()]

removed = 0
i = 0
out = []
while i < len(lines):
    cur = lines[i]
    # look ahead to next nonempty
    j = i + 1
    while j < len(lines) and not lines[j].strip():
        j += 1
    if j < len(lines):
        nxt = lines[j]
        cs = cur.rstrip()
        ns = nxt.strip()
        # Case: truncated ends with 喊：/说：/道：/提醒： and next starts with same text + quote
        for marker in ("喊：", "说：", "道：", "嚷：", "问：", "抬高嗓门："):
            if cs.endswith(marker) and ns.startswith(cs) and '"' in ns:
                # skip cur and following blanks until nxt
                removed += 1
                i = j
                break
        else:
            # Case: cur is prefix of nxt without last quote chunk - cur almost equal ns without trailing dialogue
            if (
                len(cs) >= 40
                and ns.startswith(cs.rstrip("：:，,"))
                and len(ns) > len(cs) + 5
                and '"' in ns
                and '"' not in cs
            ):
                removed += 1
                i = j
                continue
            out.append(cur)
            i += 1
            continue
        continue
    out.append(cur)
    i += 1

# fix known broken truncation "他这种。"
text = "\n".join(out)
old_broken = "不是完全没触球，是每次上去都像个背景板：视野其实不差，中场调度也还过得去，可射门软，盘带一般，身体对抗更谈不上硬，突破撕不开防线。青年队不缺詹姆斯那种能冲能传的边路，不缺加拉格尔那种能跑能抢的中场，他这种。"
# may already be broken across lines - search
if "他这种。" in text and "会传球但不会自己解决问题" not in text.split("他这种。")[0][-200:]:
    # find and replace nearby
    pass

# Direct replace if exact broken line exists
fixed_para = (
    "不是完全没触球，是每次上去都像个背景板。\n\n"
    "视野其实不差，中场调度也还过得去。\n\n"
    "可射门软，盘带一般，身体对抗更谈不上硬，突破撕不开防线。\n\n"
    "青年队不缺詹姆斯那种能冲能传的边路，也不缺加拉格尔那种能跑能抢的中场。\n\n"
    "他这种\"会传球但不会自己解决问题\"的类型，最容易被放在替补名单末尾。"
)
if old_broken in text:
    text = text.replace(old_broken, fixed_para)
    print("fixed ch1 broken para")
else:
    print("ch1 broken pattern not exact; will grep")

if not text.endswith("\n"):
    text += "\n"
p.write_text(text, encoding="utf-8")
print("removed truncated dups:", removed)

# -*- coding: utf-8 -*-
from pathlib import Path
import re

text = Path("正文.txt").read_text(encoding="utf-8")
out = []

def add(s=""):
    out.append(s)

add("## 腿酸相关统计")
keys = [
    "腿还酸不酸",
    "酸不酸",
    "腿还酸",
    "腿上的酸意",
    "后知后觉地冒出来",
    "后知后觉冒上来",
    "腿还好吗",
    "小腿是不是还有点酸",
    "腿还酸就先拉伸",
    "腿酸就歇着",
    "有一点酸，还能走",
    "有一点酸，不过还能跑",
    "酸，还能走",
    "别站太久",
]
for k in keys:
    add(f"- `{k}`: {text.count(k)}")

add()
add("## 关心腿酸的对白（按行号）")
# find quoted lines containing care patterns
care = re.compile(
    r'["「][^"」]{0,80}(?:腿还酸不酸|酸不酸|腿还好吗|小腿是不是还有点酸|腿还酸就先拉伸|腿酸就歇着)[^"」]{0,80}["」]'
)
for m in care.finditer(text):
    lineno = text[: m.start()].count("\n") + 1
    # speaker: look back 8 non-empty lines
    lines = text[: m.start()].splitlines()
    speaker = "?"
    for prev in reversed(lines[-12:]):
        p = prev.strip()
        if not p:
            continue
        if p.startswith('"') or p.startswith("「"):
            continue
        if len(p) < 40 and ("说" in p or "问" in p or "皱" in p or "拖" in p or "递" in p or "招手" in p or "只喊" in p or "声音" in p):
            speaker = p
            break
        if re.match(r".{1,12}(说|问|喊)[：:]$", p) or p.endswith("：") or p.endswith(":"):
            speaker = p
            break
    add(f"- L{lineno} | 上文：{speaker}")
    add(f"  {m.group(0)}")
    add()

add("## 叙述层「酸意／后知后觉」句")
narr = re.compile(r"[^。\n]{0,20}(?:腿上的酸意|小腿的酸意|腿还酸着|腿还酸)[^。\n]{0,40}")
seen = set()
for m in narr.finditer(text):
    s = m.group(0).strip()
    if s in seen:
        continue
    seen.add(s)
    lineno = text[: m.start()].count("\n") + 1
    add(f"- L{lineno}: {s}")

Path("流水线/logs/_leg_sore_stats.md").write_text("\n".join(out), encoding="utf-8")
print("wrote", len(out), "lines")

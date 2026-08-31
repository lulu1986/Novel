# -*- coding: utf-8 -*-
from pathlib import Path
import re

p = Path(__file__).resolve().parents[2] / "正文.txt"
t = p.read_text(encoding="utf-8")

# 1) HTML quote dump from platform export
t = t.replace("&#34;", '"')
t = t.replace("&quot;", '"')
t = t.replace("&#39;", "'")

# 2) Renumber duplicate 16-18, then shift 19-44 -> 22-47
# Work from the END of published arabic titles so replacements don't collide.
arabic = list(re.finditer(r"^第(\d+)章( .+)$", t, re.M))
# find second 16 (足协水军)
dup16 = [m for m in arabic if m.group(1) == "16"]
dup17 = [m for m in arabic if m.group(1) == "17"]
dup18 = [m for m in arabic if m.group(1) == "18"]
assert len(dup16) == 2 and len(dup17) == 2 and len(dup18) == 2, (len(dup16), len(dup17), len(dup18))

# After second 18, titles 19-44 should become 22-47 (+3)
# Do 44->47 down to 19->22 first, then second 18->21, 17->20, 16->19
replacements = []
for m in arabic:
    n = int(m.group(1))
    title_rest = m.group(2)
    start = m.start()
    # only published block before 第四十四章
    if start >= t.find("第四十四章"):
        continue
    if n >= 19:
        replacements.append((start, n, n + 3, title_rest, m.group(0)))

# second set 16/17/18 (later starts)
replacements.append((dup18[1].start(), 18, 21, dup18[1].group(2), dup18[1].group(0)))
replacements.append((dup17[1].start(), 17, 20, dup17[1].group(2), dup17[1].group(0)))
replacements.append((dup16[1].start(), 16, 19, dup16[1].group(2), dup16[1].group(0)))

# apply from high start to low
replacements.sort(key=lambda x: -x[0])
for start, old, new, rest, full in replacements:
    t = t[:start] + f"第{new}章{rest}" + t[start + len(full) :]

# 3) Unpublished Chinese numerals 第四十四章 onwards -> +4 so no clash with new 第44-47
cn_map = {
    "第四十四章": "第四十八章",
    "第四十五章": "第四十九章",
    "第四十六章": "第五十章",
    "第四十七章": "第五十一章",
    "第四十八章": "第五十二章",
    "第四十九章": "第五十三章",
    "第五十章": "第五十四章",
    "第五十一章": "第五十五章",
    "第五十二章": "第五十六章",
    "第五十三章": "第五十七章",
    "第五十四章": "第五十八章",
    "第五十五章": "第五十九章",
    "第五十六章": "第六十章",
    "第五十七章": "第六十一章",
    "第五十八章": "第六十二章",
    "第五十九章": "第六十三章",
    "第六十章": "第六十四章",
    "第六十一章": "第六十五章",
    "第六十二章": "第六十六章",
    "第六十三章": "第六十七章",
    "第六十四章": "第六十八章",
    "第六十五章": "第六十九章",
    "第六十六章": "第七十章",
    "第六十七章": "第七十一章",
    "第六十八章": "第七十二章",
    "第六十九章": "第七十三章",
    "第七十章": "第七十四章",
    "第七十一章": "第七十五章",
    "第七十二章": "第七十六章",
    "第七十三章": "第七十七章",
    "第七十四章": "第七十八章",
    "第七十五章": "第七十九章",
    "第七十六章": "第八十章",
    "第七十七章": "第八十一章",
    "第七十八章": "第八十二章",
    "第七十九章": "第八十三章",
    "第八十章": "第八十四章",
    "第八十一章": "第八十五章",
}
# apply from 八十一 down to 四十四 to avoid double-shift
for old in sorted(cn_map.keys(), key=lambda s: -len(s)):
    pass
# numeric order: 81 -> 85 first
order = [
    "第八十一章",
    "第八十章",
    "第七十九章",
    "第七十八章",
    "第七十七章",
    "第七十六章",
    "第七十五章",
    "第七十四章",
    "第七十三章",
    "第七十二章",
    "第七十一章",
    "第七十章",
    "第六十九章",
    "第六十八章",
    "第六十七章",
    "第六十六章",
    "第六十五章",
    "第六十四章",
    "第六十三章",
    "第六十二章",
    "第六十一章",
    "第六十章",
    "第五十九章",
    "第五十八章",
    "第五十七章",
    "第五十六章",
    "第五十五章",
    "第五十四章",
    "第五十三章",
    "第五十二章",
    "第五十一章",
    "第五十章",
    "第四十九章",
    "第四十八章",
    "第四十七章",
    "第四十六章",
    "第四十五章",
    "第四十四章",
]
# Only shift titles that appear AFTER the last arabic 第47章 角球助攻
cut = t.find("第四十四章")
# after arabic renumber, unpublished still starts with 第四十四章
cut = t.find("第四十四章　盯着第一")
if cut < 0:
    cut = t.find("第四十四章")
head, tail = t[:cut], t[cut:]
for old in order:
    tail = tail.replace(old, cn_map[old])
t = head + tail

p.write_text(t, encoding="utf-8")
print("quotes fixed, renumbered, unpublished +4")
print("still html", t.count("&#34;"))
print("titles sample:")
for m in list(re.finditer(r"^第\d+章 .+$", t, re.M))[-8:]:
    print(" ", m.group())
print("unpub first:", re.search(r"^第.+章.+$", t[cut:], re.M).group() if cut >= 0 else "none")

# -*- coding: utf-8 -*-
"""Round 3 polish: split mid-line attribution; minor short expands."""
from pathlib import Path

p = Path(r"C:\Users\xiaol\Desktop\小说\高武水浒\正文.txt")
t = p.read_text(encoding="utf-8")

# Only touch within ch94-96
a = t.find("# 第九十四章")
if a < 0:
    raise SystemExit("no ch94")
head, body = t[:a], t[a:]

reps = [
    (
        '"你跟花荣两个留下，带着剩下的人守住这片营地，盯紧曾家有没有异动。"萧烈道，"梁山那边一有信儿，你们先接着。我这边最多五六日就能赶回来。"',
        '萧烈道：\n\n"你跟花荣两个留下，带着剩下的人守住这片营地，盯紧曾家有没有异动。"\n\n"梁山那边一有信儿，你们先接着。我这边最多五六日就能赶回来。"',
    ),
    (
        '"大哥打算怎么办？"',
        '"大哥，这王教头的事，咱们接下来打算怎么办？"',
    ),
    (
        '一个喽啰舀起一勺，先给最重的几个伤兵送去，嘴里念叨着"趁热喝，凉了腥"。',
        '一个喽啰舀起一勺，先给最重的几个伤兵送去，嘴里念叨着趁热喝，凉了腥。',
    ),
    # split more mid attributions in 94-96 if any
]

missing = []
for old, new in reps:
    if old not in body:
        missing.append(old[:40])
    else:
        body = body.replace(old, new, 1)

# check remaining —— in body
dash_n = body.count("——")
print("dashes left in 94+", dash_n)

p.write_text(head + body, encoding="utf-8")
print("done missing", missing)

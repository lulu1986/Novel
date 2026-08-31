# -*- coding: utf-8 -*-
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
text = (ROOT / "正文.txt").read_text(encoding="utf-8")

titles = {
    47: "第四十七章",
    48: "第四十八章",
    49: "第四十九章",
    50: "第五十章",
    51: "第五十一章",
    52: "第五十二章",
    53: "第五十三章",
    54: "第五十四章",
    55: "第五十五章",
    56: "第五十六章",
}
pos = {n: text.index(t) for n, t in titles.items()}

checks = [
    (r"骂了一.?句|喊了一.?声|说了句|大意是", "转述对白"),
    (r'"知道了', "知道了"),
    (r"一分带走|明天恢复|草皮上认|话留给场上", "口号"),
    (r"平板|热图|U盘|你拿去看", "交片机"),
    (r"法国人", "法国人"),
    (r"飞吻|欠揍", "飞吻欠揍"),
    (r"有人说", "有人说"),
    (r"把手机扣|阶段目标还|窗外.{0,8}很静", "章末焊"),
    (r"请吃饭的账|又多记一笔", "请客账"),
    (r"少留你被夸|表情素材", "表情素材"),
    (r"没接梗", "没接梗"),
    (r"缝都不给|不给你缝|找不到缝", "战术缝"),
    (r"丽莎", "丽莎出现"),
]

out: list[str] = ["# Ch47-56 review hits", ""]
for n in range(47, 57):
    start = pos[n]
    end = pos[n + 1] if n < 56 else len(text)
    chunk = text[start:end]
    cjk = len(re.findall(r"[\u4e00-\u9fff]", chunk))
    out.append(f"## Ch{n} cjk={cjk}")
    for p, name in checks:
        ms = list(re.finditer(p, chunk))
        if not ms:
            continue
        out.append(f"### {name} x{len(ms)}")
        for m in ms[:8]:
            abspos = start + m.start()
            line = text.count("\n", 0, abspos) + 1
            a = max(0, m.start() - 40)
            b = min(len(chunk), m.end() + 50)
            snip = chunk[a:b].replace("\n", " | ")
            out.append(f"- L{line}: {snip}")
    out.append("")

report = ROOT / "流水线" / "logs" / "ch47_56_hits.md"
report.write_text("\n".join(out), encoding="utf-8")
print(f"wrote {report}")
for line in out:
    if line.startswith("#"):
        print(line)

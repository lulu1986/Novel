# -*- coding: utf-8 -*-
import re
from pathlib import Path
from collections import defaultdict

text = Path("正文.txt").read_text(encoding="utf-8")
parts = re.split(r"(?=第[零一二三四五六七八九十百]+章)", text)

patterns = {
    "sms_leg_stretch": r"腿.*(?:酸|好吗|拉伸)|先拉伸|别.*加练.*天黑",
    "clip_edit": r"剪了|剪辑|怎样.*还行|得意邀夸|U盘|你拿去看|共享盘|录像室|平板",
    "dinner": r"请我吃饭|法国馆|约.*饭|定日子|吃饭|功能饮料.*请",
    "tactical_teach": r"前门柱|后门柱|热图|空当口诀|战术.*教",
    "post_match_sms": r"赛后|大巴.*手机|更衣.*手机.*丽莎",
    "camera_wave": r"摄像区|机位|镜头",
    "heart_worry": r"你都瘦了|脸都瘦了|累坏|别熬",
}

print("=== 含丽莎/短信关键词的章 ===")
for p in parts:
    m = re.match(r"(第[^\n]+章[^\n]*)", p)
    if not m:
        continue
    title = m.group(1)
    if "丽莎" not in p and "短信" not in p and "手机" not in p:
        continue
    hits = {k: len(re.findall(v, p)) for k, v in patterns.items() if re.search(v, p)}
    lisa = p.count("丽莎")
    if lisa == 0 and not hits:
        continue
    flags = [k for k, v in hits.items() if v > 0]
    print(f"{title[:20]:20s} 丽莎×{lisa}  {', '.join(flags) if flags else '-'}")

print("\n=== 疑似重复链（全文） ===")
chains = [
    ("赛后短信三件套(剪+腿+拉伸)", r"剪了.*(?:腿|拉伸)|腿.*拉伸.*剪"),
    ("怎样.*还行吧", r"怎样.*还行"),
    ("定日子/法国馆约饭", r"法国馆|定日子|请我吃饭"),
    ("U盘+战术片", r"U盘|黑色小U盘"),
    ("章末手机震+丽莎字", r"手机.*震.*丽莎|丽莎.*字"),
]
for name, pat in chains:
    n = len(re.findall(pat, text, re.S))
    print(f"{name}: {n}处")

# consecutive chapter same function
print("\n=== 近邻章 Lisa 功能（Ch30+） ===")
chapters = []
for p in parts:
    m = re.match(r"(第[^\n]+章[^\n]*)", p)
    if not m:
        continue
    title = m.group(1)
    num = re.search(r"第(\d+)章", title)
    if not num:
        continue
    n = int(num.group(1))
    if n < 30:
        continue
    funcs = []
    if re.search(patterns["sms_leg_stretch"], p):
        funcs.append("腿/拉伸")
    if re.search(patterns["clip_edit"], p):
        funcs.append("剪辑")
    if re.search(patterns["dinner"], p):
        funcs.append("约饭")
    if re.search(patterns["heart_worry"], p):
        funcs.append("心疼")
    if "丽莎" in p:
        chapters.append((n, title[:12], funcs))

for n, t, f in chapters:
    print(f"Ch{n:2d} {t} → {f or ['露面无功能标签']}")

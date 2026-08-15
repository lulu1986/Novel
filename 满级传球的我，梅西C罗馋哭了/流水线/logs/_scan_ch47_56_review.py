# -*- coding: utf-8 -*-
"""Ch47-56 三遍审查辅助扫描"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
text = (ROOT / "正文.txt").read_text(encoding="utf-8")

CN = {
    "零": 0,
    "〇": 0,
    "一": 1,
    "二": 2,
    "三": 3,
    "四": 4,
    "五": 5,
    "六": 6,
    "七": 7,
    "八": 8,
    "九": 9,
    "十": 10,
}


def cn2n(s: str) -> int:
    if s.isdigit():
        return int(s)
    if s.startswith("十"):
        if len(s) == 1:
            return 10
        return 10 + CN.get(s[1], 0)
    if "十" in s:
        a, b = s.split("十")
        return CN[a] * 10 + (CN[b] if b else 0)
    return CN.get(s, -1)


pat = re.compile(r"^第([四五六七八九十百零〇0-9]+)章[^\n]*", re.M)
ms = list(pat.finditer(text))
print("=== all chapter markers near 47-56 ===")
for m in ms:
    n = cn2n(m.group(1))
    if 45 <= n <= 58:
        print(f"  Ch{n}: {m.group(0)!r} @ {m.start()}")

chapters: dict[int, str] = {}
for i, m in enumerate(ms):
    n = cn2n(m.group(1))
    if 47 <= n <= 56:
        end = ms[i + 1].start() if i + 1 < len(ms) else len(text)
        chapters[n] = text[m.start() : end]

print("\n=== lengths ===")
for n in sorted(chapters):
    chunk = chapters[n]
    cjk = len(re.findall(r"[\u4e00-\u9fff]", chunk))
    print(f"Ch{n}: cjk={cjk}")

patterns = [
    (r"骂了一.?句|喊了一.?声|说了句|大意是", "转述对白"),
    (r'"行[。！]?"|"够了[。！]?"|"漂亮[。！]?"|"进了[。！]?"|"知道了[。！]?"', "电报短句"),
    (r"一分带走|明天恢复|草皮上认|话留给场上|真假怎样", "口号盖章"),
    (r"弱足真的|对抗抬上去|心理作用还是", "属性游戏腔"),
    (r"留场磨|磨日子|混着磨|接着磨|再磨一遍", "加练磨"),
    (r"法国人", "法国人代称"),
    (r"飞吻|欠揍", "飞吻欠揍"),
    (r"名片", "名片"),
    (r"酸一点|别装忘|记下了|饭约落下|吵不进来|不是给你上课", "暧昧电报"),
    (r"平板|热图|U盘|你拿去看", "交片机嫌疑"),
    (r"有人说", "论坛有人说"),
    (r"不给你缝|找不到缝|转身的缝", "战术缝"),
    (r"腿掏空|别练傻了|不定谁开|出线资格写得很死", "禁写短语"),
    (r"风有点硬|风硬|嗓门却硬", "压缩怪短句"),
    (r"下巴那股劲|散掉的下巴", "下巴劲"),
    (r"一楼[：:]|二楼[：:]|三楼[：:]", "论坛楼层"),
    (r"请吃饭的账|又多记一笔|功能饮料砸", "请客记账"),
    (r"少留你被夸|表情素材不许留", "剪辑表情"),
    (r"没接梗", "没接梗"),
    (r"红席|嗓门一点都不软|气氛还轻|场面就闷", "压缩怪句2"),
    (r"窗外.{0,12}很静|把手机扣|阶段目标", "章末焊死组合嫌疑"),
]

print("\n=== pattern hits ===")
for n in sorted(chapters):
    chunk = chapters[n]
    hits = []
    for p, name in patterns:
        for m in re.finditer(p, chunk):
            a = max(0, m.start() - 24)
            b = min(len(chunk), m.end() + 24)
            snip = chunk[a:b].replace("\n", "／")
            hits.append(f"  [{name}] ...{snip}...")
    if hits:
        print(f"=== Ch{n} ({len(hits)} hits) ===")
        for h in hits[:40]:
            print(h)
    else:
        print(f"=== Ch{n}: clean ===")

# Lisa presence
print("\n=== Lisa / 女友 场面 ===")
for n in sorted(chapters):
    chunk = chapters[n]
    if re.search(r"丽莎|女友", chunk):
        cnt = len(re.findall(r"丽莎", chunk))
        print(f"Ch{n}: 丽莎×{cnt}")
    else:
        print(f"Ch{n}: 无丽莎")

# dense comma-serialized actions: sentence with 3+ commas and verbs
print("\n=== dense candidates (heuristic) ===")
verbish = re.compile(r"[了着过]$|[跑走站看喊拍捂握甩扔接传]")
for n in sorted(chapters):
    chunk = chapters[n]
    dens = []
    for para in chunk.split("\n"):
        para = para.strip()
        if not para or para.startswith("第") and "章" in para[:6]:
            continue
        commas = para.count("，") + para.count(",")
        if commas >= 3 and len(para) > 40:
            dens.append(para[:100])
    if dens:
        print(f"Ch{n}: {len(dens)} dense paras")
        for d in dens[:5]:
            print(f"  - {d}")

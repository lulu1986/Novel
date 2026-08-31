# -*- coding: utf-8 -*-
"""Pass1: sentence-level repeat scan from line 5200 to EOF."""
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BODY = ROOT.parent / "正文.txt"
OUT = ROOT / "审查_5200起_第1遍.md"

# clusters that must rotate
CLUSTERS = {
    "LISA_LOOK_LECTURE": [
        "冲我抬",
        "朝摄像区",
        "机位旁",
        "点一下头就行",
        "点完就去盯球",
        "然后就去盯球",
        "眼里只能有球",
        "别老惦记",
        "连一眼都不给",
        "球一开出去",
        "进场要是连一眼",
        "别找我，我找你",
        "朝机位挥一下",
    ],
    "LEG_SORE": [
        "腿酸",
        "酸不酸",
        "小腿还酸",
        "肩膀还酸",
        "隐隐发酸",
        "酸意",
        "谁腿酸",
    ],
    "REC_COMPRESS": ["压缩腿套"],
    "REC_TAPE": ["肌贴"],
    "REC_BANANA": ["香蕉"],
    "REC_ELEC": ["电解质"],
    "REC_PROTEIN": ["蛋白粉"],
    "REC_TOWEL": ["湿毛巾"],
    "TALK_DRINK": ["功能饮料"],
    "TALK_IRON": ["铁桶"],
    "APT_END": ["公寓灯只留一盏", "回公寓时走廊很静", "刷完卡进房间"],
}


def cn_chapter(line_no, headers):
    ch = 0
    for ln, num in headers:
        if ln <= line_no:
            ch = num
        else:
            break
    return ch


def cn2int(s):
    CN = {"零": 0, "一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}
    s = s.strip()
    if s.isdigit():
        return int(s)
    if s == "十":
        return 10
    if s.startswith("十"):
        return 10 + CN.get(s[1:], 0)
    if "十" in s:
        a, b = s.split("十", 1)
        return CN[a] * 10 + (CN.get(b, 0) if b else 0)
    return CN.get(s, 0)


def main():
    lines = BODY.read_text(encoding="utf-8").splitlines()
    hdr = re.compile(r"^第([一二三四五六七八九十百零〇\d]+)章")
    headers = []
    for i, l in enumerate(lines, 1):
        m = hdr.match(l.strip())
        if m and len(l.strip()) < 60:
            headers.append((i, cn2int(m.group(1))))

    hits = defaultdict(list)  # cluster -> [(ch, line, text)]
    for i in range(5200, len(lines) + 1):
        text = lines[i - 1].strip()
        if not text or text.startswith("---") or text.startswith("第") and "章" in text[:6]:
            continue
        ch = cn_chapter(i, headers)
        for cluster, phrases in CLUSTERS.items():
            for p in phrases:
                if p in text:
                    hits[cluster].append((ch, i, p, text[:120]))
                    break

    md = ["# 审查第1遍：5200行→文末 复读簇", ""]
    for cluster, rows in sorted(hits.items(), key=lambda x: -len(x[1])):
        md.append(f"## {cluster} ×{len(rows)}")
        for ch, ln, p, t in rows:
            md.append(f"- Ch{ch} L{ln} `{p}`：{t}")
        md.append("")
    OUT.write_text("\n".join(md), encoding="utf-8")
    print("wrote", OUT)
    for c, rows in sorted(hits.items(), key=lambda x: -len(x[1])):
        print(c, len(rows), "chs", sorted({r[0] for r in rows}))


if __name__ == "__main__":
    main()

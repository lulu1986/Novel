# -*- coding: utf-8 -*-
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
text = (ROOT / "正文.txt").read_text(encoding="utf-8")
parts = re.split(r"(?=第[零一二三四五六七八九十百千\d]+章)", text)
CN = {"零": 0, "一": 1, "二": 2, "两": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9, "十": 10}


def chap_num(title: str) -> int:
    m = re.match(r"第([一二三四五六七八九十百零两\d]+)章", title)
    if not m:
        return -1
    s = m.group(1)
    if s.isdigit():
        return int(s)
    if s.startswith("五十"):
        return 50 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("四十"):
        return 40 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    return CN.get(s, -1)


for p in parts:
    m = re.match(r"(第[^\n]+章)", p)
    if not m:
        continue
    n = chap_num(m.group(1))
    if n < 40 or n > 59:
        continue
    body = p[len(m.group(1)) :]
    cjk = len(re.findall(r"[\u4e00-\u9fff]", body))
    flag = " LOW" if cjk < 1200 else ""
    print(f"Ch{n}: {cjk}{flag} | {m.group(1).strip()}")

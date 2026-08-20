# -*- coding: utf-8 -*-
"""近章禁写扫描。备 Claude md 前必跑；贴回后也可跑。

  py -3 流水线/scan_ban_list.py --from-ch 105 --to-ch 109
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT = ROOT / "正文.txt"
BAN_FILE = ROOT / "流水线" / "禁写词表.txt"
OUT = ROOT / "流水线" / "logs" / "ban_scan_latest.md"

CN = {"零": 0, "〇": 0, "一": 1, "二": 2, "两": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}


def cn_to_int(s: str) -> int:
    s = s.strip()
    if s.isdigit():
        return int(s)
    if s == "十":
        return 10
    n = 0
    if "百" in s:
        left, _, rest = s.partition("百")
        n += (CN.get(left, 1) if left else 1) * 100
        s = rest
        if s.startswith("零"):
            s = s[1:]
    if s.startswith("十"):
        n += 10
        s = s[1:]
        n += CN.get(s, 0)
        return n
    if "十" in s:
        a, _, b = s.partition("十")
        n += CN.get(a, 0) * 10
        n += CN.get(b, 0)
        return n
    return n + CN.get(s, 0)


def split_chaps(text: str) -> list[tuple[int, str, str]]:
    pat = re.compile(r"^#?\s*(第([一二三四五六七八九十百零〇两\d]+)章[^\n]*)", re.M)
    hits = list(pat.finditer(text))
    out = []
    for i, m in enumerate(hits):
        num = cn_to_int(m.group(2))
        end = hits[i + 1].start() if i + 1 < len(hits) else len(text)
        out.append((num, m.group(1).strip(), text[m.start() : end]))
    return out


def load_bans():
    rows = []
    for line in BAN_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("|", 2)
        if len(parts) < 2:
            continue
        cat, pat = parts[0], parts[1]
        note = parts[2] if len(parts) > 2 else ""
        rows.append((cat, re.compile(pat), note))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-ch", type=int, required=True)
    ap.add_argument("--to-ch", type=int, required=True)
    args = ap.parse_args()
    text = TEXT.read_text(encoding="utf-8")
    bans = load_bans()
    lines = ["# 禁写扫描", "", f"范围：第{args.from_ch}–{args.to_ch}章", ""]
    hits = 0
    for num, title, body in split_chaps(text):
        if num < args.from_ch or num > args.to_ch:
            continue
        lines.append(f"## {title}")
        found = False
        for cat, rx, note in bans:
            for m in rx.finditer(body):
                snippet = m.group(0).replace("\n", " ")[:80]
                lines.append(f"- [{cat}] `{snippet}` — {note}")
                hits += 1
                found = True
        if not found:
            lines.append("- （无命中）")
        lines.append("")
    lines.append(f"合计命中 {hits}。备料：把近章真命中写进 Claude md「禁写反例」，误伤可丢。")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(OUT)
    print("hits", hits)


if __name__ == "__main__":
    main()

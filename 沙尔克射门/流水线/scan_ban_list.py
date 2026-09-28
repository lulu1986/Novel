# -*- coding: utf-8 -*-
"""轮0：禁写词 / 听不懂焊句 机器扫描。

用法：
  py -3 流水线/scan_ban_list.py
  py -3 流水线/scan_ban_list.py --from-ch 40 --to-ch 49
  py -3 流水线/scan_ban_list.py --diff-only   # 只报命中（退出码1=有命中）

任何改正文后必须跑；命中必须改正文至退出码0，才能进轮1～5。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT = ROOT / "正文.txt"
OUT = ROOT / "流水线" / "logs" / "ban_scan_latest.md"
BAN_FILE = ROOT / "流水线" / "禁写词表.txt"

CN = {
    "零": 0, "〇": 0, "一": 1, "二": 2, "两": 2, "三": 3, "四": 4,
    "五": 5, "六": 6, "七": 7, "八": 8, "九": 9, "十": 10,
}


def chap_num(title: str) -> int:
    m = re.match(r"第([一二三四五六七八九十百零〇两\d]+)章", title)
    if not m:
        return -1
    s = m.group(1)
    if s.isdigit():
        return int(s)
    if s.startswith("二十"):
        return 20 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("三十"):
        return 30 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("四十"):
        return 40 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("五十"):
        return 50 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("六十"):
        return 60 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("七十"):
        return 70 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("八十"):
        return 80 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("九十"):
        return 90 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("十"):
        return 10 + CN.get(s[1:], 0)
    return CN.get(s, -1)


def load_bans():
    """禁写词表：每行  类别|正则|说明   # 注释忽略；空行忽略"""
    bans = []
    if not BAN_FILE.exists():
        return bans
    for raw in BAN_FILE.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("|", 2)
        if len(parts) < 2:
            continue
        cat, pat = parts[0].strip(), parts[1].strip()
        note = parts[2].strip() if len(parts) > 2 else ""
        bans.append((cat, pat, note))
    return bans


def split_chapters(text: str):
    parts = re.split(r"(?=第[零一二三四五六七八九十百千\d]+章)", text)
    out = []
    for p in parts:
        m = re.match(r"(第[^\n]+章[^\n]*)", p)
        if not m:
            continue
        title = m.group(1).strip()
        n = chap_num(title)
        if n < 0:
            continue
        body = p[len(m.group(1)) :]
        out.append((n, title, body))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-ch", type=int, default=1)
    ap.add_argument("--to-ch", type=int, default=999)
    ap.add_argument("--diff-only", action="store_true")
    args = ap.parse_args()

    text = TEXT.read_text(encoding="utf-8")
    bans = load_bans()
    chapters = split_chapters(text)

    hits = []
    for n, title, body in chapters:
        if n < args.from_ch or n > args.to_ch:
            continue
        # line-ish: split by newlines for reporting
        lines = body.splitlines()
        for cat, pat, note in bans:
            try:
                rx = re.compile(pat)
            except re.error as e:
                print(f"BAD REGEX {pat}: {e}", file=sys.stderr)
                continue
            for i, line in enumerate(lines, 1):
                if not line.strip():
                    continue
                for m in rx.finditer(line):
                    hits.append(
                        {
                            "ch": n,
                            "title": title,
                            "line_in_ch": i,
                            "cat": cat,
                            "pat": pat,
                            "note": note,
                            "match": m.group(0),
                            "ctx": line.strip()[:120],
                        }
                    )

    lines_out = [
        "# 轮0 禁写词扫描",
        "",
        f"范围：Ch{args.from_ch}–{args.to_ch}",
        f"词表：`流水线/禁写词表.txt`（{len(bans)} 条）",
        f"命中：**{len(hits)}**",
        "",
    ]
    if not hits:
        lines_out.append("OK none")
    else:
        lines_out.append("## 命中（必须改正文至 0）")
        lines_out.append("")
        for h in hits:
            lines_out.append(
                f"- **Ch{h['ch']}** [{h['cat']}] `{h['match']}` — {h['note']}"
            )
            lines_out.append(f"  - 上下文：{h['ctx']}")
            lines_out.append(f"  - 模式：`{h['pat']}`")
        lines_out.append("")
        lines_out.append("改完重跑本脚本，退出码须为 0。")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines_out), encoding="utf-8")
    if not args.diff_only:
        print("\n".join(lines_out[:40]))
        if len(hits) > 10:
            print(f"... 共 {len(hits)} 条，全文见 {OUT}")
    else:
        print(f"hits={len(hits)} -> {OUT}")

    sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""
主题复读审查脚本 · 写作前自查 / 审查轮必跑

用法（项目根目录）:
  py -3 参考模块数据库/scan_theme_repeat.py
  py -3 参考模块数据库/scan_theme_repeat.py --from-ch 28 --to-ch 37
  py -3 参考模块数据库/scan_theme_repeat.py --chapter 32

输出:
  参考模块数据库/logs/theme_repeat_latest.md
  （超阈值标 【超标】，写作/审查必须抽稀或换切口）

阈值对标: 主题复读对标_倒稳外号榜交片.md + 聊天话题生长库.md
"""
from __future__ import annotations

import argparse
import re
from collections import defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BODY = ROOT / "正文.txt"
OUT_DIR = Path(__file__).resolve().parent / "logs"
OUT_DIR.mkdir(exist_ok=True)

# 主题 / 句式 → (patterns, 全书软上限建议, 说明)
THEMES = {
    "倒稳口头禅": {
        "pats": [r"倒稳", r"先把球倒", r"把球倒清楚"],
        "soft_max": 12,
        "note": "参考≈0；教练偶说可，禁主角汇报腔连场",
    },
    "主角倒稳汇报腔": {
        "pats": [r"我会先把球倒稳", r"我先把球倒稳", r"我会先把球权", r"我会先把球倒出去"],
        "soft_max": 1,
        "note": "REP-003 永久禁复读；超标必改点头/明白/具体事",
    },
    "外号别看标题流水线": {
        "pats": [
            r"别被发动机",
            r"比看任何标题",
            r"比盯任何标题",
            r"比盯那些.*标题",
            r"外号顶不了",
            r"盯着报纸标题",
        ],
        "soft_max": 2,
        "note": "立号后禁同章多人开会",
    },
    "看台喊乱同句式": {
        "pats": [r"注意力喊乱", r"别跟他们回嘴.*倒稳", r"别跟看台回嘴"],
        "soft_max": 1,
        "note": "REP-009 全书≤1",
    },
    "双核共存主题嘴说": {
        "pats": [r"一起把中场踢", r"共存踢法", r"不抢同一个接球点", r"一起踢顺"],
        "soft_max": 4,
        "note": "立题+验货后禁轮番确认",
    },
    "华国小法验名": {
        "pats": [r"华国小法"],
        "soft_max": 8,
        "note": "早期立号可；中后期论坛验名宜稀",
    },
    "助攻榜主题会": {
        "pats": [r"助攻榜"],
        "soft_max": 15,
        "note": "媒体/一处起哄可；禁跨多章反复开会（立榜章可密）",
    },
    "U盘交片同构": {
        "pats": [r"U盘塞", r"把U盘", r"U盘棱角", r"U盘会带上"],
        "soft_max": 8,
        "note": "交片须轮换平板/热图/短信约",
    },
    "发动机外号": {
        "pats": [r"发动机"],
        "soft_max": 12,
        "note": "立号章可密；其后偶提；章名计入时放宽",
    },
}

CHAP_RE = re.compile(r"^第([一二三四五六七八九十百零〇\d]+)章")


def cn_chap_to_int(s: str) -> int | None:
    if s.isdigit():
        return int(s)
    digits = {"零": 0, "〇": 0, "一": 1, "二": 2, "两": 2, "三": 3, "四": 4,
              "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}
    if s == "十":
        return 10
    if s.startswith("十"):
        return 10 + digits.get(s[1], 0)
    if "十" in s:
        a, b = s.split("十", 1)
        return digits.get(a, 1) * 10 + (digits.get(b, 0) if b else 0)
    if s.startswith("二十"):
        rest = s[2:]
        return 20 + (digits.get(rest, 0) if rest else 0)
    if s.startswith("三十"):
        rest = s[2:]
        return 30 + (digits.get(rest, 0) if rest else 0)
    if len(s) == 1 and s in digits:
        return digits[s]
    # fallback crude
    m = re.search(r"\d+", s)
    return int(m.group()) if m else None


def parse_chapters(lines: list[str]):
    marks = []
    for i, line in enumerate(lines):
        m = CHAP_RE.match(line.strip())
        if m:
            n = cn_chap_to_int(m.group(1))
            marks.append((i, n or 0, line.strip()))
    return marks


def chap_at(marks, idx: int) -> tuple[int, str]:
    cur = (0, "前言")
    for start, n, name in marks:
        if idx >= start:
            cur = (n, name)
        else:
            break
    return cur


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-ch", type=int, default=None)
    ap.add_argument("--to-ch", type=int, default=None)
    ap.add_argument("--chapter", type=int, default=None)
    args = ap.parse_args()

    text = BODY.read_text(encoding="utf-8")
    lines = text.splitlines()
    marks = parse_chapters(lines)

    if args.chapter is not None:
        args.from_ch = args.to_ch = args.chapter

    report = []
    report.append(f"# 主题复读扫描 · {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
    report.append(f"正文行数 {len(lines)} · 章节标记 {len(marks)}\n")
    if args.from_ch or args.to_ch:
        report.append(f"过滤章范围: {args.from_ch or '?'}–{args.to_ch or '?'}\n")
    report.append("\n")

    over = []
    for name, cfg in THEMES.items():
        hits = []
        for i, line in enumerate(lines):
            cn, cname = chap_at(marks, i)
            if args.from_ch is not None and cn < args.from_ch:
                continue
            if args.to_ch is not None and cn > args.to_ch and cn != 0:
                continue
            for pat in cfg["pats"]:
                if re.search(pat, line):
                    hits.append((i + 1, cn, cname, line.strip()[:100]))
                    break
        soft = cfg["soft_max"]
        flag = "【超标】" if len(hits) > soft else "【可】"
        if len(hits) > soft:
            over.append(name)
        report.append(f"## {flag} {name} · {len(hits)} 次（软上限 {soft}）\n")
        report.append(f"{cfg['note']}\n\n")
        by_ch: dict[int, int] = defaultdict(int)
        for _, cn, _, _ in hits:
            by_ch[cn] += 1
        if by_ch:
            top = sorted(by_ch.items(), key=lambda x: -x[1])[:8]
            report.append("分章: " + "；".join(f"Ch{c}×{n}" for c, n in top if c) + "\n\n")
        step = max(1, len(hits) // 8) if hits else 1
        for ln, cn, cname, s in hits[::step][:8]:
            report.append(f"- L{ln} {cname}: {s}\n")
        report.append("\n")

    report.append("## 处置\n")
    if over:
        report.append("超标项: " + "、".join(over) + "\n")
        report.append("→ 对照 `主题复读对标_倒稳外号榜交片.md` 抽稀；闲聊换 `聊天话题生长库.md` 未用切口。\n")
        report.append("→ 审查报告写：`【主题复读】超标项｜已改正文/待改`\n")
    else:
        report.append("本范围未见超标（相对软上限）。仍建议写前抽生长库新切口。\n")

    out = OUT_DIR / "theme_repeat_latest.md"
    out.write_text("".join(report), encoding="utf-8")
    print(f"wrote {out}")
    print("OVER:" if over else "OK", ", ".join(over) if over else "none")


if __name__ == "__main__":
    main()

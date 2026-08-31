# -*- coding: utf-8 -*-
"""全书可机扫审查汇总（配合轮0/轮5 + 补充模式）"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BODY = ROOT / "正文.txt"
OUT = ROOT / "流水线" / "logs" / "full_review_audit_latest.md"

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
    if s.startswith("五十"):
        return 50 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("四十"):
        return 40 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("三十"):
        return 30 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("二十"):
        return 20 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("十"):
        return 10 + CN.get(s[1:], 0)
    return CN.get(s, -1)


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


PATTERNS = [
    ("转述对白", r"骂了一.?句|喊了一.?声|说了句[^\"]|大意是"),
    ("飞吻欠揍", r"回了个飞吻|笑骂他欠揍"),
    ("英文对白引号", r'"[A-Za-z]{4,}[^"]*"'),
    ("法国人代称", r"法国人(?!女孩)"),
    ("宝箱", r"青铜宝箱|白银宝箱|黄金宝箱|箱盖翻"),
    ("半程封顶假账", r"半程封顶|官方半程"),
    ("电报盖章", r'^"(行|够了|漂亮|进了|知道了|心里已经定了|一分带走|明天恢复)[。！]?"$'),
    ("没接梗", r"没接梗"),
    ("抢腿", r"抢腿"),
    ("风硬", r"风有点硬|风硬"),
    ("草皮上认", r"草皮上认|话留给场上"),
]


def main() -> int:
    text = BODY.read_text(encoding="utf-8")
    chapters = split_chapters(text)
    lines_out = ["# 全书补充机扫", ""]

    # subprocess ban + theme
    for label, cmd in [
        ("轮0", [sys.executable, str(ROOT / "流水线" / "scan_ban_list.py"), "--diff-only"]),
        ("轮5", [sys.executable, str(ROOT / "参考模块数据库" / "scan_theme_repeat.py"), "--from-ch", "1", "--to-ch", "99"]),
    ]:
        p = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True)
        lines_out.append(f"## {label} exit={p.returncode}")
        lines_out.append("```")
        lines_out.append((p.stdout or p.stderr or "").strip()[:2000])
        lines_out.append("```")
        lines_out.append("")

    lines_out.append("## 补充模式命中")
    total = 0
    for n, title, body in chapters:
        ch_hits = []
        for name, pat in PATTERNS:
            rx = re.compile(pat, re.M)
            for m in rx.finditer(body):
                pos = m.start()
                line_no = body[:pos].count("\n") + 1
                ctx = body.splitlines()[line_no - 1].strip()[:100] if line_no <= len(body.splitlines()) else ""
                ch_hits.append((name, m.group(0)[:40], line_no, ctx))
        if ch_hits:
            lines_out.append(f"### Ch{n} {title} ({len(ch_hits)})")
            for h in ch_hits[:25]:
                lines_out.append(f"- [{h[0]}] L~{h[2]} `{h[1]}` | {h[3]}")
            if len(ch_hits) > 25:
                lines_out.append(f"- ... +{len(ch_hits)-25} more")
            total += len(ch_hits)

    lines_out.append("")
    lines_out.append("## 字数（汉字<1200 告警）")
    for n, title, body in chapters:
        cjk = len(re.findall(r"[\u4e00-\u9fff]", body))
        if cjk < 1200:
            lines_out.append(f"- Ch{n}: **{cjk}** {title}")

    lines_out.append("")
    lines_out.append(f"补充模式总命中: **{total}**")
    OUT.write_text("\n".join(lines_out), encoding="utf-8")
    print(OUT)
    print(f"supplement hits={total}")
    return 0


if __name__ == "__main__":
    main()

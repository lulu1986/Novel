# -*- coding: utf-8 -*-
"""Scan Ch20+ for repetitive chapter-skeleton patterns."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[2]
text = (root / "正文.txt").read_text(encoding="utf-8")

# split chapters
parts = re.split(r"(?=第[零一二三四五六七八九十百千\d]+章)", text)
CN = {"零":0,"〇":0,"一":1,"二":2,"两":2,"三":3,"四":4,"五":5,"六":6,"七":7,"八":8,"九":9,"十":10}

def cn_to_int(s):
    s = s.strip()
    if s.isdigit():
        return int(s)
    if s == "十":
        return 10
    if s.startswith("十"):
        return 10 + CN.get(s[1:], 0)
    if "十" in s:
        a, _, b = s.partition("十")
        return CN.get(a, 1) * 10 + CN.get(b, 0)
    if s.startswith("二十"):
        return 20 + CN.get(s[2:], 0)
    if s.startswith("三十"):
        return 30 + CN.get(s[2:], 0)
    if s.startswith("四十"):
        return 40 + CN.get(s[2:], 0)
    if s.startswith("五十"):
        return 50 + CN.get(s[2:], 0)
    # 百
    m = re.match(r"([一二三四五六七八九])?百([一二三四五六七八九]+)?", s)
    if m:
        return 0
    return -1

# better chapter number from arabic in some titles? our titles use 第二十章
def chap_num(title):
    m = re.match(r"第([一二三四五六七八九十百零〇两\d]+)章", title)
    if not m:
        return -1
    s = m.group(1)
    if s.isdigit():
        return int(s)
    # handle 二十 / 二十一 ...
    if "百" in s:
        return -1
    total = 0
    if s.startswith("二十"):
        return 20 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("三十"):
        return 30 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("四十"):
        return 40 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("五十"):
        return 50 + (CN.get(s[2:], 0) if len(s) > 2 else 0)
    if s.startswith("十"):
        return 10 + CN.get(s[1:], 0)
    return CN.get(s, -1)

rows = []
for p in parts:
    m = re.match(r"(第[^\n]+章[^\n]*)", p)
    if not m:
        continue
    title = m.group(1).strip()
    n = chap_num(title)
    if n < 20:
        continue
    body = p[len(m.group(1)) :]
    # ending 800 chars
    end = body[-1200:] if len(body) > 1200 else body
    flags = []
    checks = [
        ("虎扑楼", r"虎扑"),
        ("论坛刷", r"论坛已经在刷|国内论坛|贴吧"),
        ("有人冷笑当真", r"有人冷笑|也有人当真"),
        ("扣手机", r"把手机扣|屏幕扣进|把屏幕扣"),
        ("阶段目标挂着", r"阶段目标那一行还挂着|阶段目标.*还挂"),
        ("助攻榜还", r"助攻榜还"),
        ("窗外收束", r"窗外"),
        ("下场钩子在等", r"下场.{0,12}(在等|还会)"),
        ("草皮上见类", r"草皮上见|踢完再算|下场踢完"),
        ("标题【】收", r"【[^】]{4,}】"),
    ]
    for name, pat in checks:
        if re.search(pat, end):
            flags.append(name)
    # also full-chapter forum density
    forum_n = len(re.findall(r"虎扑|论坛已经|国内论坛", body))
    phone_n = len(re.findall(r"把手机扣|屏幕扣进|把屏幕扣", body))
    score = len(flags) + (1 if forum_n >= 2 else 0) + (1 if phone_n >= 1 and "虎扑楼" in flags else 0)
    rows.append((n, title[:24], score, flags, forum_n, phone_n))

rows.sort()
out = Path(__file__).with_name("_ch20_template_scan.md")
lines = ["# Ch20+ 章末/舆论骨架扫描", ""]
# consecutive high-score clusters
lines.append("## 高危章（score≥3 或 扣手机+论坛同收）")
for n, title, score, flags, forum_n, phone_n in rows:
    if score >= 3 or ("扣手机" in flags and ("虎扑楼" in flags or "论坛刷" in flags)):
        lines.append(f"- Ch{n} {title} score={score} flags={flags} forum={forum_n} phone={phone_n}")
lines.append("")
lines.append("## 全表（Ch20+）")
for n, title, score, flags, forum_n, phone_n in rows:
    lines.append(f"- Ch{n} score={score} {flags}")

out.write_text("\n".join(lines), encoding="utf-8")
print(out)
print("\n".join(lines[:80]))
print("total ch", len(rows), "high", sum(1 for r in rows if r[2] >= 3))

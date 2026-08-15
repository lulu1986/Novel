# -*- coding: utf-8 -*-
import re
from pathlib import Path

text = Path("正文.txt").read_text(encoding="utf-8")
lines = text.splitlines()

# chapter markers: look for common patterns in this novel
markers = []
for i, line in enumerate(lines):
    m = re.match(r"^第\s*(\d+)\s*章", line)
    if m:
        markers.append((i, m.group(1), line[:40]))
    m2 = re.match(r"^【第\s*(\d+)\s*章", line)
    if m2:
        markers.append((i, m2.group(1), line[:40]))

print("chapter markers sample:", markers[:3], "... total", len(markers))

# try "第X章" anywhere in first 200 chars of sections
if not markers:
    for i, line in enumerate(lines):
        if "章" in line and re.search(r"\d+", line) and len(line) < 40:
            if i < 5 or "第" in line:
                pass
    # dump nearby known lines' context headers by scanning backwards for short title-like lines
    pass


def ch_of_line(lineno0):
    cur = "?"
    for i in range(lineno0, -1, -1):
        line = lines[i]
        m = re.search(r"第\s*(\d+)\s*章", line)
        if m and len(line) < 80:
            return m.group(1)
        # alternate: "Ch50" style
        m = re.match(r"^Ch\s*(\d+)", line, re.I)
        if m:
            return m.group(1)
    return cur


# If no chapter headers, use 章节 from TOC pattern like "=========="
for i, line in enumerate(lines[:50]):
    if i < 30:
        print(f"L{i+1}: {line[:60]!r}")

counts = {
    "腿还酸不酸": 0,
    "腿还酸": 0,
    "酸不酸": 0,
    "腿上的酸意": 0,
    "后知后觉": 0,
    "腿还好吗": 0,
    "小腿是不是还有点酸": 0,
}
for k in list(counts):
    counts[k] = len(re.findall(k, text))

print("\n=== COUNTS ===")
for k, v in counts.items():
    print(f"{k}: {v}")

# dialogue care questions
print("\n=== CARE DIALOGUE (酸/腿) ===")
pats = [
    r'腿还酸不酸',
    r'腿还好吗',
    r'小腿是不是还有点酸',
    r'腿还酸就先拉伸',
    r'腿酸就歇着',
]
for pat in pats:
    for m in re.finditer(pat, text):
        lineno = text[: m.start()].count("\n") + 1
        # get surrounding quote
        start = max(0, m.start() - 80)
        end = min(len(text), m.end() + 60)
        snippet = text[start:end].replace("\n", " ")
        print(f"L{lineno}: …{snippet}…")
        print()

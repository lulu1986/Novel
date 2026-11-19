import sys
raise SystemExit('RETIRED 2026-11-17: not a writing entry. Use 00_CONTROL/ACTIVE_MANIFEST.md')
"""Mechanical chapter index for the six local reference novels.

Writes BOOK_REGISTRY.md and CHAPTER_MAP.csv. Does not summarize plots.
"""

from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "01_REFERENCES"
OUT = ROOT / "reference_db"

BOOKS = [
    ("R01", "全球冰封：我打造了末日安全屋", "全球冰封：我打造了末日安全屋.txt"),
    ("R02", "暴雪末日：废土避难所求生", "暴雪末日：废土避难所求生.txt"),
    ("R03", "每天三次解析，我在末世解析神明", "每天三次解析，我在末世解析神明.txt"),
    ("R04", "全民公路求生：我的房车无限进化", "全民公路求生：我的房车无限进化.txt"),
    ("R05", "末世降临：18楼全员恶人", "末世降临：18楼全员恶人.txt"),
    ("R06", "移动城市，神级资源批发商", "移动城市，神级资源批发商.txt"),
]

CHAPTER_RE = re.compile(r"^第\s*([0-9０-９]{1,4})\s*章\s*(.*)$")


def decode(raw: bytes) -> tuple[str, str]:
    if raw.startswith(b"\xef\xbb\xbf"):
        return raw.decode("utf-8-sig"), "utf-8-sig"
    try:
        return raw.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        return raw.decode("gb18030"), "gb18030"


def chapter_number(token: str) -> int:
    table = str.maketrans("０１２３４５６７８９", "0123456789")
    return int(token.translate(table))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    rows: list[dict] = []
    registry: list[str] = [
        "# BOOK REGISTRY",
        "",
        "机械扫描结果。作者取自文件开头书头。链接未核实。",
        "章节号只认行首「第N章」。广告行、卷名、误标不计入。",
        "",
    ]
    for book_id, title, filename in BOOKS:
        path = REF / filename
        if not path.exists():
            registry.append(f"## {book_id} {title}")
            registry.append("")
            registry.append("状态：MISSING")
            registry.append("")
            continue
        raw = path.read_bytes()
        text, encoding = decode(raw)
        digest = hashlib.sha256(raw).hexdigest()
        lines = text.splitlines(keepends=True)
        # character offset of each line start
        starts = []
        cursor = 0
        for line in lines:
            starts.append(cursor)
            cursor += len(line)
        hits = []
        for index, line in enumerate(lines):
            stripped = line.strip()
            match = CHAPTER_RE.match(stripped)
            if not match:
                continue
            number = chapter_number(match.group(1))
            chapter_title = match.group(2).strip()
            if len(stripped) > 80:
                continue
            hits.append((number, index, chapter_title))
        # drop duplicate chapter numbers that are not in order (false headers)
        cleaned = []
        last = 0
        for number, index, chapter_title in hits:
            if number <= last:
                continue
            if number > last + 5 and last > 0:
                # allow small gaps, reject wild jumps inside ads
                continue
            cleaned.append((number, index, chapter_title))
            last = number
        header = "".join(lines[:40])
        author = ""
        reported = ""
        for raw_line in header.splitlines():
            if raw_line.startswith("作者："):
                author = raw_line.split("：", 1)[1].strip()
            if raw_line.startswith("章节："):
                reported = raw_line.split("：", 1)[1].strip()
        registry.append(f"## {book_id} {title}")
        registry.append("")
        registry.append(f"- 作者：{author or '书头未写'}")
        registry.append(f"- 文件：`01_REFERENCES/{filename}`")
        registry.append(f"- 编码：{encoding}")
        registry.append(f"- 字节：{len(raw)}")
        registry.append(f"- 字符：{len(text)}")
        registry.append(f"- SHA-256：`{digest}`")
        registry.append(f"- 书头自报章节：{reported or '无'}")
        registry.append(f"- 机械识别章节：{len(cleaned)}")
        if cleaned:
            registry.append(
                f"- 章号范围：第{cleaned[0][0]}章 — 第{cleaned[-1][0]}章"
            )
        registry.append("")
        for order, (number, index, chapter_title) in enumerate(cleaned):
            next_index = cleaned[order + 1][1] if order + 1 < len(cleaned) else len(lines)
            char_start = starts[index]
            char_end = starts[next_index] if next_index < len(starts) else len(text)
            rows.append(
                {
                    "book_id": book_id,
                    "chapter_id": f"{book_id}-C{number:04d}",
                    "chapter_number": number,
                    "title": chapter_title,
                    "line_start": index + 1,
                    "line_end": next_index,
                    "char_start": char_start,
                    "char_end": char_end,
                    "char_len": char_end - char_start,
                }
            )
    (OUT / "BOOK_REGISTRY.md").write_text("\n".join(registry) + "\n", encoding="utf-8")
    with (OUT / "CHAPTER_MAP.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "book_id",
                "chapter_id",
                "chapter_number",
                "title",
                "line_start",
                "line_end",
                "char_start",
                "char_end",
                "char_len",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)
    print(f"books_ok chapters={len(rows)}")


if __name__ == "__main__":
    main()

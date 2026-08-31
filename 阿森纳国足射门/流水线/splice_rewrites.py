# -*- coding: utf-8 -*-
"""Safely splice rewrite batches into 正文.txt; append missing chapters 41-65."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "正文.txt"
SOURCES = sorted((ROOT / "流水线").glob("rewrite_batch*.txt")) + [
    ROOT / "流水线" / "rewrite_ch9-11_matches2-3.txt",
    ROOT / "流水线" / "rewrite_ch19-20_24_25.txt",
    ROOT / "流水线" / "rewrite_ch42.txt",
]

CHAPTER_HEAD = r"第[零一二三四五六七八九十百]+章[^\n]*"
BOUNDARY = rf"(?=\n\n(?:-{8,}\n\n)?{CHAPTER_HEAD}|$)"


def cn_num(title: str) -> int:
    m = re.match(r"第([一二三四五六七八九十百零〇两\d]+)章", title)
    if not m:
        return 9999
    s = m.group(1)
    mp = {
        "零": 0, "〇": 0, "一": 1, "二": 2, "两": 2, "三": 3, "四": 4,
        "五": 5, "六": 6, "七": 7, "八": 8, "九": 9, "十": 10,
    }
    if s.isdigit():
        return int(s)
    for prefix, base in (
        ("六十五", 65), ("六十四", 64), ("六十三", 63), ("六十", 60),
        ("五十五", 55), ("五十", 50), ("四十五", 45), ("四十", 40),
        ("三十五", 35), ("三十", 30), ("二十五", 25), ("二十", 20),
    ):
        if s.startswith(prefix):
            tail = s[len(prefix) :]
            return base + (mp.get(tail, 0) if tail else 0)
    if s.startswith("十"):
        return 10 + mp.get(s[1:], 0)
    return mp.get(s, 9999)


def parse_file(text: str) -> dict[str, str]:
    """Split on chapter header lines (works with or without --- separators)."""
    out: dict[str, str] = {}
    headers = list(re.finditer(rf"^{CHAPTER_HEAD}\s*$", text, re.M))
    for i, h in enumerate(headers):
        title = h.group(0).strip()
        start = h.end()
        end = headers[i + 1].start() if i + 1 < len(headers) else len(text)
        body = text[start:end].strip()
        body = re.sub(r"^-{3,}\s*", "", body, flags=re.M).strip()
        if body.startswith("#"):
            continue
        out[title] = body
    return out


def load_all() -> dict[str, str]:
    rep: dict[str, str] = {}
    for src in SOURCES:
        if src.exists():
            rep.update(parse_file(src.read_text(encoding="utf-8")))
    return rep


def list_chapters(book: str) -> list[str]:
    return re.findall(rf"^{CHAPTER_HEAD}", book, re.M)


def replace_one(book: str, title: str, new_body: str) -> tuple[str, bool]:
    pat = rf"({re.escape(title)}\n\n)([\s\S]*?){BOUNDARY}"
    m = re.search(pat, book)
    if not m:
        return book, False
    book = book[: m.start()] + m.group(1) + new_body.strip() + "\n" + book[m.end() :]
    return book, True


def append_missing(book: str, rep: dict[str, str]) -> tuple[list[str], str]:
    existing = {t for t in list_chapters(book)}
    last_n = cn_num(list_chapters(book)[-1]) if list_chapters(book) else 0
    added = []
    for title in sorted(rep, key=cn_num):
        if title in existing:
            continue
        if cn_num(title) <= last_n:
            continue
        book = book.rstrip() + f"\n\n----------------------------------------\n\n{title}\n\n{rep[title]}\n"
        existing.add(title)
        added.append(title)
    return added, book


def main():
    rep = load_all()
    print(f"Loaded {len(rep)} chapters from {len(SOURCES)} files")

    book = BOOK.read_text(encoding="utf-8")
    before = len(list_chapters(book))

    ok, fail = [], []
    for title in sorted(rep, key=cn_num):
        book, hit = replace_one(book, title, rep[title])
        (ok if hit else fail).append(title)

    added, book = append_missing(book, rep)
    after = len(list_chapters(book))
    BOOK.write_text(book, encoding="utf-8")

    print(f"Chapters: {before} -> {after}")
    print(f"Replaced: {len(ok)} | Appended: {len(added)} | Not in base: {len(fail)}")
    if added:
        print("Appended:", ", ".join(added[:5]), ("..." if len(added) > 5 else ""))


if __name__ == "__main__":
    main()

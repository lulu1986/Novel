# -*- coding: utf-8 -*-
"""Narrative map lookup. Reads saved jsonl. Does not edit novels.

  py -3 足球网文精读Map/map_engine.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INDEX = json.loads((ROOT / "chapter_index.json").read_text(encoding="utf-8"))


def load(book):
    path = ROOT / f"{book}_paragraphs.jsonl"
    rows = []
    for line in path.open(encoding="utf-8"):
        r = json.loads(line)
        if r["book"] == book:
            rows.append(r)
    return rows


A = load("A")
B = load("B")
BY = {"A": A, "B": B}


def by_lines(book, start, end):
    return [r for r in BY[book] if start <= r["line"] <= end]


def chapter_of(book, line):
    for r in INDEX:
        if r["book"] == book and r["start_line"] <= line <= r["end_line"]:
            return r
    return None


def window(rows):
    if not rows:
        return None
    ch = chapter_of(rows[0]["book"], rows[0]["line"])
    funcs = [r["function"] for r in rows]
    filled = sum(1 for f in funcs if f != "无")
    return {
        "book": rows[0]["book"],
        "chapter": ch["chapter"] if ch else None,
        "title": ch["title"] if ch else "",
        "para_start": rows[0]["id"],
        "para_end": rows[-1]["id"],
        "line_start": rows[0]["line"],
        "line_end": rows[-1]["line"],
        "paragraphs": len(rows),
        "hanzi": sum(r["hanzi"] for r in rows),
        "function_filled": filled,
        "precision": "高精度" if filled == len(rows) and len(rows) else "仅结构，叙事功能未填",
        "excerpts": [r["excerpt"] for r in rows[:8]],
    }


# Hand-verified spans. Line numbers were read from the source txt.
SPANS = {
    "远射起脚到进网": ("A", 370, 441),
    "后点捅球到入网": ("A", 533, 612),
    "高球头球破门": ("A", 732, 754),
    "前点被解围后改外围": ("A", 861, 899),
    "系统把赌约收成任务": ("A", 344, 350),
    "低合同摆上桌": ("B", 1494, 1506),
    "贴人后进攻传不过来": ("A", 670, 684),
    "进球后庆祝到上半场结束": ("A", 632, 690),
    "先从杯赛上场": ("B", 9249, 9255),
}


def fetch(name):
    book, a, b = SPANS[name]
    return window(by_lines(book, a, b))


def main():
    out = {k: fetch(k) for k in SPANS}
    (ROOT / "_engine_test.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    for k, v in out.items():
        print(k, v["precision"], v["para_start"], v["para_end"], "n", v["paragraphs"], "han", v["hanzi"])


if __name__ == "__main__":
    main()

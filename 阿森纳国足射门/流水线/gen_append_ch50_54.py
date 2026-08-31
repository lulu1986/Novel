# -*- coding: utf-8 -*-
"""将 Ch50–54 正文脚本追加进 正文.txt，并做字数检查。"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BODY = ROOT / "正文.txt"
LOG = ROOT / "流水线" / "logs"
FILES = [
    LOG / "_ch50_body.txt",
    LOG / "_ch51_body.txt",
    LOG / "_ch52_body.txt",
    LOG / "_ch53_body.txt",
    LOG / "_ch54_body.txt",
]


def main() -> None:
    text = BODY.read_text(encoding="utf-8")
    if "第五十章" in text:
        raise SystemExit("正文已含第五十章，拒绝重复追加。先确认是否需覆盖。")

    parts = []
    for p in FILES:
        raw = p.read_text(encoding="utf-8").strip()
        # count Chinese-ish chars
        n = sum(1 for ch in raw if "\u4e00" <= ch <= "\u9fff")
        print(f"{p.name}: 汉字约 {n}")
        parts.append(raw)

    block = "\n\n----------------------------------------\n\n".join(parts)
    if not text.endswith("\n"):
        text += "\n"
    text += "\n----------------------------------------\n\n" + block + "\n"
    BODY.write_text(text, encoding="utf-8")
    print("appended Ch50-54 -> 正文.txt")


if __name__ == "__main__":
    main()

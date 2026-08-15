# -*- coding: utf-8 -*-
"""Append Ch66–68 body files to 正文.txt."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BODY = ROOT / "正文.txt"
LOG = ROOT / "流水线" / "logs"
FILES = [
    LOG / "_ch66_body.txt",
    LOG / "_ch67_body.txt",
    LOG / "_ch68_body.txt",
]


def cn_count(s: str) -> int:
    return sum(1 for ch in s if "\u4e00" <= ch <= "\u9fff")


def main() -> None:
    text = BODY.read_text(encoding="utf-8")
    if "第六十六章" in text:
        raise SystemExit("正文已含第六十六章，拒绝重复追加。")

    parts = []
    for p in FILES:
        if not p.exists():
            raise SystemExit(f"缺少 {p}")
        raw = p.read_text(encoding="utf-8").strip()
        print(f"{p.name}: 汉字约 {cn_count(raw)}")
        parts.append(raw)

    block = "\n\n----------------------------------------\n\n".join(parts)
    if not text.endswith("\n"):
        text += "\n"
    text += "\n----------------------------------------\n\n" + block + "\n"
    BODY.write_text(text, encoding="utf-8")
    print("appended Ch66-68 -> 正文.txt")


if __name__ == "__main__":
    main()

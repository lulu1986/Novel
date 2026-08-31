# -*- coding: utf-8 -*-
"""Replace Ch53-54 in 正文.txt with fuller drafts from agent."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BODY = ROOT / "正文.txt"
CH53 = ROOT / "流水线" / "logs" / "_ch53_full.txt"
CH54 = ROOT / "流水线" / "logs" / "_ch54_full.txt"


def main() -> None:
    text = BODY.read_text(encoding="utf-8")
    i53 = text.find("第五十三章")
    i54 = text.find("第五十四章")
    if i53 < 0 or i54 < 0 or i54 < i53:
        raise SystemExit("cannot locate Ch53/54")
    # end of ch54 = EOF (last chapter)
    ch53 = CH53.read_text(encoding="utf-8").strip()
    ch54 = CH54.read_text(encoding="utf-8").strip()
    # scrub
    for bad, good in [
        ("钻进人缝", "钻进人堆空隙"),
        ("人缝里", "人堆空隙里"),
    ]:
        ch53 = ch53.replace(bad, good)
        ch54 = ch54.replace(bad, good)
    new = text[:i53] + ch53 + "\n\n----------------------------------------\n\n" + ch54 + "\n"
    BODY.write_text(new, encoding="utf-8")
    for label, t in [("53", ch53), ("54", ch54)]:
        n = sum(1 for ch in t if "\u4e00" <= ch <= "\u9fff")
        print(label, n)


if __name__ == "__main__":
    main()

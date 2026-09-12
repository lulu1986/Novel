# -*- coding: utf-8 -*-
from pathlib import Path

root = Path(__file__).parent
main = (root / "CLAUDE网页_Ch1-3_写作指令.md").read_text(encoding="utf-8")
tail = (root / "_ch23_tail.md").read_text(encoding="utf-8")
cut = main.find("# 第二章")
if cut < 0:
    raise SystemExit("no ch2 heading")
(root / "CLAUDE网页_Ch1-3_写作指令.md").write_text(main[:cut] + tail, encoding="utf-8")
print("spliced", cut)

# -*- coding: utf-8 -*-
import os
root = r"c:\Users\xiaol\Desktop\小说\末日重生"
design = os.path.join(root, "00_CONTROL", "MASTER_EDITOR_DESIGN.md")
appendix = os.path.join(root, "04_STORY_OUTLINE", "_evidence_appendix.md")
out = os.path.join(root, "04_STORY_OUTLINE", "MAINLINE_001_100_EDITOR_CANDIDATE.md")
header = """# 前100章主编候选

地位：未批准。第 1–7 节与 `00_CONTROL/MASTER_EDITOR_DESIGN.md` 逐字相同。后面的表只给证据状态和缺口，不增加情节。硬事实以 `00_CONTROL/AUTHOR_LOCKS.md` 为准。

"""
body = open(design, encoding="utf-8").read()
extra = open(appendix, encoding="utf-8").read()
open(out, "w", encoding="utf-8").write(header + body + "\n" + extra)
os.remove(appendix)
print("wrote", out, "chars", os.path.getsize(out))

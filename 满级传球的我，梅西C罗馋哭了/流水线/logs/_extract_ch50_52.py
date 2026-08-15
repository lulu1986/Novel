# -*- coding: utf-8 -*-
from pathlib import Path
t = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt").read_text(encoding="utf-8")
start = t.find("第五十章　让他露面")
end = t.find("----------------------------------------\n\n第五十三章")
if end < 0:
    end = t.find("第五十三章　小组头名")
    prev = t.rfind("----------------------------------------", 0, end)
    if prev >= 0:
        end = prev
seg = t[start:end].rstrip() + "\n"
out = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\流水线\logs\_ch50_52_out.txt")
out.write_text(seg, encoding="utf-8")
print("ascii", seg.count('"'))
print("curly", seg.count("\u201c") + seg.count("\u201d"))
print("chars", len(seg))
print("written", out)

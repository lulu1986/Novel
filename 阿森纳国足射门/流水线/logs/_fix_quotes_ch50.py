# -*- coding: utf-8 -*-
from pathlib import Path
import re
t = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt").read_text(encoding="utf-8")
seg = t[t.find("第五十章　让他露面"):t.find("第五十三章")]
for name, ch in [("ascii", '"'), ("ldquo", "\u201c"), ("rdquo", "\u201d"), ("cjkl", "\u300c"), ("cjkr", "\u300d")]:
    print(name, seg.count(ch))
print("51", seg.count("第五十一章"))
print("52", seg.count("第五十二章"))
for title in ["第五十章　让他露面", "第五十一章　他让你沉默", "第五十二章　后点幽灵"]:
    i = seg.find(title)
    rest = seg[i + len(title):]
    m = re.search(r"\n第五十", rest)
    body = rest[: m.start()] if m else rest
    n = len(re.sub(r"\s+", "", body))
    print(title, n)
# fix curly quotes in segment if needed
if "\u201c" in seg or "\u201d" in seg:
    fixed = seg.replace("\u201c", '"').replace("\u201d", '"')
    t2 = t[: t.find("第五十章　让他露面")] + fixed + t[t.find("第五十三章") :]
    Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt").write_text(t2, encoding="utf-8")
    print("FIXED curly quotes")
else:
    print("quotes OK")

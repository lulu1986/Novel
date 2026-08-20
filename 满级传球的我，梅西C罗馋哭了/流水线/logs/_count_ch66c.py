# -*- coding: utf-8 -*-
from pathlib import Path
import re
text = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt").read_text(encoding="utf-8")
m = re.search(r"第六十六章　榜一[\s\S]*", text)
raw = m.group(0) if m else ""
n = sum(1 for ch in raw if "\u4e00" <= ch <= "\u9fff")
print("ch66 hanzi", n)
print("assist_word", raw.count("助攻榜"))
print("duanwei", "段威" in raw)
print("ershiqiu", "二十球" in raw)

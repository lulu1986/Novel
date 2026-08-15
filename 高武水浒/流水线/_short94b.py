# -*- coding: utf-8 -*-
from pathlib import Path
import re
t = Path(r"C:\Users\xiaol\Desktop\小说\高武水浒\正文.txt").read_text(encoding="utf-8")
a = t.find("# 第九十四章")
b = t.find("# 第九十五章")
ch = t[a:b]
Path(r"C:\Users\xiaol\Desktop\小说\高武水浒\流水线\_shorts94.txt").write_text(
    "\n".join(repr(m.group(1)) for m in re.finditer(r'"([^"\n]{1,8})"', ch)),
    encoding="utf-8",
)

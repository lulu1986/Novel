# -*- coding: utf-8 -*-
from pathlib import Path
p = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\流水线\logs\_ch50_52_draft.txt")
t = p.read_text(encoding="utf-8")
t2 = t.replace("\u201c", '"').replace("\u201d", '"')
p.write_text(t2, encoding="utf-8")
print("fixed", t.count("\u201c"))

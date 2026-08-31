# -*- coding: utf-8 -*-
import re
from pathlib import Path

out = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\流水线\logs\_scan_trash_out.txt")
t = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt").read_text(encoding="utf-8")

lines = []
for key in ["不列颠尼亚", "比中指", "脚趾", "飞吻", "欠揍"]:
    idx = t.find(key)
    lines.append(f"find {key}: {idx}")

i = t.find("不列颠尼亚")
if i >= 0:
    lines.append("=== STOKE CONTEXT ===")
    lines.append(t[max(0, i - 30) : i + 350])

lines.append("=== SHORT TRASH DIALOGUE ===")
keys = ["脚趾", "新人？", "下场", "禁区见", "数数", "有你好看", "等着瞧", "传球挺帅", "下次禁区", "华国"]
for m in re.finditer(r'"([^"\n]{1,80})"', t):
    inner = m.group(1)
    hit = any(k in inner for k in keys)
    short_threat = len(inner) <= 20 and any(k in inner for k in ["新人", "脚趾", "下场", "禁区", "数"])
    if hit or short_threat:
        # line number
        ln = t.count("\n", 0, m.start()) + 1
        lines.append(f"L{ln}: {inner}")

out.write_text("\n".join(lines), encoding="utf-8")
print("wrote", out)

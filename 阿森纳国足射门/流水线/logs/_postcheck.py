# -*- coding: utf-8 -*-
from pathlib import Path
t = Path("正文.txt").read_text(encoding="utf-8")
keys = [
    "余世民", "段威", "只说了几句", "拍了一下手", "拍了两下手",
    "像在说", "空当一闪", "丢球之后，纽卡开始", "记下了。",
    "把手机扣回", "教授把你", "等教授", "跟教授什么",
]
out = []
for k in keys:
    out.append(f"{k}\t{t.count(k)}")
Path("流水线/logs/_postcheck.txt").write_text("\n".join(out) + "\n教授总="+str(t.count("教授")), encoding="utf-8")
print("wrote")

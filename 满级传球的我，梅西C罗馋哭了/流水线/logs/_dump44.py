# -*- coding: utf-8 -*-
from pathlib import Path
import csv
p=Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\Ch1-100_执行总表.csv")
out=Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\流水线\logs\_ch44_46.txt")
with p.open(encoding="utf-8-sig", newline="") as f:
    rows=list(csv.reader(f))
h=rows[0]
L=[]
for r in rows[1:]:
    if r and r[0] in ("43","44","45","46","47"):
        L.append("===Ch%s==="%r[0])
        for i,name in enumerate(h):
            if i < len(r):
                L.append("%s=%s"%(name, r[i]))
        L.append("")
out.write_text("\n".join(L), encoding="utf-8")
print("ok")

# -*- coding: utf-8 -*-
from pathlib import Path
import re

out = Path(__file__).with_name("_ref_variety.md")
lines = []
p = Path(__file__).resolve().parents[2] / "参考文章/足球球盲太子开局梭哈长传/足球：国足开除，转身捧起欧洲杯.txt"
t = p.read_text(encoding="utf-8", errors="ignore")
ms = list(re.finditer(r"第(\d+)章([^\n]*)", t))

for want in ("397", "398", "399", "400", "401", "402"):
    for m in ms:
        if m.group(1) != want:
            continue
        idx = ms.index(m)
        nxt = ms[idx + 1]
        body = t[m.start() : nxt.start()].replace("\u3000", "")
        han = len(re.findall(r"[\u4e00-\u9fff]", body))
        paras = [x.strip() for x in re.split(r"\n+", body) if x.strip()]
        layers = []
        checks = [
            ("教练动机旁白", r"曼奇尼|不服|可惜|为什么"),
            ("发布会原话", r"“[^”]{8,}”"),
            ("第二张嘴", r"巴洛特利|采访"),
            ("舆论另开新组织", r"反叶|会员|黑料"),
            ("系统", r"系统|叮，"),
            ("女友", r"丽娜"),
            ("比赛开打", r"第\d+分钟|比赛开始"),
        ]
        for name, pat in checks:
            if re.search(pat, body):
                layers.append(name)
        lines.append(f"## 参考A {m.group(0).strip()} · {han}字")
        lines.append("开场3句：")
        for b in paras[1:4]:
            lines.append(f"- {b[:90]}")
        lines.append("结尾3句：")
        for b in paras[-3:]:
            lines.append(f"- {b[:90]}")
        lines.append("有哪些层：" + "、".join(layers))
        lines.append("")
        break

lines.append("## 参考A Ch50-61 开场第一句（入口轮换）")
for m in ms:
    n = int(m.group(1))
    if 50 <= n <= 61:
        idx = ms.index(m)
        body = t[m.start() : ms[idx + 1].start()].replace("\u3000", "")
        paras = [x.strip() for x in re.split(r"\n+", body) if x.strip()]
        first = paras[1][:70] if len(paras) > 1 else ""
        lines.append(f"- Ch{n}：{first}")

# 满级传球：连续三章开场
p2 = Path(__file__).resolve().parents[2] / "参考文章/满级传球的我，梅西C罗馋哭了.txt"
t2 = p2.read_text(encoding="utf-8", errors="ignore")
ms2 = list(re.finditer(r"第\d+章[^\n]*", t2))
lines.append("")
lines.append("## 参考B（满级传球）连续章开场轮换抽样")
for i in range(48, 55):
    if i >= len(ms2) - 1:
        break
    m = ms2[i]
    body = t2[m.start() : ms2[i + 1].start()].replace("\u3000", "")
    paras = [x.strip() for x in re.split(r"\n+", body) if x.strip()]
    lines.append(f"- {m.group(0).strip()}：{(paras[1][:70] if len(paras)>1 else '')}")

out.write_text("\n".join(lines), encoding="utf-8")
print(out.read_text(encoding="utf-8")[:3500])

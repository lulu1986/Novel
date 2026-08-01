# -*- coding: utf-8 -*-
"""从参考书抽：更衣室空动作 / 打招呼 / 夸球触摸 / 半场叮嘱"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
REF = ROOT / "参考文章"
OUT = Path(__file__).resolve().parent / "抽取_复读动作参考对照.md"

# 找最大的几本参考
cands = list(REF.rglob("*.txt"))
# 优先已知三本
prefer = [
    "足球：国足开除，转身捧起欧洲杯.txt",
    "满级传球的我，梅西C罗馋哭了.txt",
    "开局点满球王属性，梅西惊呆了.txt",
]
files = []
for name in prefer:
    for p in cands:
        if p.name == name:
            files.append(p)
            break
# add any other large
for p in sorted(cands, key=lambda x: -x.stat().st_size)[:5]:
    if p not in files:
        files.append(p)

queries = {
    "鞋带": r".{0,40}鞋带.{0,60}",
    "下巴/点头招呼": r".{0,30}(?:抬了抬下巴|扬了扬下巴|点了点头|冲.{0,6}点头).{0,40}",
    "拍肩撞肩": r".{0,30}(?:拍了拍.{0,6}肩|撞了撞.{0,6}肩|搂住|扑过来|击掌).{0,50}",
    "硬塞/倒稳叮嘱": r".{0,40}(?:硬塞|倒稳|别急着|中路).{0,50}",
    "传得漂亮类": r".{0,20}(?:传得漂亮|传得好|这脚传|喂得).{0,40}",
}

out = ["# 参考文 · 同类场面动作抽取\n"]

for fp in files[:4]:
    text = fp.read_text(encoding="utf-8", errors="ignore")
    # sample middle chunks to avoid only early chapters
    n = len(text)
    chunks = [text[:80000], text[n // 3 : n // 3 + 80000], text[2 * n // 3 : 2 * n // 3 + 80000]]
    blob = "\n".join(chunks)
    out.append(f"## 来源：{fp.name}（抽样约24万字）\n")
    for label, pat in queries.items():
        hits = re.findall(pat, blob)
        # unique-ish
        uniq = []
        seen = set()
        for h in hits:
            h2 = re.sub(r"\s+", "", h)[:80]
            if h2 in seen:
                continue
            seen.add(h2)
            uniq.append(h.strip().replace("\n", " "))
            if len(uniq) >= 8:
                break
        out.append(f"### {label} · 命中约{len(hits)} · 抽样{len(uniq)}")
        for u in uniq:
            out.append(f"- {u[:160]}")
        if not uniq:
            out.append("- （本抽样几乎无）")
        out.append("")

# frequency of 鞋带 in full prefer books
out.append("## 词频粗计（全书文件）\n")
for fp in files[:3]:
    t = fp.read_text(encoding="utf-8", errors="ignore")
    out.append(
        f"- {fp.name}: 鞋带={t.count('鞋带')} 下巴={t.count('下巴')} "
        f"拍了拍={t.count('拍了拍')} 硬塞={t.count('硬塞')} 倒稳={t.count('倒稳')} "
        f"点了点头={t.count('点了点头')}"
    )

OUT.write_text("\n".join(out), encoding="utf-8")
print("wrote", OUT)

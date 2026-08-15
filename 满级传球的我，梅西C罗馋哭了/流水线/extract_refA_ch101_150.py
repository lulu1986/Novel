# -*- coding: utf-8 -*-
import re
from pathlib import Path

p = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\参考文章\足球球盲太子开局梭哈长传\足球：国足开除，转身捧起欧洲杯.txt")
text = p.read_text(encoding="utf-8", errors="ignore")
parts = re.split(r"\n(?=第\d+章)", text)
chapters = {}
for part in parts:
    m = re.match(r"第(\d+)章\s*(.+)", part)
    if not m:
        continue
    n = int(m.group(1))
    if 101 <= n <= 150:
        chapters[n] = part

keys = [
    "传得漂亮", "太棒了", "请客", "吃饭", "丽娜", "剪辑", "助攻", "加练", "名单",
    "首发", "累", "腿", "回放", "集锦", "请我", "怎样", "厉害", "进球", "庆祝",
    "更衣室", "通道", "嘿", "伙计", "香川", "莱万", "克洛普", "运气", "嘘",
    "闭嘴", "点球", "角球", "远射", "合同", "喜欢", "害怕", "断腿", "朋友",
    "女朋友", "瘦", "干得漂亮", "漂亮", "没事", "小心", "替补", "金靴", "帽子",
    "助攻", "浪费", "机会", "头儿", "我想", "梦", "可乐", "广告", "短视频",
    "功夫", "无脑", "黑", "加时", "德比", "拜仁", "佩",
]

out_path = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\流水线\logs\抽取_参考A_Ch101-150_对白.md")
out_path.parent.mkdir(parents=True, exist_ok=True)

lines = ["# 参考A Ch101-150 对白抽取（三镜候选）\n"]
for n in range(101, 151):
    t = chapters.get(n, "")
    title_m = re.match(r"第\d+章\s*(.+)", t)
    title = title_m.group(1).strip().split("\n")[0] if title_m else ""
    qs = re.findall(r"“([^”]{4,100})”", t)
    hit = []
    for q in qs:
        if any(k in q for k in keys) or ("？" in q or "！" in q):
            if len(q) >= 6:
                hit.append(q)
    seen = set()
    uniq = []
    for q in hit:
        if q not in seen:
            seen.add(q)
            uniq.append(q)
    lines.append(f"## Ch{n} {title} （命中{len(uniq)}）\n")
    for q in uniq[:16]:
        lines.append(f"- {q}")
    lines.append("")

out_path.write_text("\n".join(lines), encoding="utf-8")
print("wrote", out_path, "n=", len(chapters))

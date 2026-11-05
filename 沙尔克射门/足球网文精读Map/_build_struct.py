# -*- coding: utf-8 -*-
"""Build structural narrative maps from the two reference novels.

Interpretive fields stay 无 unless a later hand pass fills them.
This script does not edit the source novels or 正文.txt.
"""
import json
import re
from pathlib import Path

ROOT = Path(r"c:\Users\xiaol\Desktop\小说\沙尔克射门")
OUT = ROOT / "足球网文精读Map"
HAN = re.compile(r"[\u4e00-\u9fff]")
CHAP = re.compile(r"^第\s*(\d+)\s*章\s*(.*)$")

BOOKS = [
    ("A", "国足开除", ROOT / "参考文章" / "足球：国足开除，转身捧起欧洲杯.txt"),
    ("B", "满级传球", ROOT / "参考文章" / "满级传球的我，梅西C罗馋哭了.txt"),
]


def is_sep(s):
    t = s.strip()
    return not t or set(t) <= set("-—= ")


def scene_of(text):
    if any(k in text for k in ("叮", "系统", "面板", "宝箱", "技能卡")):
        return "系统"
    if any(k in text for k in ("合同", "签约", "周薪", "解约")):
        return "职业"
    if any(k in text for k in ("训练", "绕杆", "加练")):
        return "训练"
    if text.startswith(("“", '"', "「")) or "说道" in text or "问" in text[:8]:
        return "对话"
    if any(k in text for k in ("射", "传", "球", "门将", "禁区", "角球")):
        return "比赛相关"
    return "未人工判定"


def split_chapters(lines):
    heads = []
    for i, line in enumerate(lines):
        m = CHAP.match(line.strip())
        if m:
            heads.append((int(m.group(1)), (m.group(2) or "").strip(), i))
    chapters = []
    for n, (num, title, start) in enumerate(heads):
        end = heads[n + 1][2] if n + 1 < len(heads) else len(lines)
        chapters.append((num, title, start, end))
    return chapters


def paras_of(lines, start, end):
    out = []
    for i in range(start, end):
        raw = lines[i]
        if is_sep(raw):
            continue
        text = raw.strip()
        if text.startswith("第") and CHAP.match(text) and i == start:
            continue
        out.append((i + 1, text))
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "01_A逐章逐段Map").mkdir(exist_ok=True)
    (OUT / "02_B逐章逐段Map").mkdir(exist_ok=True)
    index_rows = []
    for key, name, path in BOOKS:
        lines = path.read_text(encoding="utf-8").splitlines()
        chapters = split_chapters(lines)
        folder = OUT / ("01_A逐章逐段Map" if key == "A" else "02_B逐章逐段Map")
        jsonl_path = OUT / f"{key}_paragraphs.jsonl"
        records = []
        md_index = [f"# {key} {name} 逐段结构记录", "", "叙事功能等解释字段为「无」，表示尚未人工精读。场景类型是关键词初标，不是结论。", ""]
        for num, title, start, end in chapters:
            ps = paras_of(lines, start, end)
            han = sum(len(HAN.findall(t)) for _, t in ps)
            matchish = sum(1 for _, t in ps if scene_of(t) == "比赛相关")
            sysish = sum(1 for _, t in ps if scene_of(t) == "系统")
            kinds = "比赛相关" if matchish > len(ps) * 0.25 else ("系统" if sysish else "场外或混合")
            index_rows.append({
                "book": key,
                "chapter": num,
                "title": title,
                "start_line": start + 1,
                "end_line": end,
                "paragraphs": len(ps),
                "hanzi": han,
                "keyword_kind": kinds,
                "hand_status": "结构已入库，叙事功能未人工填写",
            })
            lines_md = [
                f"# {key} 第{num}章 {title}",
                "",
                f"原文 L{start+1}–L{end}。自然段 {len(ps)}。汉字 {han}。",
                "下表每段一行。叙事功能为无，表示这条还没做人工精读。",
                "",
                "| 段落ID | 行 | 字 | 关键词场景 | 摘录 |",
                "|---|---:|---:|---|---|",
            ]
            for pi, (ln, text) in enumerate(ps, 1):
                pid = f"{key}-{num:03d}-{pi:04d}"
                excerpt = text.replace("|", "｜")[:24]
                rec = {
                    "id": pid,
                    "book": key,
                    "chapter": num,
                    "para": pi,
                    "line": ln,
                    "hanzi": len(HAN.findall(text)),
                    "scene_keyword": scene_of(text),
                    "function": "无",
                    "new_info": "无",
                    "actor": "无",
                    "action": "无",
                    "space": "无",
                    "pov": "无",
                    "emotion": "无",
                    "rhythm": "无",
                    "suspense": "无",
                    "link_prev": "无",
                    "link_next": "无",
                    "technique": "无",
                    "excerpt": excerpt,
                }
                records.append(rec)
                lines_md.append(
                    f"| {pid} | {ln} | {rec['hanzi']} | {rec['scene_keyword']} | {excerpt} |"
                )
            (folder / f"{key}_Ch{num:03d}.md").write_text("\n".join(lines_md), encoding="utf-8")
        jsonl_path.write_text(
            "\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n",
            encoding="utf-8",
        )
        print(key, "chapters", len(chapters), "paras", len(records), "first", chapters[0][0], "last", chapters[-1][0])
    (OUT / "chapter_index.json").write_text(
        json.dumps(index_rows, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("index", len(index_rows))


if __name__ == "__main__":
    main()

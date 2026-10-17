# -*- coding: utf-8 -*-
"""Build ABC reference maps ch1-100. Run: py -3 reference_map/_build_abc_maps.py"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CRAFT = ROOT / "参考模块数据库" / "chapters_craft"
OUT = Path(__file__).resolve().parent

# 口令/生成器：A=国足 B=点满球王 C=满级传球
# chapters_craft 文件夹：A / B=满级传球 / C=点满球王
CRAFT_TO_WF = {"A": "A", "B": "C", "C": "B"}
WF_TO_CRAFT = {v: k for k, v in CRAFT_TO_WF.items()}
WF_TITLE = {
    "A": "足球：国足开除，转身捧起欧洲杯",
    "B": "开局点满球王属性，梅西惊呆了",
    "C": "满级传球的我，梅西C罗馋哭了",
}

MATCH_MOD = {"M01"}
OFF_MOD = {
    "M02", "M03", "M04", "M05", "M06", "M07", "M08", "M09", "M10",
    "M11", "M12", "M13", "M14", "M15", "M16", "M17", "M18", "M19",
}

def load_index():
    idx = {w: [] for w in "ABC"}
    with open(CRAFT / "chapter_index.csv", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            craft = r["书"]
            if craft not in CRAFT_TO_WF:
                continue
            ch = int(r["章"])
            if ch > 100:
                continue
            w = CRAFT_TO_WF[craft]
            mods = [m.strip() for m in r["模块列表"].split(",") if m.strip()]
            idx[w].append({
                "workflow": w,
                "ch": ch,
                "title": r["标题"],
                "start_line": r["起始行"],
                "chars": int(r["字数"]) if r["字数"].isdigit() else 0,
                "mods": mods,
                "craft_folder": craft,
            })
    for w in idx:
        idx[w].sort(key=lambda x: x["ch"])
    return idx


def chapter_type(mods):
    has_m01 = "M01" in mods
    off = [m for m in mods if m in OFF_MOD and m != "M01"]
    if has_m01 and len(off) <= 1:
        return "match"
    if has_m01 and len(off) >= 2:
        return "mixed"
    return "offfield"


def rhythm_guess(title, mods, ch_type):
    t = title
    if "训练" in t or "M04" in mods:
        if "加练" in t or ch_type == "offfield":
            return "加练/训练日常"
    if "M11" in mods or "系统" in t or "卡" in t:
        return "系统/成长"
    if "M17" in mods or "签约" in t or "合同" in t:
        return "签约/合同"
    if "M10" in mods or "论坛" in t or "火" in t:
        return "媒体/论坛"
    if "M02" in mods or "发布会" in t:
        return "发布会/采访"
    if ch_type == "match":
        return "比赛主体"
    if "M16" in mods:
        return "球迷/场外"
    if "M18" in mods or "食堂" in t:
        return "食堂/宿舍日常"
    return "场外过渡"


def load_json_tags(craft, ch):
    p = CRAFT / craft / f"Ch{ch:03d}.json"
    if not p.exists():
        return []
    data = json.loads(p.read_text(encoding="utf-8"))
    return list({e.get("tag", "") for e in data.get("entries", []) if e.get("tag")})


def write_jsonl(path, records):
    with open(path, "w", encoding="utf-8") as f:
        for rec in records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def build_scene_maps(idx):
    for w in "ABC":
        records = []
        for row in idx[w]:
            ch = row["ch"]
            craft = row["craft_folder"]
            ctype = chapter_type(row["mods"])
            tags = load_json_tags(craft, ch)
            records.append({
                "workflow_book": w,
                "workflow_book_title": WF_TITLE[w],
                "source_chapter": ch,
                "source_line": row["start_line"],
                "chapter_title": row["title"],
                "chapter_type": ctype,
                "rhythm_function": rhythm_guess(row["title"], row["mods"], ctype),
                "modules": row["mods"],
                "scene_tags": tags,
                "chars_approx": row["chars"],
                "craft_json": f"参考模块数据库/chapters_craft/{craft}/Ch{ch:03d}.json",
            })
        write_jsonl(OUT / f"{w}_scene_map.jsonl", records)


def build_offfield_union(idx):
    recs = []
    for w in "ABC":
        for row in idx[w]:
            ctype = chapter_type(row["mods"])
            if ctype == "match" and "M01" in row["mods"] and len(row["mods"]) == 1:
                continue
            ch = row["ch"]
            craft = row["craft_folder"]
            for tag in load_json_tags(craft, ch) or ["场外"]:
                recs.append({
                    "source_book": w,
                    "source_chapter": ch,
                    "scene_id": f"{w}{ch:03d}-{tag[:12]}",
                    "chapter_title": row["title"],
                    "scene_function": rhythm_guess(row["title"], row["mods"], ctype),
                    "emotion": "",
                    "structure": ",".join(row["mods"][:4]),
                    "stage": "见C_rhythm_map",
                    "chapter_type": ctype,
                    "source_line": row["start_line"],
                })
    write_jsonl(OUT / "ABC_offfield_scene_map.jsonl", recs)


def build_c_rhythm(idx):
    lines = [
        "# C Rhythm Map · 满级传球 第1—100章",
        "",
        "口令里的 **C** = 本书主节奏骨架 = 《满级传球》。",
        "`chapters_craft/B/` 与本书 **C** 同一本书。",
        "",
        "只记阶段功能，不记逐段剧情。生成指令时先查本表，再查 `A_scene_map.jsonl` / `B_scene_map.jsonl` / `C_scene_map.jsonl` 选具体章。",
        "",
        "---",
        "",
    ]
    # stage buckets every 5 chapters
    c_rows = idx["C"]
    for start in range(1, 101, 5):
        end = min(start + 4, 100)
        block = [r for r in c_rows if start <= r["ch"] <= end]
        if not block:
            continue
        funcs = []
        for r in block:
            rf = rhythm_guess(r["title"], r["mods"], chapter_type(r["mods"]))
            funcs.append(f"C-{r['ch']} {r['title'][:20]}… → {rf}")
        lines.append(f"## C第{start}—{end}章")
        lines.append("")
        lines.append("```text")
        lines.extend(funcs)
        lines.append("```")
        lines.append("")
    lines += [
        "---",
        "",
        "## 本书已用（第12章起）",
        "",
        "| 本书章 | C节奏阶段 | 实际仿写来源 |",
        "|--------|-----------|--------------|",
        "| 12 | C-11 签约后检查→加练被看见 | 主：C第11章；B第12章加练块不插 |",
        "| 13 | C-12 夜训→吃饭→教练发现 | 主：C第12章 |",
        "| 14 | C-13 早训→教练再看 | 主：C第13章早训段；论坛块不提前 |",
        "| 15+ | C-14 集合→队友日常 | 待写：主看C第14章，场外块另搜 |",
        "",
    ]
    (OUT / "C_rhythm_map.md").write_text("\n".join(lines), encoding="utf-8")


def build_book_plan(idx):
    lines = [
        "# 本书章 ↔ 参考章 选材表（第12章起）",
        "",
        "生成 `流水线/logs/指令_第N章_*.md` 时，在「参考来源」填本表一行 + 场景块主参考。",
        "",
        "规则：先 `C_rhythm_map.md` 定功能 → 再下表选 A/B/C 第几章读原文仿写。",
        "",
        "| 本书章 | C节奏（功能） | 建议读原文（仿写主参考） | A | B | 备注 |",
        "|--------|---------------|-------------------------|---|---|------|",
    ]
    # skeleton 12-30 from outline + C rhythm
    plan = [
        (12, "C-11 检查+加练被看见", "C11", "—", "—", "已写"),
        (13, "C-12 夜训+吃饭+发现", "C12", "—", "—", "已写"),
        (14, "C-13 早训+教练再看", "C13", "—", "—", "已写；禁C13论坛"),
        (15, "C-14 吃饭后集合队友", "C14", "A21邻座层次可辅", "C12加练块已用过", "纳乔/点名"),
        (16, "C-14—15 日常+第一脚", "C14-15", "—", "C12", "洛伦索盯停球"),
        (17, "C-16 对抗/赛前", "C16+", "A17九对九", "C13", "下午训练取消"),
        (18, "首场青年赛①", "—", "A21-23", "—", "比赛A主"),
        (19, "首场青年赛②", "—", "A22-24", "—", "赛后独处发卡"),
        (20, "首场青年赛③", "—", "A23-24", "—", "SS+满场卡"),
    ]
    for row in plan:
        lines.append(f"| {row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} | {row[5]} |")
    lines += [
        "",
        "第21—100章：先查 `C_rhythm_map.md` 对应阶段，再在 `*_scene_map.jsonl` 搜 `rhythm_function` / `chapter_type`。",
        "",
        "## 字母对照（防混）",
        "",
        "| 口令 | 书名 | chapters_craft 文件夹 |",
        "|------|------|-------------------------|",
        "| A | 国足开除·欧洲杯 | A |",
        "| B | 开局点满球王 | C |",
        "| C | 满级传球 | B |",
        "",
    ]
    (OUT / "book_chapter_reference_plan.md").write_text("\n".join(lines), encoding="utf-8")


def build_readme():
    text = """# reference_map 使用说明

## 口令里的三本书

| 代号 | 书名 | 主用途 |
|------|------|--------|
| A | 足球：国足开除，转身捧起欧洲杯 | 比赛动作与比赛节奏 |
| B | 开局点满球王属性，梅西惊呆了 | 场外扩展、第三方、正式赛前后 |
| C | 满级传球的我，梅西C罗馋哭了 | **全书阶段节奏骨架** |

**注意：** `参考模块数据库/chapters_craft/` 里 **B文件夹=满级传球（口令C）**，**C文件夹=点满球王（口令B）**。

## 文件

| 文件 | 作用 |
|------|------|
| `C_rhythm_map.md` | C书1—100阶段节奏；写章前先查 |
| `A_scene_map.jsonl` | A每章类型、功能、行号、模块 |
| `B_scene_map.jsonl` | B（点满球王） |
| `C_scene_map.jsonl` | C（满级传球） |
| `ABC_offfield_scene_map.jsonl` | 三本书场外块检索（按 tag / function） |
| `book_chapter_reference_plan.md` | 本书第12章起建议读哪几章原文 |

## 生成逐段指令流程

1. 读 `planning/book_function_roadmap.md` + 上一章正文末拍  
2. 查 `C_rhythm_map.md` → 本章节奏功能  
3. 查 `book_chapter_reference_plan.md` → 定 A/B/C 第几章  
4. 打开对应 `*_scene_map.jsonl` 与 `chapters_craft/*/Chxxx.json`  
5. 读参考 txt 原文（`start_line`）→ 两区逐段指令（原流程）

重建地图：`py -3 reference_map/_build_abc_maps.py`
"""
    (OUT / "README.md").write_text(text, encoding="utf-8")


def main():
    idx = load_index()
    build_scene_maps(idx)
    build_offfield_union(idx)
    build_c_rhythm(idx)
    build_book_plan(idx)
    build_readme()
    print("built", OUT)
    for w in "ABC":
        print(w, len(idx[w]), "chapters")


if __name__ == "__main__":
    main()

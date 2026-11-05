"""Demo scene database.

Tag overlap returns candidates only. It is not a Scene Match.
Records here use verification_status DEMO and must not enter a real chapter.
Research cards live in data/research_scenes.sqlite, built by import_research.py.
This file never reads or writes that database.
"""

from __future__ import annotations

import argparse
import csv
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / "data" / "scenes.sqlite"
EXPORT_DIR = ROOT / "exports"
REPORT_PATH = ROOT.parent / "09_WORKFLOW_TESTS" / "DEMO_RETRIEVAL_REPORT.md"

BOOKS = [
    ("B01", "末世选择：开局一亿只美洲大蠊"),
    ("B02", "全球冰封：我打造了末日安全屋"),
    ("B03", "开局天灾，我靠囤百亿物资躺赢"),
    ("B04", "凛冬末日：全民避难所求生"),
    ("B05", "序列公路求生，开局绑定情报系统"),
    ("B06", "列车求生，我能升华一切！"),
    ("B07", "天灾，重生回到末世初始"),
    ("B08", "全民：移动城市，资源百倍增幅！"),
]

SCHEMA = """
CREATE TABLE IF NOT EXISTS books (
    book_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    author TEXT,
    source_url TEXT,
    file_path TEXT,
    file_format TEXT,
    completeness TEXT NOT NULL,
    chapter_count INTEGER,
    file_hash TEXT,
    progress TEXT NOT NULL,
    primary_functions TEXT
);

CREATE TABLE IF NOT EXISTS chapters (
    book_id TEXT NOT NULL,
    chapter_id TEXT NOT NULL,
    title TEXT,
    file_hash TEXT,
    char_start INTEGER,
    char_end INTEGER,
    line_start INTEGER,
    line_end INTEGER,
    PRIMARY KEY (book_id, chapter_id)
);

CREATE TABLE IF NOT EXISTS scenes (
    scene_id TEXT PRIMARY KEY,
    book_id TEXT NOT NULL,
    chapter_id TEXT,
    file_hash TEXT,
    char_start INTEGER,
    char_end INTEGER,
    line_start INTEGER,
    line_end INTEGER,
    location TEXT,
    scene_type TEXT,
    characters TEXT,
    goal TEXT,
    preconditions TEXT,
    threat TEXT,
    core_conflict TEXT,
    action_chain TEXT,
    interactions TEXT,
    turning_point TEXT,
    result TEXT,
    dramatic_mechanism TEXT,
    rhythm TEXT,
    payoff TEXT,
    chapter_function TEXT,
    applicable_when TEXT,
    not_applicable_when TEXT,
    reusable_technique TEXT,
    verification_status TEXT NOT NULL,
    reading_chain TEXT,
    effective_turns INTEGER,
    payload_json TEXT,
    is_demo INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS tags (
    tag_id INTEGER PRIMARY KEY,
    axis TEXT NOT NULL,
    name TEXT NOT NULL,
    UNIQUE (axis, name)
);

CREATE TABLE IF NOT EXISTS scene_tags (
    scene_id TEXT NOT NULL,
    tag_id INTEGER NOT NULL,
    PRIMARY KEY (scene_id, tag_id)
);

CREATE TABLE IF NOT EXISTS import_log (
    id INTEGER PRIMARY KEY,
    book_id TEXT,
    file_hash TEXT,
    note TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_scenes_book ON scenes(book_id);
CREATE INDEX IF NOT EXISTS idx_scenes_status ON scenes(verification_status);
CREATE INDEX IF NOT EXISTS idx_tags_axis ON tags(axis, name);
"""


def demo_scenes() -> list[dict]:
    """Synthetic cards for retrieval tests. Not taken from B01–B08."""
    return [
        {
            "scene_id": "DEMO-HOSP-LOOT",
            "location": "医院药房",
            "scene_type": "物资与日常",
            "goal": "在备用电源耗尽前拿走指定药品",
            "preconditions": "知道药品柜位置；手里有能撬柜的工具；外面已经断电",
            "threat": "黑暗、噪音会引来走廊里的未知动静、药品可能被锁死",
            "core_conflict": "继续撬柜会发出声音，离开则这次白来",
            "action_chain": "摸黑确认门牌 → 发现柜锁没被破坏 → 先听走廊 → 撬第一下后停住 → 判断声音没有靠近 → 只取走能叫出名字的药 → 把柜门虚掩 → 原路退出",
            "interactions": "1 同伴低声要求多拿止痛药｜主角拒绝并只指给退烧药｜同伴瞪了他一下但没有再争｜信任没有变好，局面从犹豫变成按名单行动",
            "turning_point": "第一下金属声之后，两个人同时停手听走廊，确认没有脚步，才继续",
            "result": "拿到清单上的药，止痛药留下。出口仍是进来的那扇门",
            "rhythm": "进门慢，撬锁前停一拍，得手后不再翻找，退出写短",
            "payoff": "没有。这是受限制的收获，不是大胜",
            "chapter_function": "让一次搜刮变成选择，而不是清单",
            "applicable_when": "本作授权了具体药品需求，且医院尚未失守",
            "not_applicable_when": "本作这一场的功能是救人而不是拿药；或参考依赖某种独特虫群、系统扫描",
            "reusable_technique": "用一次声音迫使人物停下来做判断，收获必须小于欲望",
            "reading_chain": "T1 摸到门牌才确认没走错｜T2 看见锁，原计划受阻｜T3 撬之前先听｜T4 金属声让两人停住｜T5 判断暂时安全｜T6 同伴要求加拿，被拒绝｜T7 只拿走清单药物并退出",
            "effective_turns": 7,
            "payload": {"action": 2, "interaction": 2, "information": 2, "emotion": 1, "decision": 2, "world": 1, "duration": 2, "character": 1},
            "tags": {
                "location": ["医院"],
                "narrative_function": ["获得资源"],
                "interaction": ["拒绝"],
                "disaster": ["断电"],
                "mechanism": ["资源稀缺", "倒计时"],
            },
        },
        {
            "scene_id": "DEMO-HOSP-RESCUE",
            "location": "医院病房",
            "scene_type": "威胁",
            "goal": "把受伤的人从病房带到楼梯口",
            "preconditions": "受伤者还醒着；楼梯位置已知；主角自己没有空闲的手",
            "threat": "走廊另一头有缓慢靠近的响动；伤者不能自己走",
            "core_conflict": "停下来包扎就会被追上，立刻拖人走则伤口继续流血",
            "action_chain": "推门看见人还活着 → 伤者求救 → 主角蹲下看伤口 → 走廊响动变近 → 主角放弃包扎，改为夹着人走向已经确认的楼梯 → 经过药房门口时没有进去",
            "interactions": "伤者抓住袖子求救｜主角说现在不能包，先到楼梯｜伤者不肯松手｜主角把人的手臂搭上肩，不再解释｜关系从求救变成被迫服从",
            "turning_point": "第二次响动比第一次近，主角因此放弃治疗",
            "result": "人离开病房，伤口没有处理。药房门没有开",
            "rhythm": "看见人时慢半拍，响动靠近后变短，移动过程连续写",
            "payoff": "人还活着，但读者知道代价是血和时间",
            "chapter_function": "第一次在救人还是处理伤口之间做取舍",
            "applicable_when": "本章功能是把人带离危险，且伤势会写进下一场",
            "not_applicable_when": "本章目标是补充药品。地点同为医院不能拿来顶替搜药",
            "reusable_technique": "用第二次更近的信号打断原定动作，让放弃本身成为转折",
            "reading_chain": "T1 确认人还活着｜T2 求救被听见｜T3 主角开始检查伤口｜T4 响动第一次出现，动作变慢｜T5 响动更近｜T6 放弃包扎｜T7 经过药房没有进｜T8 到达楼梯口，血还在流",
            "effective_turns": 8,
            "payload": {"action": 2, "interaction": 3, "information": 2, "emotion": 2, "decision": 3, "world": 1, "duration": 2, "character": 2},
            "tags": {
                "location": ["医院"],
                "narrative_function": ["首次危机"],
                "interaction": ["求救", "不服从"],
                "disaster": ["丧尸"],
                "mechanism": ["两难", "倒计时", "危机升级"],
            },
        },
        {
            "scene_id": "DEMO-MART-LOOT",
            "location": "超市货架通道",
            "scene_type": "物资与日常",
            "goal": "在别人也进店之前搬走水",
            "preconditions": "停电；购物车在入口；主角知道水在哪一排",
            "threat": "另一个人影先挡住了水；门外还有脚步",
            "core_conflict": "水不够两拨人，动手会把门外的人也引进来",
            "action_chain": "沿货架摸到水 → 发现只剩半排 → 人影从侧面伸出手 → 双方都没有立刻抢 → 主角指出门外还有人 → 对方松开两提，留下一提 → 主角不追，把水放到入口的车上",
            "interactions": "对方按住纸箱表示这排是他的｜主角不争所有权，只说门外的脚步｜对方看向入口，松手｜主角只拿松开的那些｜对峙变成一次不完整的交换",
            "turning_point": "门外脚步让独占变得不划算，而不是主角打赢对方",
            "result": "水被分成两份。门外的人还没进店",
            "rhythm": "发现短缺时停，对峙短，分成之后马上离开货架",
            "payoff": "拿到水，但读者知道店里还有第三方",
            "chapter_function": "资源冲突靠信息而不是武力结束",
            "applicable_when": "需要一场与医院搜药功能相近、地点不同的获取",
            "not_applicable_when": "本章没有第二拨人，或用户禁止新的在场者",
            "reusable_technique": "第三方信号改变双方的算计，收获分成而不是清空货架",
            "reading_chain": "T1 摸到货架｜T2 发现比预期少｜T3 侧面有人按住箱子｜T4 双方都停｜T5 门外脚步成为新信息｜T6 对方改口松手｜T7 主角不追，把水放到车上",
            "effective_turns": 7,
            "payload": {"action": 2, "interaction": 3, "information": 2, "emotion": 2, "decision": 2, "world": 2, "duration": 2, "character": 2},
            "tags": {
                "location": ["超市"],
                "narrative_function": ["获得资源"],
                "interaction": ["谈判", "威胁"],
                "disaster": ["断电"],
                "mechanism": ["资源稀缺", "信息差"],
            },
        },
        {
            "scene_id": "DEMO-FUEL-TALK",
            "location": "加油站便利店门口",
            "scene_type": "路线",
            "goal": "用食物换足够开到下一节点的油",
            "preconditions": "车停在门外；油枪还能出油；对方控制着开关",
            "threat": "油量只够谈一次；天色正在变暗",
            "core_conflict": "对方要的食物是主角明天的口粮",
            "action_chain": "主角出示食物 → 对方看了一眼说不够 → 主角改口只加到指针指定的一格 → 对方仍要求整袋 → 主角把袋子打开，分出一半 → 对方这才打开开关 → 加到约定刻度后主角自己停枪",
            "interactions": "对方拒绝第一次出价｜主角缩小要求而不是加价｜对方继续要整袋｜主角拆开袋子，谈判从拒绝变成对半｜开关打开后主角按约定停，没有多加",
            "turning_point": "主角把袋子打开，让对方看见可以当场分成，而不是许诺以后再给",
            "result": "油够到下一节点。食物少一半。车仍停在原处，下一场才开走",
            "rhythm": "前两次拒绝写完整来回，打开袋子后加快，停枪单独收住",
            "payoff": "成交，但明天的食物因此不够",
            "chapter_function": "让逃跑的代价出现在交易里",
            "applicable_when": "路线受阻是因为别人控制资源，不是因为路断了",
            "not_applicable_when": "本作没有车辆，或食物已经多到失去选择",
            "reusable_technique": "第二次出价改变的是数量和可见性，不是突然增加一种新资源",
            "reading_chain": "T1 出示食物｜T2 被拒绝｜T3 主角改要更少的油｜T4 对方仍要整袋｜T5 袋子被打开｜T6 开关打开｜T7 加到刻度，主角停枪｜T8 双方没有再说话，天色更暗",
            "effective_turns": 8,
            "payload": {"action": 2, "interaction": 3, "information": 1, "emotion": 1, "decision": 3, "world": 2, "duration": 2, "character": 2},
            "tags": {
                "location": ["加油站"],
                "narrative_function": ["逃生"],
                "interaction": ["谈判", "拒绝", "交易"],
                "disaster": ["断电"],
                "mechanism": ["两难", "资源稀缺", "目标受阻"],
            },
        },
    ]


def connect() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def rebuild() -> None:
    if DB_PATH.exists():
        DB_PATH.unlink()
    conn = connect()
    try:
        for book_id, title in BOOKS:
            conn.execute(
                """
                INSERT INTO books (
                    book_id, title, author, source_url, file_path, file_format,
                    completeness, chapter_count, file_hash, progress, primary_functions
                ) VALUES (?, ?, '未核实', NULL, 'MISSING', NULL, 'MISSING', NULL, NULL, '未读取', '未分析')
                """,
                (book_id, title),
            )
        conn.execute(
            "INSERT INTO import_log (book_id, file_hash, note) VALUES ('DEMO', NULL, 'synthetic scenes, not a novel import')"
        )
        for scene in demo_scenes():
            conn.execute(
                """
                INSERT INTO scenes (
                    scene_id, book_id, chapter_id, file_hash, char_start, char_end,
                    line_start, line_end, location, scene_type, characters, goal,
                    preconditions, threat, core_conflict, action_chain, interactions,
                    turning_point, result, dramatic_mechanism, rhythm, payoff,
                    chapter_function, applicable_when, not_applicable_when,
                    reusable_technique, verification_status, reading_chain,
                    effective_turns, payload_json, is_demo
                ) VALUES (
                    ?, 'DEMO', 'DEMO-CH', NULL, NULL, NULL,
                    NULL, NULL, ?, ?, '功能角色，无原作姓名', ?,
                    ?, ?, ?, ?, ?,
                    ?, ?, ?, ?, ?,
                    ?, ?, ?,
                    ?, 'DEMO', ?,
                    ?, ?, 1
                )
                """,
                (
                    scene["scene_id"],
                    scene["location"],
                    scene["scene_type"],
                    scene["goal"],
                    scene["preconditions"],
                    scene["threat"],
                    scene["core_conflict"],
                    scene["action_chain"],
                    scene["interactions"],
                    scene["turning_point"],
                    scene["result"],
                    "、".join(scene["tags"]["mechanism"]),
                    scene["rhythm"],
                    scene["payoff"],
                    scene["chapter_function"],
                    scene["applicable_when"],
                    scene["not_applicable_when"],
                    scene["reusable_technique"],
                    scene["reading_chain"],
                    scene["effective_turns"],
                    json.dumps(scene["payload"], ensure_ascii=False),
                ),
            )
            for axis, names in scene["tags"].items():
                for name in names:
                    conn.execute(
                        "INSERT OR IGNORE INTO tags (axis, name) VALUES (?, ?)",
                        (axis, name),
                    )
                    tag_id = conn.execute(
                        "SELECT tag_id FROM tags WHERE axis = ? AND name = ?",
                        (axis, name),
                    ).fetchone()["tag_id"]
                    conn.execute(
                        "INSERT OR IGNORE INTO scene_tags (scene_id, tag_id) VALUES (?, ?)",
                        (scene["scene_id"], tag_id),
                    )
        conn.commit()
    finally:
        conn.close()


def search(filters: dict[str, list[str]]) -> list[dict]:
    active = {axis: names for axis, names in filters.items() if names}
    conn = connect()
    try:
        rows = conn.execute("SELECT * FROM scenes").fetchall()
        found = []
        for row in rows:
            tags = conn.execute(
                """
                SELECT tags.axis, tags.name
                FROM scene_tags
                JOIN tags ON tags.tag_id = scene_tags.tag_id
                WHERE scene_tags.scene_id = ?
                """,
                (row["scene_id"],),
            ).fetchall()
            by_axis: dict[str, set[str]] = {}
            for tag in tags:
                by_axis.setdefault(tag["axis"], set()).add(tag["name"])
            score = 0
            notes = []
            for axis, wanted in active.items():
                have = by_axis.get(axis, set())
                hit = [name for name in wanted if name in have]
                score += len(hit)
                if axis == "location" and hit and active.get("narrative_function"):
                    wanted_fn = set(active["narrative_function"])
                    if not (by_axis.get("narrative_function", set()) & wanted_fn):
                        notes.append("地点重合，叙事功能不合。不能因此判成同一场。")
                if not hit:
                    notes.append(f"{axis} 未命中：{'、'.join(wanted)}")
            if score <= 0:
                continue
            found.append(
                {
                    "scene_id": row["scene_id"],
                    "score": score,
                    "verification_status": row["verification_status"],
                    "location": row["location"],
                    "goal": row["goal"],
                    "action_chain": row["action_chain"],
                    "interactions": row["interactions"],
                    "reading_chain": row["reading_chain"],
                    "not_applicable_when": row["not_applicable_when"],
                    "tags": {axis: sorted(names) for axis, names in by_axis.items()},
                    "notes": notes,
                }
            )
        found.sort(key=lambda item: (-item["score"], item["scene_id"]))
        return found
    finally:
        conn.close()


def export_all() -> None:
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    conn = connect()
    try:
        scenes = conn.execute("SELECT * FROM scenes ORDER BY scene_id").fetchall()
        records = []
        for row in scenes:
            item = dict(row)
            tags = conn.execute(
                """
                SELECT tags.axis, tags.name
                FROM scene_tags JOIN tags ON tags.tag_id = scene_tags.tag_id
                WHERE scene_tags.scene_id = ?
                ORDER BY tags.axis, tags.name
                """,
                (row["scene_id"],),
            ).fetchall()
            item["tags"] = {}
            for tag in tags:
                item["tags"].setdefault(tag["axis"], []).append(tag["name"])
            item["payload"] = json.loads(row["payload_json"] or "{}")
            records.append(item)
        (EXPORT_DIR / "scenes.json").write_text(
            json.dumps(records, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        with (EXPORT_DIR / "scenes.csv").open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(
                handle,
                fieldnames=[
                    "scene_id",
                    "verification_status",
                    "location",
                    "scene_type",
                    "goal",
                    "effective_turns",
                    "tags",
                ],
            )
            writer.writeheader()
            for item in records:
                flat = []
                for axis, names in item["tags"].items():
                    flat.append(axis + ":" + "|".join(names))
                writer.writerow(
                    {
                        "scene_id": item["scene_id"],
                        "verification_status": item["verification_status"],
                        "location": item["location"],
                        "scene_type": item["scene_type"],
                        "goal": item["goal"],
                        "effective_turns": item["effective_turns"],
                        "tags": " ; ".join(flat),
                    }
                )
        lines = [
            "# 场景导出",
            "",
            "这些卡片的验证状态都是 DEMO。它们不是 B01–B08 的原文分析，不能写入正式章节。",
            "",
        ]
        for item in records:
            lines.append(f"## {item['scene_id']}｜DEMO")
            lines.append("")
            lines.append(f"- 地点：{item['location']}")
            lines.append(f"- 目标：{item['goal']}")
            lines.append(f"- 动作链：{item['action_chain']}")
            lines.append(f"- 互动：{item['interactions']}")
            lines.append(f"- 阅读过程：{item['reading_chain']}")
            lines.append(f"- 不适用：{item['not_applicable_when']}")
            lines.append("")
        (EXPORT_DIR / "scenes.md").write_text("\n".join(lines), encoding="utf-8")
    finally:
        conn.close()


def self_test() -> str:
    rebuild()
    export_all()
    cases = [
        (
            "按叙事功能检索「获得资源」",
            {"narrative_function": ["获得资源"]},
            ["DEMO-HOSP-LOOT", "DEMO-MART-LOOT"],
            ["DEMO-HOSP-RESCUE"],
        ),
        (
            "医院 + 获得资源",
            {"location": ["医院"], "narrative_function": ["获得资源"]},
            ["DEMO-HOSP-LOOT"],
            [],
        ),
        (
            "只按地点检索医院",
            {"location": ["医院"]},
            ["DEMO-HOSP-LOOT", "DEMO-HOSP-RESCUE"],
            ["DEMO-MART-LOOT"],
        ),
    ]
    report = [
        "# 演示检索自检",
        "",
        "范围：四条合成场景。不是参考书试拆，也不是章节执行区试运行。",
        "标签重叠只用来召回候选。正式匹配仍要看动作链、互动和阅读过程。",
        "",
    ]
    failures = []
    for title, filters, expect_present, expect_absent in cases:
        hits = search(filters)
        ids = [item["scene_id"] for item in hits]
        report.append(f"## {title}")
        report.append("")
        report.append("结果：")
        for item in hits:
            note = "；".join(item["notes"]) if item["notes"] else "无额外提醒"
            report.append(
                f"- {item['scene_id']}｜重叠 {item['score']}｜{item['verification_status']}｜{note}"
            )
            report.append(f"  动作链：{item['action_chain']}")
        missing = [scene_id for scene_id in expect_present if scene_id not in ids]
        leaked = [scene_id for scene_id in expect_absent if scene_id in ids]
        if missing or leaked:
            failures.append(title)
            report.append(f"- 自检失败。缺少 {missing}，不该出现 {leaked}。")
        else:
            report.append("- 召回符合这条演示断言。")
        if title.startswith("医院 +"):
            rescue = next((item for item in hits if item["scene_id"] == "DEMO-HOSP-RESCUE"), None)
            if rescue is None or not any("叙事功能不合" in note for note in rescue["notes"]):
                failures.append(title + " 功能提醒")
                report.append("- 自检失败。同地点不同功能时没有提醒。")
            else:
                report.append("- 医院救援仍在结果中，并标明功能不合。")
        report.append("")
    report.append("## 结论")
    report.append("")
    if failures:
        report.append("失败项：" + "、".join(failures))
    else:
        report.append(
            "演示检索能把「拿药」和「超市搬水」按功能召回到一起，也能把同为医院的救援场面标成功能不合。"
        )
        report.append("这只说明候选召回没有退化成纯标题匹配。流水线尚未用真实原文或测试大纲验证。")
    text = "\n".join(report) + "\n"
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(text, encoding="utf-8")
    if failures:
        raise SystemExit("demo retrieval self-test failed")
    return text


def main() -> None:
    parser = argparse.ArgumentParser(description="Survival novel scene database")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("rebuild")
    sub.add_parser("export")
    sub.add_parser("self-test")
    search_parser = sub.add_parser("search")
    search_parser.add_argument("--location", action="append", default=[])
    search_parser.add_argument("--function", action="append", default=[])
    search_parser.add_argument("--interaction", action="append", default=[])
    search_parser.add_argument("--disaster", action="append", default=[])
    search_parser.add_argument("--mechanism", action="append", default=[])
    args = parser.parse_args()
    if args.command == "rebuild":
        rebuild()
        print(DB_PATH)
    elif args.command == "export":
        export_all()
        print(EXPORT_DIR)
    elif args.command == "self-test":
        print(self_test())
    elif args.command == "search":
        hits = search(
            {
                "location": args.location,
                "narrative_function": args.function,
                "interaction": args.interaction,
                "disaster": args.disaster,
                "mechanism": args.mechanism,
            }
        )
        print(json.dumps(hits, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

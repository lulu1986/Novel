# -*- coding: utf-8 -*-
import json
from pathlib import Path
from collections import defaultdict

ROOT = Path(r"c:\Users\xiaol\Desktop\小说\沙尔克射门\流水线\reference_system")
TOOLS = Path(r"c:\Users\xiaol\Desktop\小说\沙尔克射门\流水线\tools")
DATA = json.loads((TOOLS / "_ingest_de_tmp.json").read_text(encoding="utf-8"))
MAPS = ROOT / "maps"
PLAN = ROOT / "planning"
MAPS.mkdir(exist_ok=True)
PLAN.mkdir(exist_ok=True)


def cat_of(tags, title):
    order = [
        "新人进入球队",
        "青训日常",
        "宿舍",
        "餐厅",
        "队友闲聊",
        "队友第一次注意主角",
        "前辈带新人",
        "教练观察",
        "教练和助理讨论",
        "教练组会议",
        "训练分组",
        "训练安排",
        "名单竞争",
        "训练后的评价",
        "俱乐部职业流程",
        "合同",
        "球探",
        "管理层",
        "媒体",
        "球迷",
        "家庭/生活互动",
        "比赛前",
        "比赛后",
        "更衣室",
        "替补席",
        "第一次正式比赛",
        "比赛机会决定",
        "接球",
        "转身",
        "直塞",
        "射门",
        "跑位",
        "对抗",
        "抢断",
        "反击",
        "高位逼抢",
        "禁区动作",
        "替补登场",
    ]
    for o in order:
        if o in tags:
            return o
    if any(k in title for k in ["射", "进球", "血战", "首秀", "绝杀", "帽子"]):
        return "正式比赛"
    if any(k in title for k in ["合同", "加盟"]):
        return "合同"
    if any(k in title for k in ["代言", "热搜", "日记"]):
        return "媒体" if "热搜" in title or "代言" in title else "生活场景"
    return "综合场外"


def payload(s):
    dlg = 2 if s["dialogue_paras"] >= 6 else 1 if s["dialogue_paras"] >= 2 else 0
    act = 2 if s["action_paras"] >= 8 else 1 if s["action_paras"] >= 3 else 0
    info = 2 if s["para_count"] >= 12 else 1
    emo = 1 if s["dialogue_paras"] else 0
    dec = 2 if any(t in s["tags"] for t in ["名单竞争", "比赛机会决定", "合同"]) else 0
    world = 2 if any(t in s["tags"] for t in ["媒体", "球迷", "管理层", "家庭/生活互动"]) else 1
    dur = 2 if s["para_count"] >= 15 else 1 if s["para_count"] >= 8 else 0
    cha = 1 if s["dialogue_paras"] else 0
    loads = {
        "action_load": min(3, act + (1 if "射门" in s["tags"] or "对抗" in s["tags"] else 0)),
        "interaction_load": min(3, dlg + 1 if dlg else 0),
        "information_load": info,
        "emotion_load": emo,
        "decision_load": dec,
        "world_load": world,
        "duration_load": dur,
        "character_load": cha,
    }
    score = sum(loads.values())
    return loads, min(24, score)


def complexity(s, loads):
    if s["para_count"] >= 25 and s["dialogue_paras"] >= 8:
        return "L4"
    if s["dialogue_paras"] >= 5 and s["para_count"] >= 12:
        return "L3"
    if s["para_count"] >= 8:
        return "L2"
    return "L1"


def dyn(s):
    if s["dialogue_paras"] >= 4:
        return "有连续对白。规划时必须回原文拆 Dialogue Dynamics，禁止只抽信息点。"
    return "对白少或无。以动作/旁白为主。"


def write_index(book, label, path, recs):
    lines = [
        f"# {book}_CHAPTER_INDEX_01_50｜{label} 第1—50章",
        "",
        "> 章级索引。真正选用时必须回原文，不能凭本表直接写正文。",
        "> 学习范围已读到第50章正文，不是只读标题。",
        "",
        f"- 来源文件：参考文章/{label}.txt",
        f"- 已覆盖：第1章—第50章（共{len(recs)}章）",
        f"- 主要 Scene Block 数：{sum(len(c['scenes']) for c in recs)}",
        "",
    ]
    for c in recs:
        heads = []
        for s in c["scenes"][:3]:
            if s["head"]:
                heads.append(s["head"][0][:40])
        core = " / ".join(x for x in [c.get("core_event", ""), c.get("core_event2", "")] if x)[:180]
        scenes = "；".join(f"{s['scene_id']}（{s['para_count']}段）" for s in c["scenes"])
        lines += [
            f"## 第{c['n']}章 {c['title']}",
            f"- 章节号：{c['n']}",
            f"- 章节标题：{c['title']}",
            f"- 核心事件：{core}",
            f"- 主要场景：{scenes}",
            f"- 比赛/场外：{c['match_off']}",
            f"- 主要人物关系：见该章 Scene Map 人物依赖。壳不可直接搬进本书。",
            f"- 是否适合当前西班牙人青训阶段：{c['youth_fit']}",
            f"- 高辨识度风险：{c['ident']}",
            f"- 推荐使用阶段：{c['rec_stage']}",
            f"- 原文位置：L{c['start_line']}–L{c['end_line']}｜约{c['para_count']}段 / {c['word_count']}字",
            f"- 场外标签：{'、'.join(c['tags'][:8]) if c['tags'] else '无'}",
            "",
        ]
    path.write_text("\n".join(lines), encoding="utf-8")


def write_scene_map(book, label, path, recs):
    lines = [
        f"# {book}_SCENE_BLOCK_MAP_01_50｜{label} 第1—50章 Scene Block",
        "",
        "> 每章已按正文自然段拆主要 Scene Block。Payload 为初估，选用必须回原文精读。",
        "> 本书无女主：家庭/女友/迷妹类默认不抽。",
        "",
    ]
    nsc = 0
    for c in recs:
        lines.append(f"## 第{c['n']}章 {c['title']}")
        lines.append("")
        for s in c["scenes"]:
            nsc += 1
            loads, score = payload(s)
            sid = s["scene_id"]
            title = (s["head"][0] if s["head"] else c["title"])[:28]
            category = cat_of(s["tags"], c["title"])
            rec_use = "场外替代候选" if c["match_off"] != "比赛" else "比赛辅助池 Match Auxiliary"
            if any(t in s["tags"] for t in ["家庭/生活互动"]) and any(
                k in "".join(s["head"]) for k in ["女", "老婆", "迷妹"]
            ):
                rec_use = "本书不抽（女主/家庭暧昧）"
            lines += [
                f"### {sid}",
                f"- source_book: {book}",
                f"- source_chapter: {c['n']}",
                f"- scene_id: {sid}",
                f"- scene_title: {title}",
                f"- scene_category: {category}",
                f"- start_position: {c['start_line']}",
                f"- end_position: {c['end_line']}",
                f"- core_function: {category}",
                f"- secondary_function: {'、'.join(s['tags'][1:4]) if len(s['tags'])>1 else '无'}",
                f"- characters: 原书人物，迁移时必须换成本书白名单",
                f"- interaction_type: {'双人/多人对白' if s['dialogue_paras']>=4 else '少对白/旁白推进'}",
                f"- scene_structure: 见原文。首句「{title}」",
                f"- dialogue_dynamics: {dyn(s)}",
                f"- action_load: {loads['action_load']}",
                f"- interaction_load: {loads['interaction_load']}",
                f"- information_load: {loads['information_load']}",
                f"- emotion_load: {loads['emotion_load']}",
                f"- decision_load: {loads['decision_load']}",
                f"- world_load: {loads['world_load']}",
                f"- duration_load: {loads['duration_load']}",
                f"- character_load: {loads['character_load']}",
                f"- scene_payload_score: {score}/24（初估）",
                f"- complexity_level: {complexity(s, loads)}",
                f"- estimated_paragraph_volume: {s['para_count']}",
                f"- estimated_word_volume: {s['word_count']}",
                f"- required_preconditions: 合法人物、合法信息来源、不抢本书未来剧情",
                f"- continuity_dependency: 依赖原书前序；迁移时切断原连续链",
                f"- adaptability: {'低' if c['ident']=='高' else '中'}",
                f"- identifiability_risk: {c['ident']}",
                f"- recommended_stage: {c['rec_stage']}",
                f"- recommended_use: {rec_use}",
                "",
            ]
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")
    return nsc


def write_catalog(d, e):
    buckets = defaultdict(list)

    def add(book, recs):
        for c in recs:
            for s in c["scenes"]:
                cat = cat_of(s["tags"], c["title"])
                buckets[cat].append(
                    f"- {s['scene_id']}｜{book}第{c['n']}章《{c['title']}》｜约{s['para_count']}段/{s['word_count']}字"
                )

    add("D", d)
    add("E", e)
    # known ABC pointers
    abc = {
        "青训日常": ["C12-S1 下午连续独练", "C13-S3 清晨独练"],
        "教练观察": ["C12-S5 夜里发现", "C13-S5 清晨再发现", "C11-S6 离开时发现加练"],
        "俱乐部职业流程": ["C11-S2 工作人员叫住/体检"],
        "教练和助理讨论": ["C14-S4 周末名单试探"],
        "餐厅": ["C12-S2 吃饭受阻"],
        "媒体": ["C13-S1/S2 论坛传播（本书第14章删除）"],
        "正式比赛": ["A 比赛主库；D/E 仅辅助"],
    }
    lines = [
        "# ABCDE_REFERENCE_CATALOG_01_50｜五书前50章场景导航",
        "",
        "> 只做索引。缺场景时先查本表，再回原文。",
        "> C 仍是节奏/容量锚。A 仍是比赛主参考。B/C/D/E 下场外。D/E 比赛进 Match Auxiliary。",
        "",
        "## 使用顺序（场外缺口）",
        "1. C 锚定章其他合法部分",
        "2. B",
        "3. D",
        "4. E",
        "5. C 其他兼容章",
        "6. A 场外",
        "",
    ]
    all_keys = list(abc.keys()) + [k for k in buckets if k not in abc]
    # unique preserve
    seen = []
    for k in list(abc.keys()) + sorted(buckets.keys()):
        if k not in seen:
            seen.append(k)
    for k in seen:
        lines.append(f"## {k}")
        for x in abc.get(k, []):
            lines.append(f"- ABC：{x}")
        for x in buckets.get(k, [])[:18]:
            lines.append(x)
        if len(buckets.get(k, [])) > 18:
            lines.append(f"- …另有 {len(buckets[k])-18} 条，见 D/E Scene Map")
        lines.append("")
    (MAPS / "ABCDE_REFERENCE_CATALOG_01_50.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    d, e = DATA["d"], DATA["e"]
    write_index("D", "天才中场，我入西班牙带飞世界杯", MAPS / "D_CHAPTER_INDEX_01_50.md", d)
    write_index("E", "足球球盲太子开局梭哈长传", MAPS / "E_CHAPTER_INDEX_01_50.md", e)
    nd = write_scene_map("D", "天才中场，我入西班牙带飞世界杯", MAPS / "D_SCENE_BLOCK_MAP_01_50.md", d)
    ne = write_scene_map("E", "足球球盲太子开局梭哈长传", MAPS / "E_SCENE_BLOCK_MAP_01_50.md", e)
    write_catalog(d, e)
    print("D scenes", nd, "E scenes", ne)


if __name__ == "__main__":
    main()

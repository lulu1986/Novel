# -*- coding: utf-8 -*-
"""Scan 参考 D《足球：我能看到每场必进球路线！》Ch1–200。升为必读并插入 Map D 列。"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _fill_ch1_200 import (  # type: ignore
    CRAFT_HINT,
    MODULE_TITLES,
    analyze_chapter,
    evidence_lines,
    load_lines,
    parse_chapters,
)

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "参考文章" / "足球：我能看到每场必进球路线！.txt"
OUT = ROOT / "参考模块数据库"
CHDIR = OUT / "chapters_craft"
MOD = OUT / "modules"
BOOK = "D"
BOOK_NAME = "必进球路线"
MAX_CH = 200
BAN_CH = {27, 28, 29, 30, 81}
DEFAULT_BAN = (
    "女主艾琳娜／综艺／女神；铜银金钻石箱；正文拿「进球成功率90%」当主语；"
    "场上喊卡名；喂饼给穆列尔当主菜；直播带货主播戏；2016 意甲原班当 2011 阿森纳"
)

OUR_TO_D: dict[int, str] = {
    1: "Ch1 替补登场＋漏洞视界开启（改射门线；禁概率％主语）",
    2: "Ch2 偏科天才／蒙的吧（误读喜剧）",
    3: "Ch1／Ch20 不可思议进球仪式（改公园）",
    4: "Ch6 食堂签约；Ch4 红牌危机试训",
    5: "Ch8 爆红全网",
    6: "Ch12 首次训练见面",
    7: "Ch13 天才与鬼才连线（改阿尔特塔喂、他打进）",
    8: "Ch15 食堂鸡胸肉损友",
    9: "Ch7 恶补足球知识（自己看片）",
    10: "Ch60 拆墙式犯规／对抗",
    11: "Ch7 恶补知识融进角度",
    12: "Ch5 处子秀奖励（改亨利直发；禁银卡箱）",
    13: "Ch2 偏科看台解算",
    14: "Ch5 技能卡仪式（改米尔纳停球）",
    15: "Ch26 媒体狂欢／金句",
    16: "Ch15 首发名单",
    17: "Ch18／Ch20 神之一脚＝进球就是一脚",
    18: "Ch21 这球够吹十年更衣室",
    19: "Ch7 恶补回放",
    20: "Ch8 爆红全网弹幕",
    21: "Ch82 金童奖数据露面",
    22: "Ch26 媒体标题快进",
    23: "Ch61 铁壁窒息封起脚",
    24: "Ch35 漏洞识别选路线（人的判断；禁％）",
    25: "Ch37 教练早就看出来（学嘴）",
    26: "Ch15 首发任务",
    27: "Ch33 盯防变捉迷藏（被针对半场）",
    28: "Ch36 回撤变身启动打进（改亨利）",
    29: "Ch3 三层直播弹幕",
    30: "Ch24 首秀即封神标题起哄（改公园亨利）",
    31: "Ch52 太子特训加练",
    32: "Ch84 发布会影帝（改温格侧面）",
    33: "Ch48 话要狂着说（对手放话）",
    34: "Ch41 滑倒的艺术／丑陋进球",
    35: "Ch64／Ch65 铁头／头球技能树（改克劳奇）",
    36: "Ch61 铁壁封角度",
    37: "Ch33 捉迷藏半场",
    38: "Ch63 漏洞出现（改中柱未进；系统不骗人但你完不成）",
    39: "Ch26 德波尔祝福式混采",
    40: "Ch8 舆论（禁综艺女主）",
    41: "Ch25 金卡天外飞仙（亨利满级仪式；禁箱）",
    42: "Ch46 钻石卡预告（改禁区外；禁箱）",
    43: "Ch36／Ch80 连续打进仪式",
    44: "Ch26 媒体涌来",
    45: "Ch49 身体恢复停练",
    46: "Ch45 换人保胜果",
    47: "Ch71 牛尾巴（改罗本急停内切）",
    48: "Ch84 发布会短场",
    49: "Ch21 锅不用背喜剧（捅空门）",
    50: "Ch13 连线对照（改宫市）",
    51: "Ch55 媒体预热旧东家",
    52: "Ch72 天神下凡打脸＋不庆祝层次",
    53: "Ch81 亚洲名片（禁女神）",
    54: "Ch84 发布会问答",
    55: "Ch64 轰裂客场（改利物浦抢点）",
    56: "Ch49 恢复／消耗",
    57: "Ch35 执行答案＝自己打进（反系统可借：不走最高％那条）",
    58: "Ch54 冠军之诺（改温格说好）",
    59: "Ch82 金童／进球数",
    60: "Ch10 都灵告别对照",
    61: "Ch80 神迹封王保住",
    62: "Ch82 数据定格改 14 球",
    63: "Ch89 华足烂摊子暗线",
    64: "Ch8 爆红被拍",
    65: "Ch12 训练职业课",
    66: "Ch67 老板手机被打爆询价",
    67: "Ch51 拉伊奥拉式埋线（卷一只邮件）",
    68: "Ch89 华足二次",
    69: "Ch48 话要狂金句",
    70: "Ch54 伯乐之诺",
    71: "Ch84 采访",
    72: "Ch54 信任",
    73: "Ch7 恶补下阶段",
    74: "Ch89 华足深度稿",
    75: "Ch46／皮尔洛任意球层（禁区外钩；禁箱）",
    76: "Ch6 签约他不问",
    77: "Ch51 经纪人第二次",
    78: "Ch21 更衣室玩笑",
    79: "Ch8 集锦弹幕",
    80: "Ch90 银狐野心钩（改足协管控）",
}

# B 只借误点／线路可视化改射门／人的判断／误解喜剧；禁传球屠榜／助攻帽／油炸丸子当主菜
OUR_TO_B: dict[int, str] = {
    1: "Ch1 系统开启误点（本书误点到射门；禁点传球）",
    2: "Ch2 蒙了一个（改蒙了一脚进球）",
    3: "Ch20 金色线路（改射门线）",
    4: "Ch6 食堂签约层次",
    5: "Ch13 忽然就火了",
    6: "Ch43 一线队报道",
    7: "Ch8 训练被看光",
    8: "Ch47 谁能比我惨（改张伯伦扑空）",
    9: "Ch12 训练值／自己加练",
    10: "Ch23 贴身防守被冻",
    11: "Ch31 疯狂训练看盘",
    12: "Ch12 新希望任务",
    13: "Ch19 这就要上场（看台）",
    14: "Ch12 训练获卡层次（改米尔纳；禁箱）",
    15: "Ch29 体坛周报专访",
    16: "Ch19 首秀紧张",
    17: "Ch21 一球成名（改两球；禁65米吊射主菜）",
    18: "Ch26 更衣室最耀眼",
    19: "Ch11 被看光独处",
    20: "Ch28 轰动国内",
    21: "Ch62 进球纪录露面",
    22: "Ch28 国内转播两派",
    23: "Ch23 被冻结半场",
    24: "Ch82 线路新用法（人的判断选射门线）",
    25: "Ch56 被误会学嘴",
    26: "Ch32 进入主力",
    27: "Ch23 贴身半场",
    28: "Ch35 技惊四座（改抽射打进）",
    29: "Ch33 第一次转播三轨",
    30: "Ch26 外号层次（改公园亨利）",
    31: "Ch31 疯狂训练验货",
    32: "Ch4 老杰斯后台侧面（改温格）",
    33: "Ch10 劳尔期待放话（改对手主帅）",
    34: "Ch55 谁能比我惨丑陋",
    35: "Ch68 装备宝箱层次（改克劳奇直发；禁箱）",
    36: "Ch81 战术大师封线路",
    37: "Ch23 冻结半场",
    38: "Ch82 线路新用法（改中柱）",
    39: "Ch29 专访值得被针对",
    40: "Ch28 国内被压",
    41: "Ch50 完美搭档卡仪式（改亨利满级；禁箱）",
    42: "Ch20 金色线路预告（改禁区外）",
    43: "Ch21 一球成名仪式",
    44: "Ch57 吐血体坛涌来",
    45: "Ch31 加练",
    46: "Ch56 举手／消耗误会",
    47: "Ch5 技惊（改急停内切起脚；禁传球主菜）",
    48: "Ch44 马加特战术讲解（改温格短场）",
    49: "Ch47 谁能比我惨喜剧",
    50: "Ch66 炎国双子星（改宫市；禁传球连线）",
    51: "Ch70 弗格森拼图前瞻（改切尔西）",
    52: "Ch86 血洗打脸（改自己打进；禁助攻帽）",
    53: "Ch45 天下足球话题",
    54: "Ch29 专访绕开场外",
    55: "Ch79 穿云箭（改抢点破门）",
    56: "Ch56 消耗误会",
    57: "Ch82 线路新用法自己走（反系统）",
    58: "Ch54 养鱼战术（改温格说好）",
    59: "Ch62 纪录露面",
    60: "Ch16 耐得住寂寞送别",
    61: "Ch85 比赛没结束（改保住前四）",
    62: "Ch62 纪录定格改 14 球",
    63: "Ch28 国内暗线",
    64: "Ch31 加练被拍",
    65: "Ch16 职业课",
    66: "Ch70 曼联询价（改皇马；他回没学会）",
    67: "Ch71 门德斯甩卖（卷一只邮件）",
    68: "Ch57 体坛二次",
    69: "Ch87 世界上最好（改金句；禁传球最好）",
    70: "Ch44 战术讲解收束",
    71: "Ch29 采访",
    72: "Ch74 对你算什么（改信任只谈踢球）",
    73: "Ch12 训练备战",
    74: "Ch28 深度稿",
    75: "Ch20 金色线路钩（禁区外）",
    76: "Ch30 合约签订他不问",
    77: "Ch71 第二次电话",
    78: "Ch64 这兄弟能处（改球衣）",
    79: "Ch28 集锦国内",
    80: "Ch70 弗格森拼图钩（改足协管控）",
}

OUR_TO_C: dict[int, str] = {
    1: "Ch1 禁足／睁眼看世界（开局困境＋能力认知）",
    2: "Ch1 面板／能力认知",
    3: "Ch2 这一脚有点东西（改公园）",
    4: "Ch3 留队机会＋Ch7 看到价值（名帅相中）",
    5: "Ch14 华国球员舆论炸",
    6: "Ch21 一线队报道更衣室",
    7: "Ch2／Ch7 训练认可",
    8: "Ch8 凭什么又是他（改张伯伦）",
    9: "Ch37 加练三人组看片",
    10: "Ch35 被封杀挡路",
    11: "Ch4 废物不可能成为天才（看盘）",
    12: "Ch4 新天赋任务",
    13: "Ch16 人群一抹红看台",
    14: "Ch5 新天赋获卡（改米尔纳；禁贝莱隆短传主菜）",
    15: "Ch15 高潜力评分混采",
    16: "Ch9 再度首发紧张",
    17: "Ch23 技惊四座替补",
    18: "Ch8 更衣室凭什么",
    19: "Ch4 废物独处",
    20: "Ch24 彻底火了",
    21: "Ch15 评分露面",
    22: "Ch41 能挡住的只有足协",
    23: "Ch32 我们有信心防住",
    24: "Ch19 位置摆清楚（人的判断；禁核心踢法）",
    25: "Ch37 加练三人组学嘴",
    26: "Ch9 再度首发",
    27: "Ch32 防住半场",
    28: "Ch28 帽子戏法（改两球）",
    29: "Ch27 历史一刻三轨",
    30: "Ch30 定义时代外号（改公园亨利）",
    31: "Ch37 加练验货",
    32: "Ch36 不能拿成绩赌年轻人（温格侧面）",
    33: "Ch32 有信心防住放话",
    34: "Ch8 凭什么丑陋喜剧",
    35: "Ch5 新天赋（改克劳奇头球；禁短传天赋）",
    36: "Ch32 防住铺垫",
    37: "Ch35 被封杀半场",
    38: "Ch54 能看到扑不到（改中柱）",
    39: "Ch15 混采",
    40: "Ch41 足协暗线",
    41: "Ch15 92 评分仪式（改亨利满级）",
    42: "Ch43 世界波预告",
    43: "Ch43 世界波梅开二度",
    44: "Ch41 足协挡路涌来",
    45: "Ch37 加练停练",
    46: "Ch39 需要出场时间举手",
    47: "Ch54 极致角度（改急停内切）",
    48: "Ch7 看到价值短场",
    49: "Ch8 凭什么喜剧",
    50: "Ch48 天才能进球（改宫市；禁让队友进球主菜）",
    51: "Ch32 前瞻",
    52: "Ch28／Ch62 打脸",
    53: "Ch51 超级小妖话题",
    54: "Ch15 发布会",
    55: "Ch54 角度碾压（改抢点）",
    56: "Ch37 消耗",
    57: "Ch54 自己打进",
    58: "Ch36 温格说好",
    59: "Ch15 数据露面",
    60: "Ch47 B 队句号送别",
    61: "Ch65 爆发保住",
    62: "Ch15 评分定格改 14 球",
    63: "Ch41 足协二次",
    64: "Ch37 加练被拍",
    65: "Ch37 职业课",
    66: "Ch45 非卖品询价",
    67: "Ch22 英超机会邮件（卷一只埋线）",
    68: "Ch41 二次抹黑",
    69: "Ch27 历史一刻金句",
    70: "Ch36 伯乐收束",
    71: "Ch81 实力标准采访",
    72: "Ch36 信任",
    73: "Ch37 下阶段盘",
    74: "Ch41 深度稿",
    75: "Ch43 世界波钩",
    76: "Ch11 第一笔合同他不问",
    77: "Ch22 第二次机会",
    78: "Ch37 更衣室玩笑",
    79: "Ch80 必须转播弹幕",
    80: "Ch80 必须转播／足协钩",
}

D_EXTRA = [
    ("M01_比赛", "漏洞/必进路径", ["漏洞", "必进", "进球概率", "最佳路径"]),
    ("M11_系统叮获卡", "球星卡揭示", ["技能卡", "金卡", "钻石卡", "球星卡"]),
    ("M13_直播解说", "直播弹幕三轨", ["直播间", "弹幕", "解说"]),
]


def meta_for(num: int, title: str) -> dict[str, str]:
    if num in BAN_CH or any(k in title for k in ("女明星", "桃色", "女神", "综艺")):
        return {"fn": title, "borrow": "—", "ban": "全书禁抽女主／综艺"}
    return {
        "fn": (title or "无题").strip("“”")[:40],
        "borrow": "漏洞框改射门线；卡融入改亨利／米尔纳／克劳奇／罗本；禁％和箱",
        "ban": DEFAULT_BAN,
    }


def analyze_d(ch: dict) -> list[dict]:
    entries = analyze_chapter(ch, BOOK)
    text = ch["text"]
    have = {e["module"] for e in entries}
    for mid, tag, keys in D_EXTRA:
        if mid in have:
            continue
        if not any(k in text for k in keys):
            continue
        ev = evidence_lines(text, keys, 2)
        if not ev:
            continue
        entries.append(
            {
                "module": mid,
                "tag": tag,
                "book": BOOK,
                "ch": ch["num"],
                "ch_title": ch["title"],
                "start_line": ch["start_line"],
                "hit_score": sum(text.count(k) for k in keys),
                "evidence": ev,
                "craft": CRAFT_HINT[mid],
                "write_hint": f"参考D第{ch['num']}章《{ch['title']}》；漏洞改射门线。禁箱、禁％主语、禁女主。",
            }
        )
        have.add(mid)
    meta = meta_for(ch["num"], ch["title"])
    for e in entries:
        e["function"] = meta["fn"]
        e["borrow"] = meta["borrow"]
        e["ban"] = meta["ban"]
    return entries


def append_module_d(all_by_module: dict[str, list[dict]]) -> None:
    marker = "# 章级精读入库（D 必进球路线 Ch1—200）"
    for mid in MODULE_TITLES:
        entries = sorted(all_by_module.get(mid, []), key=lambda e: e["ch"])
        path = MOD / f"{mid}.md"
        if not path.exists():
            continue
        old = path.read_text(encoding="utf-8")
        cut = old.find(marker)
        if cut >= 0:
            cut2 = old.rfind("---", 0, cut)
            old = old[: cut2 if cut2 >= 0 else cut].rstrip() + "\n"
        if not entries:
            path.write_text(old, encoding="utf-8")
            continue
        section = [
            "",
            "---",
            "",
            marker + f" · {mid}",
            "",
            f"> 共 {len(entries)} 条。编号 `D{mid[:3]}-CH-章号`。**必读。** 漏洞框改射门线。禁箱／％主语／女主。",
            "",
        ]
        for e in entries:
            eid = f"D{mid[:3]}-CH-{e['ch']:03d}"
            section += [
                f"## {eid}",
                f"- **来源**：参考D 第{e['ch']}章《{e['ch_title']}》（约 L{e['start_line']}）",
                f"- **场景标签**：{e['tag']}",
                f"- **章功能**：{e.get('function') or '—'}",
                f"- **可借**：{e.get('borrow') or e['craft']}",
                f"- **禁借**：{e.get('ban') or DEFAULT_BAN}",
                f"- **证据句（禁粘贴）**：{' ｜ '.join(e['evidence'])}",
                f"- **本书已用章**：—",
                "",
            ]
        path.write_text(old.rstrip() + "\n" + "\n".join(section), encoding="utf-8")


def write_jingdu(chapters: list[dict], payloads: list[dict]) -> None:
    lines = [
        "# 精读 D ·《足球：我能看到每场必进球路线！》（汀洲李公子 · 1–200）· 必读",
        "",
        "> 路径：`参考文章/足球：我能看到每场必进球路线！.txt`  ",
        "> 六维长文已有：`写作素材分析_足球我能看到每场必进球路线.txt`（文笔／基因／危机／秘密／爽点／独特元素）。**本文件＝必读对照＋卡改挂。**  ",
        "> JSON：`chapters_craft/D/Chxxx.json`。写本书每章必须读 Map 对应 D 章 txt。",
        "",
        "## 维度一 · 文笔",
        "",
        "系统框嵌入叙事（目标／状态／触发／路径）。本书改成**射门线**，触发写人话，**禁止**「进球概率：87%」当正文主语。  ",
        "进球用短音节：砰、角度、门将慢半拍、入网——拆段写，勿堆四个感叹号。  ",
        "赛后用【标题】列表快进，禁「有人说」连环转述。  ",
        "三轨：场上框 → 解说 → 弹幕。女主／综艺轨删除。",
        "",
        "## 维度二 · 设定基因",
        "",
        "不是万能强化，是**局部侦察**：看见漏洞＋怎么触发，执行靠自己属性。Ch1 第二球 20% 头球没进、倒地赚点球——系统不骗人，你不一定完成。本书 Ch38 中柱用这一层。  ",
        "偏科：射门方向、其余垃圾。外界解读成「前锋嗅觉」。对齐本书开局射门 58／对抗 44，Ch3 后射门 76。  ",
        "前世设计师／观察力 ＝ 本书前世体育老师只作球商理由，不写家访。",
        "",
        "## 维度三 · 危机",
        "",
        "体能枯竭（Ch46 举手）；队友浪费机会（改成自己打进，不写喂饼被浪费）；针对性防守升级（铁壁／捉迷藏）；卡冷却（本书无冷却数字，写腿酸）；舆论。",
        "",
        "## 维度四 · 系统／卡（改挂本书四张）",
        "",
        "| D 卡 | 挂本书 | 禁 |",
        "|------|--------|---|",
        "| 漏洞视界＋路径％ | 射门线；可看见但不打（反系统） | ％当主语 |",
        "| 因扎吉越位感知 | 影锋无球站位（亨利层） | 场上喊因扎吉 |",
        "| 阿德里亚诺帝王冲撞 | 对抗课半步；非主菜 | 场上喊阿德里亚诺 |",
        "| 伊布任意姿态打进 | 亨利门前冷静＋非常规进球 | 箱／金卡光芒清单 |",
        "| 小罗牛尾巴 | 罗本急停内切 | 桑巴诗意 |",
        "| 皮尔洛任意球落点 | Ch42／75 禁区外 | 卷一当身份 |",
        "| 巴蒂斯图塔重炮 | 单场高光／卷二 | 夺亨利主菜 |",
        "| 卡萨诺短传创意 | 不借主菜 | 传球屠榜 |",
        "| 头球技能树 | 克劳奇二阶 | 一米七五暴扣游戏腔 |",
        "",
        "卡揭示仪式可借：光芒 → 名字 → 一句「可惜……」缺口 → 体感。本书无箱，改「获得×阶技能卡」。",
        "",
        "## 维度五 · 爽点",
        "",
        "连续进球量级升级；语言放话与进球交替；对手视角崩溃（博努奇捉迷藏、门将工伤耳朵）。帽子戏法拆成每球一拍，勿三球流水账。",
        "",
        "## 维度六 · 独特元素",
        "",
        "量化视觉装置改射门线；体能是使用成本；解说第三方层；对手有灵魂。商业线卷一走俱乐部商务，禁个人经纪人深谈。",
        "",
        "**禁抽**：Ch27–30 综艺女明星、Ch81 女神；钻石／金／银箱。",
        "",
        "## 本书 Ch1–80 ← D 章",
        "",
        "| 本书 | 借 D 哪一章 |",
        "|------|-------------|",
    ]
    for n in range(1, 81):
        lines.append(f"| Ch{n} | {OUR_TO_D.get(n, '—')} |")
    lines += [
        "",
        "## D 逐章目录（扫描）",
        "",
        "| D | 标题 | 行 | 字数 | 模块 |",
        "|---|------|----|------|------|",
    ]
    by_ch = {p["chapter"]: p for p in payloads}
    for ch in chapters:
        p = by_ch[ch["num"]]
        mods = ",".join(x[1:3] for x in p["modules_hit"]) or "—"
        title = ch["title"].replace("|", "/")
        flag = "禁抽" if ch["num"] in BAN_CH else ""
        lines.append(
            f"| {ch['num']} | {title} | L{ch['start_line']} | {ch['chars']} | {mods} {flag} |"
        )
    path = OUT / "精读_D_必进球路线.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote", path)


def insert_d_column() -> None:
    path = ROOT / "章节功能Map.md"
    text = path.read_text(encoding="utf-8")
    # headers
    text = text.replace(
        "| 本书 | 核心功能（为什么对应） | A（国足开除） | B（满级传球） | C（点满球王） | E（球盲太子·必读） | F（阿德里亚诺·选读） |",
        "| 本书 | 核心功能（为什么对应） | A（国足开除） | B（满级传球） | C（点满球王） | D（必进路线·必读） | E（球盲太子·必读） | F（阿德里亚诺·必读） |",
    )
    text = text.replace(
        "|------|------------------------|---------------|---------------|---------------|---------------------|---------------------|",
        "|------|------------------------|---------------|---------------|---------------|---------------------|---------------------|---------------------|",
    )
    text = text.replace(
        "| 本书 | 核心功能 | A | B | C | E（必读） | F（选读） |",
        "| 本书 | 核心功能 | A | B | C | D（必读） | E（必读） | F（必读） |",
    )
    text = text.replace(
        "|------|----------|---|---|---|-----------|-----------|",
        "|------|----------|---|---|---|-----------|-----------|-----------|",
    )
    out = []
    for line in text.splitlines():
        if line.startswith("| **Ch") and line.count("|") == 8:
            parts = line.split("|")
            # '', Ch, core, A, B, C, E, F, ''
            m = re.match(r"\s*\*\*Ch(\d+)\*\*", parts[1])
            dcell = OUR_TO_D.get(int(m.group(1)), "—") if m else "—"
            parts = parts[:6] + [f" {dcell} "] + parts[6:]
            line = "|".join(parts)
        out.append(line)
    text = "\n".join(out) + "\n"
    path.write_text(text, encoding="utf-8")
    print("inserted D column")
    fill_bc_cells(path)


def _needs_chapter_fill(cell: str) -> bool:
    s = cell.strip()
    if s in ("—", "-", "", "D 漏洞框"):
        return True
    if "D 漏洞框" in s:
        return True
    if re.search(r"Ch\s*\d+", s):
        return False
    return True


def fill_bc_cells(path: Path) -> None:
    """B/C 无章号或破折号 → 写入必读对照章。"""
    out = []
    n_b = n_c = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("| **Ch") and line.count("|") == 9:
            parts = line.split("|")
            m = re.match(r"\s*\*\*Ch(\d+)\*\*", parts[1])
            if m:
                n = int(m.group(1))
                if _needs_chapter_fill(parts[4]):
                    parts[4] = f" {OUR_TO_B.get(n, '—')} "
                    n_b += 1
                if _needs_chapter_fill(parts[5]):
                    parts[5] = f" {OUR_TO_C.get(n, '—')} "
                    n_c += 1
                line = "|".join(parts)
        out.append(line)
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"filled B={n_b} C={n_c} empty cells")


def main() -> None:
    CHDIR.mkdir(parents=True, exist_ok=True)
    print("Loading", SRC)
    lines = load_lines(SRC)
    chapters = parse_chapters(lines, MAX_CH)
    print("parsed", len(chapters))
    have = {c["num"] for c in chapters}
    missing = [i for i in range(1, MAX_CH + 1) if i not in have]
    if missing:
        print("missing", missing[:15], "n=", len(missing))

    book_dir = CHDIR / BOOK
    book_dir.mkdir(exist_ok=True)
    all_by_module: dict[str, list[dict]] = defaultdict(list)
    payloads = []
    for ch in chapters:
        meta = meta_for(ch["num"], ch["title"])
        entries = analyze_d(ch)
        payload = {
            "book": BOOK,
            "book_name": BOOK_NAME,
            "chapter": ch["num"],
            "title": ch["title"],
            "start_line": ch["start_line"],
            "end_line": ch["end_line"],
            "chars": ch["chars"],
            "function": meta["fn"],
            "borrow": meta["borrow"],
            "ban": meta["ban"],
            "modules_hit": [e["module"] for e in entries],
            "entries": entries,
        }
        (book_dir / f"Ch{ch['num']:03d}.json").write_text(
            json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        for e in entries:
            all_by_module[e["module"]].append(e)
        payloads.append(payload)
        if ch["num"] % 50 == 0:
            print(f"  D Ch{ch['num']} hits={len(entries)}")

    (book_dir / "_summary.json").write_text(
        json.dumps(
            {
                "book": BOOK,
                "name": BOOK_NAME,
                "path": "参考文章/足球：我能看到每场必进球路线！.txt",
                "chapters": len(chapters),
                "missing": missing,
                "total_entries": sum(len(p["entries"]) for p in payloads),
                "note": "必读。漏洞改射门线。禁箱/％主语/女主。",
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    idx_path = CHDIR / "chapter_index.csv"
    old_rows = []
    if idx_path.exists():
        old_rows = [r for r in idx_path.read_text(encoding="utf-8-sig").splitlines() if r.strip()]
        old_rows = [r for r in old_rows if not r.startswith("D,")]
    if not old_rows:
        old_rows = ["书,章,标题,起始行,字数,命中模块数,模块列表"]
    for p in payloads:
        title = p["title"].replace(",", "，")[:40]
        mods = ",".join(e["module"][:3] for e in p["entries"])
        old_rows.append(
            f"{BOOK},{p['chapter']},{title},L{p['start_line']},{p['chars']},{len(p['entries'])},{mods}"
        )
    idx_path.write_text("\n".join(old_rows) + "\n", encoding="utf-8-sig")

    append_module_d(all_by_module)
    write_jingdu(chapters, payloads)
    insert_d_column()
    print("DONE D", {k: len(v) for k, v in all_by_module.items() if v})


if __name__ == "__main__":
    main()

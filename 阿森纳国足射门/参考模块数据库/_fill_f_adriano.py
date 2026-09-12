# -*- coding: utf-8 -*-
"""Scan 参考 F《国青让我滚，我觉醒阿德里亚诺》Ch1–200 → craft JSON + 精读 + Map F 列。
口径同 A/B/C（前200章）。不覆盖 A/B/C/E 精读段。
"""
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
SRC = ROOT / "参考文章" / "国青让我滚，我觉醒阿德里亚诺.txt"
OUT = ROOT / "参考模块数据库"
CHDIR = OUT / "chapters_craft"
MOD = OUT / "modules"
BOOK = "F"
BOOK_NAME = "阿德里亚诺"
MAX_CH = 200

# 本书无女主：这些章号禁抽（前200内）
BAN_CH = {137, 138, 181, 182, 199, 204, 205, 206, 225, 226, 227, 228}

DEFAULT_BAN = (
    "阿德里亚诺模板名场上喊；亨克/德布劳内/库尔图瓦原桥当2011阿森纳；"
    "夏国国名（本书华国）；射人脸报复；看台种族歧视骂；作者催更PS；女主/维密/相亲"
)

# F 源书章 → 功能（未列出的用标题自动生成）
F_CRAFT: dict[int, dict[str, str]] = {
    1: {"fn": "国青索贿扫地＋绝望绑定＋重炮前锋模板", "borrow": "办公室拒交钱→除名绝望→系统绑定→面板刺痛；任务：用前锋身份引起关注", "ban": DEFAULT_BAN},
    2: {"fn": "老帅试训一脚定身份", "borrow": "标志盘试训；一脚让名帅改口要前锋", "ban": DEFAULT_BAN + "；球踢报废的卡通夸张慎用"},
    3: {"fn": "青训学院报到", "borrow": "新东家宿舍/训练场第一天发虚", "ban": DEFAULT_BAN},
    4: {"fn": "门将损友报到", "borrow": "更衣室找柜子；年轻门将打趣", "ban": "库尔图瓦原名当2011队友"},
    5: {"fn": "深厚友谊食堂/训练损", "borrow": "损友拌嘴一层即走", "ban": DEFAULT_BAN},
    6: {"fn": "系统任务发布（比赛进球）", "borrow": "叮→任务要求进球→失败解绑压力", "ban": DEFAULT_BAN},
    7: {"fn": "左脚抽射破门＋看台喊名＋不庆祝抱球跑回中圈", "borrow": "起脚巨响→门将僵住→看台从骂转喊名字；打完不庆祝往中圈跑", "ban": "风风风口号原搬；射人脸"},
    8: {"fn": "加练日常／快活代价", "borrow": "赛后续踢＋加练体感累", "ban": "加练当场属性跳满"},
    9: {"fn": "维埃里头槌模板", "borrow": "获卡→头球争顶加练蹭皮", "ban": "场上喊维埃里"},
    10: {"fn": "经纪人进场", "borrow": "经纪人邮件/见面谈合同，短", "ban": "拉伊奥拉原名；卷一无个人经纪人深谈"},
    11: {"fn": "年轻中锋对照", "borrow": "队内前锋对照一句", "ban": "卢卡库原名当2011阿森纳"},
    12: {"fn": "看台再喊名字三轨", "borrow": "场上进球→看台→教练席反应链", "ban": "风风风原搬"},
    13: {"fn": "合约更新谈判", "borrow": "数字/年限；本人不在桌上喊号", "ban": DEFAULT_BAN},
    14: {"fn": "伊布式支点对照", "borrow": "训练学支点／背身（改抢点射门）", "ban": "伊布原桥"},
    15: {"fn": "版本答案（射手定位）", "borrow": "媒体/教练认他是进球点", "ban": "版本答案金句原搬"},
    16: {"fn": "老举手换人", "borrow": "体力槽举手；喜剧短", "ban": "电报举手换人"},
    17: {"fn": "东方大炮外号＋重炮", "borrow": "禁区外重炮仪式；外号一句带过勿开会", "ban": "东方大炮写进本书（改公园亨利）"},
    18: {"fn": "主力之争", "borrow": "名单边缘焦虑；用进球说话", "ban": "更衣室开谁主力主题会"},
    19: {"fn": "公关形象／发布会", "borrow": "完整问答；绕开场外", "ban": DEFAULT_BAN},
    20: {"fn": "食堂食物争吵", "borrow": "食堂损友挨坐", "ban": DEFAULT_BAN},
    21: {"fn": "联赛客场进球", "borrow": "客场抽射破门反应链", "ban": "根特原桥当英超"},
    22: {"fn": "战术调整封起脚点", "borrow": "对手改防；训练换怎么起脚", "ban": DEFAULT_BAN},
    23: {"fn": "最佳球员数据露面", "borrow": "媒体报进球数；更衣室一句损", "ban": "助攻榜收束"},
    24: {"fn": "商务豪车换气", "borrow": "—", "ban": "法拉利炫富主戏；本书17岁勿炫"},
    25: {"fn": "互联网两派", "borrow": "国内论坛标题＋完整跟帖两派", "ban": "有人说连环转述"},
    26: {"fn": "家里人看球震撼", "borrow": "国内亲友一层即可（勿写成女主）", "ban": "震撼我妈金句；勿展开家庭伦理长戏"},
    27: {"fn": "出发欧洲", "borrow": "机场／落地发虚", "ban": DEFAULT_BAN},
    28: {"fn": "杀人诛心舆论", "borrow": "媒体诛心标题；本人不接长采访", "ban": "杀人诛心金句原搬"},
    29: {"fn": "你好点名报到", "borrow": "更衣室第一次被喊对名字", "ban": DEFAULT_BAN},
    30: {"fn": "球员的一天（看片/恢复/加练）", "borrow": "一天日程一个具体场面收", "ban": "日程清单流水账"},
    31: {"fn": "贡献还不够（混采憋屈）", "borrow": "进了球仍被说不够；混采短答", "ban": DEFAULT_BAN},
    32: {"fn": "无声控诉／帖子被压", "borrow": "国内舆论被删／被压一层暗线", "ban": "夏国足协原名"},
    33: {"fn": "香饽饽询价", "borrow": "报纸询价→本人还有没学会", "ban": "更衣室开转会发布会"},
    34: {"fn": "顶肋下踩脚面肉搏", "borrow": "对抗体感写肩髋脚面；下一脚仍要打进", "ban": DEFAULT_BAN},
    35: {"fn": "炸弹要爆被针对", "borrow": "赛前放话要封他射门", "ban": DEFAULT_BAN},
    36: {"fn": "漫长被限制半场", "borrow": "平淡来回压缩；封死起脚点", "ban": "分钟战报"},
    37: {"fn": "家人／朋友来看球", "borrow": "看台熟人一层（改球迷不写女主）", "ban": "女主看台"},
    38: {"fn": "他们真好换气", "borrow": "队友拍肩短", "ban": DEFAULT_BAN},
    39: {"fn": "悬念终结进球", "borrow": "关键进球做透一层爽点", "ban": DEFAULT_BAN},
    40: {"fn": "天王山大战前瞻＋进球", "borrow": "大战压缩平淡、拉长进球", "ban": DEFAULT_BAN},
    41: {"fn": "最后三场消耗", "borrow": "连续作战疲劳", "ban": DEFAULT_BAN},
    42: {"fn": "我们能在一个队踢球吗", "borrow": "对照队友去向；不问转会主题会", "ban": DEFAULT_BAN},
    43: {"fn": "赛季评估报告数据收束", "borrow": "进球数定格；下一目标一句", "ban": "助攻王"},
    44: {"fn": "休赛期加练", "borrow": "休赛加练一个动作", "ban": DEFAULT_BAN},
    45: {"fn": "年轻中场对照", "borrow": "—", "ban": "埃里克森原名2011阿森纳"},
    46: {"fn": "又是比利时人换气", "borrow": "国籍扎堆玩笑一句走", "ban": DEFAULT_BAN},
    47: {"fn": "顶牛对抗", "borrow": "头球／身体顶牛", "ban": DEFAULT_BAN},
    48: {"fn": "博格坎普停球卡", "borrow": "获卡挡板加练（改米尔纳停球层次）", "ban": "场上喊博格坎普"},
    49: {"fn": "新联赛首秀", "borrow": "首秀紧张→一脚打进或未进", "ban": "荷甲当英超"},
    50: {"fn": "带走苏亚雷斯式对位", "borrow": "对位前锋互进；赛后可沉默握手", "ban": "苏牙咬人梗乱用"},
    55: {"fn": "龙腾一脚惊雷（禁区外重炮）", "borrow": "禁区外重炮：助跑→触球→门将扑不到→看台静", "ban": "龙腾惊雷文言金句；卷一远射勿当身份可作单场高光"},
    56: {"fn": "东方重炮惊艳圣西罗", "borrow": "客场豪门球场进球仪式", "ban": "东方重炮外号写进本书"},
    57: {"fn": "新合同不要签", "borrow": "询价／续约本人推脱还有没学会", "ban": DEFAULT_BAN},
    60: {"fn": "这么疼吗伤病", "borrow": "真伤队医；冰袋仅真伤", "ban": "神医秒好"},
    63: {"fn": "下次试着往门里踢（打飞喜剧）", "borrow": "抽射打飞／打人；队友可乐起哄", "ban": "射人脸当爽点"},
    66: {"fn": "他咬我呀", "borrow": "对手小动作；赛后可沉默", "ban": "咬人戏主菜"},
    70: {"fn": "足球突然变得简单（卡满级体感）", "borrow": "脚上听话了；全队停半拍", "ban": "面板主语抬上去"},
    76: {"fn": "蝎子摆尾非常规打进", "borrow": "非常规部位打进；解说愣", "ban": "蝎子摆尾金句"},
    77: {"fn": "金童奖数据压场", "borrow": "奖项／榜次媒体一句", "ban": "金童奖时代错乱硬写进2011"},
    80: {"fn": "完败被针对", "borrow": "输球压缩；混采短", "ban": DEFAULT_BAN},
    82: {"fn": "德比打脸", "borrow": "德比进球不庆祝可借", "ban": DEFAULT_BAN},
    83: {"fn": "欢迎回家旧地", "borrow": "旧东家／旧地一层气氛", "ban": "亨克回家当切尔西原搬"},
    84: {"fn": "帽子戏法", "borrow": "一场多球；每球反应链分开写", "ban": "卷三球流水账"},
    104: {"fn": "无比信任伯乐", "borrow": "教练一句信任落到踢球", "ban": "教女／煽情"},
    114: {"fn": "队内打赌", "borrow": "赌进球功能饮料层次", "ban": "赌钱／女主赌饭"},
    116: {"fn": "绝杀", "borrow": "补时打进拉长利害", "ban": DEFAULT_BAN},
    123: {"fn": "新闻发布会", "borrow": "完整问答", "ban": DEFAULT_BAN},
    131: {"fn": "联赛首秀", "borrow": "新舞台首秀紧张", "ban": "西甲当英超"},
    133: {"fn": "联赛首球仪式", "borrow": "首球：起脚→进→看台→自己反应", "ban": DEFAULT_BAN},
    161: {"fn": "把球给我（要球打进）", "borrow": "当场要球自己打进＝反系统可借层", "ban": "空当预约下次再传"},
}

# 本书 Ch1–80 ← F
OUR_TO_F: dict[int, str] = {
    1: "Ch1 国青索贿扫地＋觉醒重炮（改亨利误点；禁阿德里亚诺名）",
    2: "Ch6 任务：真正比赛打进一球",
    3: "Ch7 左脚抽射＋看台喊名（改公园；禁风风风原搬）",
    4: "Ch2 老帅试训改口要前锋；Ch3 学院报到",
    5: "Ch19 公关发布会；Ch25 互联网炸",
    6: "Ch4／Ch5 更衣室损友报到",
    7: "Ch2 试训一脚；Ch7 全场反应",
    8: "Ch5 损友；Ch20 食堂争吵（改张伯伦）",
    9: "Ch30 球员的一天看片",
    10: "Ch34 顶肋下踩脚面",
    11: "Ch30 看片／恢复日",
    12: "Ch6 任务颁布",
    13: "Ch16 举手／蹲名单",
    14: "Ch8 加练日常；Ch48 停球卡层次",
    15: "Ch19 公关形象问答",
    16: "Ch18 主力之争；Ch114 打赌（改功能饮料）",
    17: "Ch7／Ch17 替补重炮打脸",
    18: "Ch23 最佳球员更衣室",
    19: "Ch30 回放独处",
    20: "Ch25／Ch26 国内互联网两派",
    21: "Ch23 数据露面",
    22: "Ch28 诛心舆论；Ch32 无声控诉",
    23: "Ch34／Ch36 被针对漫长半场",
    24: "Ch22 战术调整选起脚",
    25: "Ch20 食堂换气学嘴",
    26: "Ch18 主力之争＋任务两球",
    27: "Ch36 漫长被限制半场",
    28: "Ch7／Ch39 抽射证明",
    29: "Ch12 看台喊名三轨（改公园亨利，禁风风风）",
    30: "Ch17 东方大炮外号层次（改公园亨利；禁原号）",
    31: "Ch8 加练验货",
    32: "Ch2 老帅侧面短句",
    33: "Ch35／Ch40 赛前封射门放话",
    34: "Ch63 往门里踢／丑陋打人喜剧",
    35: "Ch9 维埃里头槌获卡",
    36: "Ch22 战术封起脚点",
    37: "Ch36 被封死半场",
    38: "Ch55 龙腾一脚（改中柱未进）",
    39: "Ch31 贡献不够混采",
    40: "Ch32 无声控诉（帖子被压）",
    41: "Ch15 版本答案；Ch70 足球变简单（亨利满级体感）",
    42: "Ch17／Ch55 禁区外重炮预告",
    43: "Ch55／Ch56 重炮客场仪式",
    44: "Ch28 诛心涌来",
    45: "Ch8 加练停练",
    46: "Ch16 举手换人",
    47: "Ch76 蝎子摆尾（改急停内切起脚）",
    48: "Ch2／Ch104 伯乐看训练短场",
    49: "Ch63 打飞喜剧（捅空门）",
    50: "Ch42 能在一个队踢球吗（改宫市；禁女主）",
    51: "Ch40 天王山前瞻",
    52: "Ch7 不庆祝跑回中圈＋Ch82／83 德比旧地打脸",
    53: "Ch19／Ch25 舆论话题",
    54: "Ch19／Ch123 发布会问答",
    55: "Ch56 重炮客场（改利物浦抢点）",
    56: "Ch30／Ch60 消耗／真伤",
    57: "Ch161 把球给我自己打进",
    58: "Ch104 无比信任（改温格说好）",
    59: "Ch77 奖项／进球数露面",
    60: "Ch42 对照送别",
    61: "Ch40／Ch116 关键两球／绝杀保住",
    62: "Ch43 赛季评估改 14 球",
    63: "Ch32 暗线被压",
    64: "Ch25 加练被互联网冷笑",
    65: "Ch30 球员的一天职业课",
    66: "Ch33 香饽饽；Ch57 合同先别签",
    67: "Ch10 经纪人进场（卷一只埋线）",
    68: "Ch28 二次抹黑",
    69: "Ch19 发布会金句",
    70: "Ch104 伯乐收束只谈踢球",
    71: "Ch19／Ch123 采访",
    72: "Ch104 信任压力",
    73: "Ch44 休赛／下阶段盘",
    74: "Ch32 深度稿被压",
    75: "Ch55 禁区外惊雷钩",
    76: "Ch13 合约更新（改阿尔特塔续约他不问）",
    77: "Ch10 经纪人第二次",
    78: "Ch20 食堂／更衣室玩笑（改球衣）",
    79: "Ch25 集锦互联网一夜",
    80: "Ch43 评估收束＋Ch32 暗线钩",
}

F_EXTRA = [
    ("M01_比赛", "重炮/抽射/左脚破门", ["重炮", "抽射", "世界波", "左脚", "轰"]),
    ("M09_庆祝", "不庆祝跑回中圈", ["没有选择庆祝", "跑回中圈", "抱着足球"]),
    ("M10_论坛媒体", "互联网两派", ["互联网", "论坛", "贴吧"]),
]


def meta_for(num: int, title: str) -> dict[str, str]:
    if num in BAN_CH or any(k in title for k in ("相亲", "绯闻", "维密", "盘丝洞", "恋爱", "被调戏", "这个女人")):
        return {"fn": title.strip("“”") or "恋爱/场外", "borrow": "—", "ban": "全书禁抽；本书无女主"}
    if num in F_CRAFT:
        return F_CRAFT[num]
    return {
        "fn": (title or "无题").strip("“”")[:40],
        "borrow": "只借场面层次与射门反应链",
        "ban": DEFAULT_BAN,
    }


def analyze_f(ch: dict) -> list[dict]:
    entries = analyze_chapter(ch, BOOK)
    text = ch["text"]
    have = {e["module"] for e in entries}
    for mid, tag, keys in F_EXTRA:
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
                "write_hint": f"参考F第{ch['num']}章《{ch['title']}》出现「{tag}」；只借层次。禁阿德里亚诺名／亨克线／女主。",
            }
        )
        have.add(mid)
    meta = meta_for(ch["num"], ch["title"])
    for e in entries:
        e["function"] = meta["fn"]
        e["borrow"] = meta["borrow"]
        e["ban"] = meta["ban"]
    return entries


def append_module_f(all_by_module: dict[str, list[dict]]) -> None:
    marker = "# 章级精读入库（F 阿德里亚诺 Ch1—200）"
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
            f"> 共 {len(entries)} 条。编号 `F{mid[:3]}-CH-章号`。射门流可借重炮仪式。**禁**阿德里亚诺场上喊名、亨克原班、女主/维密、夏国国名。",
            "",
        ]
        for e in entries:
            eid = f"F{mid[:3]}-CH-{e['ch']:03d}"
            section += [
                f"## {eid}",
                f"- **来源**：参考F 第{e['ch']}章《{e['ch_title']}》（约 L{e['start_line']}）",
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
        "# 精读 F ·《国青让我滚，我觉醒阿德里亚诺》（雕叔 · 扫 1–200）",
        "",
        "> 路径：`参考文章/国青让我滚，我觉醒阿德里亚诺.txt`  ",
        "> 全书约 900+ 章；入库口径与 A/B/C 相同，先精读 **第1—200章**。后文重炮仪式可回头补。",
        "",
        "## 总则",
        "",
        "这本是 **国青索贿除名 → 阿德里亚诺重炮前锋**，和本书 **射门流** 同菜。优先借：除名办公室、试训一脚改口、左脚抽射反应链、不庆祝跑回中圈、看台喊名、被针对封起脚、东方大炮式外号层次（改公园亨利）。",
        "",
        "**可借**：索贿扫地出门；系统绑定＋射门面板刺痛；老帅试训改要前锋；重炮破门（巨响→门将僵→看台静/喊）；不庆祝抱球跑回中圈；主力之争用进球说话；互联网两派；经纪人只埋线；金童/评估数据收束改金靴。",
        "",
        "**禁借**：场上喊阿德里亚诺；亨克／德布劳内／库尔图瓦当 2011 阿森纳主配；国名夏国（本书华国）；射人脸当爽点；看台种族歧视；作者催更 PS；女主相亲／绯闻／维密（F137/138/181/182/199/204–206 等）；外号「东方大炮」写进正文（改公园亨利）；卷一把远射重炮写成唯一身份（亨利是禁区弧线，重炮作单场高光或卷二预告）。",
        "",
        "Map 有 F 章号才读。JSON：`chapters_craft/F/Chxxx.json`。",
        "",
        "## 本书 Ch1–80 ← F 章",
        "",
        "| 本书 | 借 F 哪一章（功能） |",
        "|------|---------------------|",
    ]
    for n in range(1, 81):
        lines.append(f"| Ch{n} | {OUR_TO_F.get(n, '—')} |")
    lines += [
        "",
        "## F 逐章目录（1–200 扫描）",
        "",
        "| F | 标题 | 行 | 字数 | 模块 | 功能 |",
        "|---|------|----|------|------|------|",
    ]
    by_ch = {p["chapter"]: p for p in payloads}
    for ch in chapters:
        p = by_ch[ch["num"]]
        meta = meta_for(ch["num"], ch["title"])
        mods = ",".join(x[1:3] for x in p["modules_hit"]) or "—"
        flag = "禁抽" if meta["borrow"] == "—" else meta["fn"][:24]
        title = ch["title"].replace("|", "/")
        lines.append(
            f"| {ch['num']} | {title} | L{ch['start_line']} | {ch['chars']} | {mods} | {flag} |"
        )
    path = OUT / "精读_F_阿德里亚诺.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote", path)


def patch_map() -> None:
    """给章节功能Map 加 F 列（短标注）。"""
    path = ROOT / "章节功能Map.md"
    text = path.read_text(encoding="utf-8")
    if "F（阿德里亚诺" in text or "**F（选读）**" in text:
        # still refresh F column cells via table rebuild of last col if marker exists
        pass

    # 参考书代号表：在 E 行后插入 F
    e_row = (
        "| **E（选读）** | `参考文章/足球球盲太子开局梭哈长传.txt` | "
    )
    if "**F（选读）**" not in text:
        insert = (
            "| **F（选读）** | `参考文章/国青让我滚，我觉醒阿德里亚诺.txt` | "
            "国青索贿除名、老帅试训改口要前锋、左脚重炮破门仪式、不庆祝跑回中圈、看台喊名、被针对封起脚。"
            "**禁**阿德里亚诺场上喊名、亨克原班当 2011 阿森纳、夏国国名、射人脸、女主/维密 |\n"
        )
        idx = text.find("| **E（选读）**")
        if idx < 0:
            print("WARN: no E row in Map")
        else:
            nl = text.find("\n", idx)
            text = text[: nl + 1] + insert + text[nl + 1 :]

    note = "E 章号指向羊zha《球盲太子》1–83；工艺 JSON：`chapters_craft/E/Chxxx.json`。Map 写「—」则跳过 E。"
    note2 = (
        "E 章号指向羊zha《球盲太子》1–83；F 章号指向雕叔《国青让我滚》1–200（选读重炮）。"
        "JSON：`chapters_craft/E|F/Chxxx.json`。Map 写「—」则跳过。"
    )
    text = text.replace(note, note2)

    # header Ch1-20
    text = text.replace(
        "| 本书 | 核心功能（为什么对应） | A（国足开除） | B（满级传球） | C（点满球王） | E（球盲太子·选读） |",
        "| 本书 | 核心功能（为什么对应） | A（国足开除） | B（满级传球） | C（点满球王） | E（球盲太子·选读） | F（阿德里亚诺·选读） |",
    )
    text = text.replace(
        "|------|------------------------|---------------|---------------|---------------|---------------------|",
        "|------|------------------------|---------------|---------------|---------------|---------------------|---------------------|",
    )
    text = text.replace(
        "| 本书 | 核心功能 | A | B | C | E（选读） |",
        "| 本书 | 核心功能 | A | B | C | E（选读） | F（选读） |",
    )
    text = text.replace(
        "|------|----------|---|---|---|-----------|",
        "|------|----------|---|---|---|-----------|-----------|",
    )

    # append F cell to each **ChN** data row (once)
    lines = text.splitlines()
    out = []
    in_table = False
    for line in lines:
        if line.startswith("| **Ch") and " |" in line:
            in_table = True
            m = re.match(r"\| \*\*Ch(\d+)\*\*", line)
            if m and not line.rstrip().endswith(" | F"):
                n = int(m.group(1))
                cell = OUR_TO_F.get(n, "—")
                # avoid double-append
                if "| F（" not in line and not line.endswith(cell + " |"):
                    # if already has 7 cols skip
                    cols = [c for c in line.split("|")]
                    # typical: '', ' **Ch1** ', core, A, B, C, E, ''
                    if line.count("|") == 7:  # 6 cells + sides = 7 pipes? 
                        # | a | b | c | d | e | f |  => 7 pipes, 6 cells
                        pass
                    pipes = line.count("|")
                    # Ch1-20 originally 6 content cols + 2 edges = 7 pipes wait:
                    # | 本书 | 核心 | A | B | C | E |  = 7 pipes, 6 fields
                    # after E column add: 8 pipes, 7 fields
                    if pipes == 7:
                        line = line.rstrip()
                        if line.endswith("|"):
                            line = line[:-1].rstrip() + " | " + cell + " |"
        out.append(line)
    text = "\n".join(out) + "\n"

    # header intro bullet
    if "参考 F（阿德里亚诺）" not in text:
        text = text.replace(
            "> **参考 E（球盲太子）选读。** 只借层次；禁球盲长传屠榜、莱斯特城线、女主。细则：`参考模块数据库/精读_E_球盲太子.md`。\n",
            "> **参考 E（球盲太子）选读。** 只借层次；禁球盲长传屠榜、莱斯特城线、女主。细则：`参考模块数据库/精读_E_球盲太子.md`。  \n"
            "> **参考 F（阿德里亚诺）选读。** 借国青除名＋重炮射门仪式；禁模板名、亨克原班、女主。细则：`参考模块数据库/精读_F_阿德里亚诺.md`。\n",
        )

    text = text.replace(
        "**把 E 的球盲长传／太子人设写进本书**。",
        "**把 E 的球盲长传／太子人设写进本书**；**把 F 的阿德里亚诺名／亨克原班／射人脸写进本书**。",
    )

    path.write_text(text, encoding="utf-8")
    print("patched Map", path)


def main() -> None:
    CHDIR.mkdir(parents=True, exist_ok=True)
    print("Loading", SRC)
    lines = load_lines(SRC)
    chapters = parse_chapters(lines, MAX_CH)
    print("parsed", len(chapters))
    have = {c["num"] for c in chapters}
    missing = [i for i in range(1, MAX_CH + 1) if i not in have]
    if missing[:10]:
        print("missing first", missing[:15], "count", len(missing))

    book_dir = CHDIR / BOOK
    book_dir.mkdir(exist_ok=True)
    all_by_module: dict[str, list[dict]] = defaultdict(list)
    payloads = []

    for ch in chapters:
        meta = meta_for(ch["num"], ch["title"])
        entries = analyze_f(ch)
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
            print(f"  F Ch{ch['num']} hits={len(entries)}")

    (book_dir / "_summary.json").write_text(
        json.dumps(
            {
                "book": BOOK,
                "name": BOOK_NAME,
                "path": "参考文章/国青让我滚，我觉醒阿德里亚诺.txt",
                "chapters": len(chapters),
                "missing": missing,
                "total_entries": sum(len(p["entries"]) for p in payloads),
                "note": "选读。射门流借重炮仪式。禁阿德里亚诺名/亨克原班/女主/夏国。",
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
        old_rows = [r for r in old_rows if not r.startswith("F,")]
    if not old_rows:
        old_rows = ["书,章,标题,起始行,字数,命中模块数,模块列表"]
    for p in payloads:
        title = p["title"].replace(",", "，")[:40]
        mods = ",".join(e["module"][:3] for e in p["entries"])
        old_rows.append(
            f"{BOOK},{p['chapter']},{title},L{p['start_line']},{p['chars']},{len(p['entries'])},{mods}"
        )
    idx_path.write_text("\n".join(old_rows) + "\n", encoding="utf-8-sig")

    append_module_f(all_by_module)
    write_jingdu(chapters, payloads)
    patch_map()
    stats = {mid: len(v) for mid, v in all_by_module.items()}
    print("DONE F stats", {k: stats[k] for k in sorted(stats)})


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""Scan 参考 E《足球球盲太子开局梭哈长传》Ch1–83 → craft JSON + index + 精读.md。
不覆盖 A/B/C 的章级精读段；模块文件只追加「E 球盲太子」段。
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _fill_ch1_200 import (  # type: ignore
    CRAFT_HINT,
    MODULE_RULES,
    MODULE_TITLES,
    analyze_chapter,
    load_lines,
    parse_chapters,
)

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "参考文章" / "足球球盲太子开局梭哈长传.txt"
OUT = ROOT / "参考模块数据库"
CHDIR = OUT / "chapters_craft"
MOD = OUT / "modules"
BOOK = "E"
BOOK_NAME = "球盲太子"

# 每章：功能一句话 + 可借 + 禁借（只借层次，不借剧情）
E_CRAFT: dict[int, dict[str, str]] = {
    1: {"fn": "媒体吹过头 vs 更衣室角落发虚 + 系统梭哈", "borrow": "开场先铺标题/论坛吹，再切更衣室发虚；系统误点", "ban": "球盲太子人设；小法接班人；宫市亮当主角短板对照"},
    2: {"fn": "首秀失误被解说吹成神操作 + 一脚定场", "borrow": "失误→看台/解说误读→对手愣住；反应链", "ban": "长传绝杀当主菜；漏球神操作当本书身份"},
    3: {"fn": "更衣室结算首秀奖励", "borrow": "赛后叮→看面板→队友起哄分开写", "ban": "黄金左脚传球模板灌进射门文"},
    4: {"fn": "公寓日记 + 教学视频自学", "borrow": "独处看片拆动作；日记只作人物口吻，不写女主", "ban": "心理咨询室当主戏；中二日记原句"},
    5: {"fn": "租借官宣舆论 + 温格送别 + 速度模块", "borrow": "官宣标题两派；伯乐送别短、不开会", "ban": "租借莱斯特城剧情；本书是一线队留下"},
    6: {"fn": "新东家当吉祥物/水货", "borrow": "发布会场面被当吉祥物的羞辱感", "ban": "莱斯特城线；维猜老板戏"},
    7: {"fn": "食堂挑衅 + 凌晨看片建模", "borrow": "食堂损友挨坐；自己看进球集锦拆路线（改射门）", "ban": "高冷太子装酷电报；瓦尔迪/坎特原名原桥"},
    8: {"fn": "训练被当雷达 + 泥地喜剧", "borrow": "合练全队安静看他一脚；泥点喜剧可改射门打飞", "ban": "雷达指挥全场的组织核心"},
    9: {"fn": "更衣室找人验证系统 + 教练谈话", "borrow": "赛后找柜子/找水；教练问站位说人话", "ban": "用队友验证系统作弊"},
    10: {"fn": "亚洲德比前瞻火药", "borrow": "赛前标题对轰；通道握手捏骨", "ban": "寄诚庸原名对位；恐韩口号开会"},
    11: {"fn": "被撞硬扛 + 亚洲德比打脸", "borrow": "肩膀顶住→下一脚打进；对手脸垮", "ban": "弹球游戏式不碰球过人当主菜"},
    12: {"fn": "速度被吹成博尔特 + 混合区曲解", "borrow": "采访一句被标题拧成另一句", "ban": "只会乱跑的博尔特外号写进本书"},
    13: {"fn": "对手囚笼战术针对", "borrow": "赛前画囚笼；上半被两人封起脚点", "ban": "后置指挥官/皮尔洛站位课"},
    14: {"fn": "公寓盲盒技能", "borrow": "独处结算新卡；体感写身体不写面板主语", "ban": "盲盒宝箱；幽灵跑位当传球外挂"},
    15: {"fn": "豪门活动弃子排面 + 温格隔空点头", "borrow": "旧东家活动里被当弃子；伯乐只点头不讲话", "ban": "阿扎尔蛋糕桥；护踝送礼言情"},
    16: {"fn": "对手任意球放话", "borrow": "对手嘴里完整放话；主角不接梗", "ban": "帕耶原话照搬"},
    17: {"fn": "自律生活被拍成纪录片反差", "borrow": "加练被拍→标题夸自律；本人只想练完", "ban": "女主纪录片视角"},
    18: {"fn": "客场嘘声压场", "borrow": "进场嘘声→场上用进球压回去", "ban": "观众喊落点术语"},
    19: {"fn": "凌空抽射破门（可借射门仪式）", "borrow": "起脚→门将反应→看台静一下→进球声；自己也懵", "ban": "把抽射写成传球意外"},
    20: {"fn": "原地摆脱技能结算", "borrow": "赛后叮新技能；次日训练试一下", "ban": "技能名场上喊出来"},
    21: {"fn": "谁跟我很像换气", "borrow": "更衣室拿外貌/集锦开玩笑一句走", "ban": "绯闻女主谁像我"},
    22: {"fn": "客场出征大巴/飞机", "borrow": "出征压抑；耳机/不说话", "ban": "九点科尔尼群发"},
    23: {"fn": "刀尖上跳舞被针对半场", "borrow": "上半被贴死；平淡来回压缩", "ban": "分钟战报点卯"},
    24: {"fn": "头球变肩膀的丑陋进球", "borrow": "不是漂亮进球；队友可乐式起哄", "ban": "算账式庆祝"},
    25: {"fn": "神级停球奖励", "borrow": "获卡→挡板加练代价感", "ban": "当场叮完立刻停球+10"},
    26: {"fn": "教练疯狂改站位实验", "borrow": "训练课换一个位置试；球员懵", "ban": "双核站位主题会"},
    27: {"fn": "绯闻挡箭牌", "borrow": "—", "ban": "全书禁抽；本书无女主"},
    28: {"fn": "客场风暴雨战铺垫", "borrow": "天气/客场嗓门先写满再开球", "ban": "华尔兹文言比喻堆砌"},
    29: {"fn": "雨夜比赛气氛", "borrow": "雨、灯光、草皮滑；一脚一拍", "ban": "华尔兹/编织网诗意盖章"},
    30: {"fn": "想传球却打进的误打误撞", "borrow": "反系统：想分球却自己打进；庆祝别扭", "ban": "我真的只是想传个球当口头禅"},
    31: {"fn": "全联盟研究他的站位/起脚点", "borrow": "报纸画圈；训练按图躲", "ban": "站位课更衣室开会"},
    32: {"fn": "站着也能威胁的喜剧", "borrow": "队友损他站桩；下一脚打进打脸", "ban": "站着把钱挣了装酷"},
    33: {"fn": "不热身发呆反差", "borrow": "替补席发呆 vs 上场立刻进", "ban": "球盲发呆人设"},
    34: {"fn": "把豪门当空气的大战淡定", "borrow": "红魔/巨头赛不写害怕开会；写触球", "ban": "把曼联当空气金句原搬"},
    35: {"fn": "甚至不想碰球", "borrow": "—", "ban": "不碰球组织；与射门流相反"},
    36: {"fn": "进球后不想庆祝走回中圈", "borrow": "打进不庆祝、看一眼走回；队友扑空", "ban": "高冷太子人设解释"},
    37: {"fn": "一脚撅出未来（定位球/抽射）", "borrow": "非常规部位打进；解说愣", "ban": "这一撅撅出未来金句"},
    38: {"fn": "商业活动前辈指点", "borrow": "活动换气；前辈一句落到下场怎么踢", "ban": "贝克汉姆出场；乱加2011不在的人"},
    39: {"fn": "国家队挑衅→被迫世界波", "borrow": "嘴炮→自己抽射打进；禁区外弧线可借亨利", "ban": "韩国队原桥照搬；恐韩症开会"},
    40: {"fn": "对方跑不死就站着踢", "borrow": "体能劣势换站桩抢点（改射门）", "ban": "站着踢指挥"},
    41: {"fn": "球感突然变优雅", "borrow": "脚上听话了；体感写脚不写属性名", "ban": "优雅暴徒诗意堆"},
    42: {"fn": "华国零食外交 + 新技能初体验", "borrow": "更衣室零食打趣一句；训练试新卡", "ban": "辣条外交土味主戏"},
    43: {"fn": "对手名帅赛前凝视点名", "borrow": "穆式点名起脚角度；不接长采访", "ban": "穆里尼奥原名原词若时代不对就换主帅"},
    44: {"fn": "只有他在散步（被针对仍找点）", "borrow": "别人狂奔他找起脚点；下一脚抽射", "ban": "散步指挥官"},
    45: {"fn": "被称作优雅的暴徒", "borrow": "对抗+进球同一场；标题一句带过", "ban": "外号主题会"},
    46: {"fn": "把切尔西队长晃倒", "borrow": "旧东家/伦敦德比一脚过人后打进", "ban": "为晃而晃；不进球的盘带秀"},
    47: {"fn": "让名帅绝望的弧线射门", "borrow": "禁区外弧线入网；门将扑不到；看台静", "ban": "传球弧线；小法手术刀"},
    48: {"fn": "史诗奖励 + 送别对手主帅", "borrow": "大战后结算大卡；赛后握手可沉默", "ban": "宝箱；送别狂人煽情"},
    49: {"fn": "日常过渡换气", "borrow": "训练/食堂短场，一个具体动作", "ban": "空过场只有手机"},
    50: {"fn": "她是你的迷妹", "borrow": "—", "ban": "全书禁抽女主/迷妹"},
    51: {"fn": "逆足之王（弱足打进）", "borrow": "左脚弧线入网；亨利卡体感对得上", "ban": "逆足之王外号开会；传球弱足"},
    52: {"fn": "奖励补短板", "borrow": "随机属性冷门项；体感写肩/脚", "ban": "按剧情挑射门再叠"},
    53: {"fn": "他只爱我一个女孩", "borrow": "—", "ban": "全书禁抽"},
    54: {"fn": "豪门挖墙脚询价", "borrow": "报纸询价→本人一句还有没学会", "ban": "更衣室开转会发布会"},
    55: {"fn": "被传怕逼抢", "borrow": "赛前放话怕逼抢→场上用进球打脸", "ban": "怕逼抢主题会"},
    56: {"fn": "技惊安菲尔德", "borrow": "利物浦客场抢点/抽射打脸", "ban": "直塞助攻屠榜"},
    57: {"fn": "落叶球弧度加持", "borrow": "禁区外落叶抽射层次（卷二远射可回扣）", "ban": "卷一把远射当身份"},
    58: {"fn": "马上就换人怎么又留下", "borrow": "举手换人喜剧；体力槽", "ban": "电报「举手。换人。」"},
    59: {"fn": "奖励结算章", "borrow": "独处叮属性；无新卡就直说", "ban": "开箱"},
    60: {"fn": "又是大丰收数据章", "borrow": "媒体报进球数；更衣室一句损", "ban": "助攻榜收束"},
    61: {"fn": "窒息战术铁桶", "borrow": "对手缩禁区封射门角度", "ban": "铁桶一词当谜语不解释"},
    62: {"fn": "海布里幽灵旧地", "borrow": "旧球场气氛一层即可", "ban": "2011 酋长勿写成海布里主场日常"},
    63: {"fn": "谁才是怪物对位", "borrow": "对位前锋互进；解说点名", "ban": "双核谁更重要"},
    64: {"fn": "曼彻斯特客场馈赠", "borrow": "客场大战进球；少写分钟账", "ban": "馈赠金句"},
    65: {"fn": "降维打击局", "borrow": "对弱旅压缩平淡；一脚打进收", "ban": "降维打击作者盖章"},
    66: {"fn": "给他上对抗", "borrow": "训练加对抗；肩膀体感", "ban": "面板对抗抬上去当主语"},
    67: {"fn": "绝望的叹息墙", "borrow": "人墙任意球；可改抽射打墙弹进", "ban": "机关枪战术名词连射"},
    68: {"fn": "被诅咒的机关枪", "borrow": "—", "ban": "连射机关枪；与一句一事冲突"},
    69: {"fn": "身体不受控制（系统强制）", "borrow": "系统催传球他偏射（反系统可借层）", "ban": "身体被系统抢走的恐怖片"},
    70: {"fn": "跑不动就躺赢抢点", "borrow": "体能见底改禁区抢点打进", "ban": "躺赢口头禅"},
    71: {"fn": "橄榄球场客场火药", "borrow": "客场场地硬、对抗凶", "ban": "橄榄球比喻连用"},
    72: {"fn": "地狱模式客场", "borrow": "客场声浪+针对；压缩平淡", "ban": "地狱模式游戏腔"},
    73: {"fn": "防线像纸一样脆", "borrow": "连续打进；对手主帅脸垮", "ban": "像纸一样脆金句"},
    74: {"fn": "沉默的客场看台", "borrow": "进球后客场静一下", "ban": "沉默的布里斯班原桥"},
    75: {"fn": "只想早点下班换人", "borrow": "领先后举手；喜剧收", "ban": "老子不想加班口头禅连用"},
    76: {"fn": "技术在力量面前一文不值", "borrow": "对抗课被撞；承认要练身体", "ban": "一文不值金句；队医教战术"},
    77: {"fn": "恐韩症打脸", "borrow": "嘴炮队打脸用进球", "ban": "恐韩症病名开会"},
    78: {"fn": "转圈不晕过人", "borrow": "急停内切可借层（罗本卡）", "ban": "转圈秀不进球"},
    79: {"fn": "编织一张网", "borrow": "—", "ban": "组织织网；传球文身份"},
    80: {"fn": "遛的就是体能好的", "borrow": "用跑位耗对方体能再打进", "ban": "遛人组织核心"},
    81: {"fn": "绝杀却不想加班", "borrow": "补时打进；庆祝别扭短", "ban": "不想加班口头禅"},
    82: {"fn": "捧杯手滑让人扛", "borrow": "—", "ban": "卷一不夺杯；勿写温布利捧杯"},
    83: {"fn": "只有温格懂我的快乐", "borrow": "伯乐一句落到踢球本身；不谈教女", "ban": "温格懂我煽情长段；震惊值游戏腔"},
}

# 本书 Ch → E 章（功能对应；禁抽章不进）
OUR_TO_E: dict[int, str] = {
    1: "Ch1 媒体吹过头+系统梭哈（只借误点/吹过头）",
    2: "Ch3 奖励面板；Ch4 日记独处",
    3: "Ch19 凌空抽射仪式（改公园进球）",
    4: "Ch8 合练全队看他一脚；Ch83 温格拍板侧面",
    5: "Ch6 发布会被当水货/吉祥物",
    6: "Ch1 更衣室角落发虚",
    7: "Ch8 训练认可",
    8: "Ch7 食堂损友（改张伯伦；禁瓦尔迪原桥）",
    9: "Ch7 自己看片建模（禁女主 U 盘）",
    10: "Ch11 被撞硬扛；Ch66 上对抗；Ch76 力量课",
    11: "Ch4 教学视频自学；Ch7 凌晨看片",
    12: "Ch3 任务/奖励颁布",
    13: "Ch15 弃子活动看台感（蹲名单）",
    14: "Ch25 神级停球获卡",
    15: "Ch12 混合区一句被标题拧歪",
    16: "Ch22 出征紧张",
    17: "Ch19 抽射打脸＋Ch2 误读反应链",
    18: "Ch3 更衣室结算起哄",
    19: "Ch4 公寓回放/日记",
    20: "Ch5 动图刷屏两派",
    21: "Ch60 媒体报进球数露面",
    22: "Ch10 亚洲德比式舆论撕裂（改足协，不写韩国队）",
    23: "Ch13 囚笼封起脚点；Ch31 全联盟研究站位",
    24: "Ch26 训练改站位／选路线",
    25: "Ch21 更衣室一句玩笑走",
    26: "Ch9 教练谈话＋Ch22 出征",
    27: "Ch23 刀尖半场被贴死",
    28: "Ch19／Ch39 抽射／世界波证明",
    29: "Ch18 嘘声＋解说三轨",
    30: "Ch36 不想庆祝走回中圈（改公园亨利标题，禁球盲）",
    31: "Ch8／Ch17 加练验货",
    32: "Ch83 温格侧面短句",
    33: "Ch16 对手放话；Ch43 名帅点名",
    34: "Ch24 肩膀／丑陋进球",
    35: "Ch25 停球卡＋加练",
    36: "Ch61 窒息战术封角度",
    37: "Ch13／Ch31 被封死半场",
    38: "Ch47 弧线射门未进可改中柱层次",
    39: "Ch12 混采曲解",
    40: "—（E27/50/53 女主章不抽）",
    41: "Ch51 逆足之王（亨利满级体感）",
    42: "Ch57 落叶弧度作进化预告（卷一勿当身份）",
    43: "Ch39 世界波仪式；Ch47 弧线入网",
    44: "Ch10／Ch5 舆论标题",
    45: "Ch17 自律被拍加练",
    46: "Ch58／Ch75 举手换人",
    47: "Ch20 新技能初体验（改急停内切）",
    48: "Ch15／Ch83 温格点头短场",
    49: "Ch30 误打误撞喜剧（捅空门；禁「只是想传球」）",
    50: "Ch49 日常过渡（禁迷妹）",
    51: "Ch43 名帅凝视前瞻",
    52: "Ch36 不想庆祝＋Ch46 切尔西晃倒后打进",
    53: "Ch5／Ch20 舆论话题（禁女主）",
    54: "Ch12 发布会问答",
    55: "Ch56 技惊安菲尔德（改抢点破门）",
    56: "Ch70／Ch75 消耗＋想下班",
    57: "Ch30 想分球却自己打进（反系统）",
    58: "Ch83 温格说好",
    59: "Ch60 进球数露面（禁助攻榜）",
    60: "Ch49 日常送别对照（禁迷妹）",
    61: "Ch81 绝杀保住名次",
    62: "Ch60 大丰收改 14 球定格",
    63: "—",
    64: "Ch17 加练被拍自律反差",
    65: "Ch7 食堂职业闲聊",
    66: "Ch54 豪门询价",
    67: "—",
    68: "Ch10 赛前抹黑层（改足协，不写亚洲德比原桥）",
    69: "Ch12 金句被标题拧歪",
    70: "Ch83 温格收束只谈踢球",
    71: "Ch15／Ch83 采访点头",
    72: "Ch5 伯乐送别压力（改信任，不租借）",
    73: "Ch7 看片备战",
    74: "—",
    75: "Ch57 弧度进化钩（禁区外）",
    76: "—",
    77: "—",
    78: "Ch36 更衣室玩笑（改公园亨利球衣）",
    79: "Ch5 集锦弹幕",
    80: "Ch83 温格懂快乐（改关面板＋暗线钩，禁震惊值）",
}

E_EXTRA_RULES: list[tuple[str, str, list[str]]] = [
    ("M10_论坛媒体", "虎扑/天空开场吹", ["虎扑", "天空体育", "置顶"]),
    ("M01_比赛", "凌空/世界波/抽射", ["凌空", "世界波", "抽射", "弧线"]),
    ("M09_庆祝", "不想庆祝", ["不想庆祝", "走回中圈", "庆祝"]),
]


def analyze_e(ch: dict) -> list[dict]:
    entries = analyze_chapter(ch, BOOK)
    text = ch["text"]
    have = {e["module"] for e in entries}
    for mid, tag, keys in E_EXTRA_RULES:
        if mid in have:
            continue
        if not any(k in text for k in keys):
            continue
        from _fill_ch1_200 import evidence_lines  # type: ignore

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
                "write_hint": f"参考E第{ch['num']}章《{ch['title']}》出现「{tag}」；只借层次。禁球盲长传屠榜、禁女主。",
            }
        )
        have.add(mid)
    meta = E_CRAFT.get(ch["num"], {})
    for e in entries:
        e["function"] = meta.get("fn", "")
        e["borrow"] = meta.get("borrow", "")
        e["ban"] = meta.get("ban", "")
    return entries


def append_module_e_section(all_by_module: dict[str, list[dict]]) -> None:
    marker = "# 章级精读入库（E 球盲太子 Ch1—83）"
    for mid, title in MODULE_TITLES.items():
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
            f"> 共 {len(entries)} 条。编号 `E{mid[:3]}-CH-章号`。只借层次。**禁**球盲长传屠榜、莱斯特城线、女主/迷妹（E27/50/53）。本书射门流。",
            "",
        ]
        for e in entries:
            eid = f"E{mid[:3]}-CH-{e['ch']:03d}"
            section += [
                f"## {eid}",
                f"- **来源**：参考E 第{e['ch']}章《{e['ch_title']}》（约 L{e['start_line']}）",
                f"- **场景标签**：{e['tag']}",
                f"- **章功能**：{e.get('function') or '—'}",
                f"- **可借**：{e.get('borrow') or e['craft']}",
                f"- **禁借**：{e.get('ban') or '长传屠榜／女主／原名原桥'}",
                f"- **证据句（禁粘贴）**：{' ｜ '.join(e['evidence'])}",
                f"- **本书已用章**：—",
                "",
            ]
        path.write_text(old.rstrip() + "\n" + "\n".join(section), encoding="utf-8")


def write_jingdu(chapters: list[dict], payloads: list[dict]) -> None:
    lines = [
        "# 精读 E ·《足球球盲太子开局梭哈长传》（羊zha · 1–83）",
        "",
        "> 路径：`参考文章/足球球盲太子开局梭哈长传.txt`  ",
        "> **不是参考 A。** A 是 `参考文章/足球：国足开除，转身捧起欧洲杯.txt`。",
        "",
        "## 总则（写前必读）",
        "",
        "这本是 **阿森纳太子 + 球盲 + 长传喜剧**，和本书 **2011 射门流** 身份相反。",
        "",
        "**可借（层次）**：更衣室发虚、媒体吹过头被拧歪、温格侧面点头、不想庆祝走回中圈、逆足/凌空/弧线射门仪式、被针对封起脚点、食堂损友、自己看片、豪门询价、客场嘘声、丑陋进球、举手换人。",
        "",
        "**禁借**：球盲人设、梭哈长传屠榜、小法接班人、租借莱斯特城、瓦尔迪/坎特/厄齐尔/桑切斯当 2011 主配、女主/绯闻/迷妹（Ch27/50/53）、捧杯（Ch82）、组织织网（Ch79）、不碰球指挥官（Ch35）。",
        "",
        "Map 有 E 章号才读；写「—」就跳过。工艺 JSON：`chapters_craft/E/Chxxx.json`。",
        "",
        "## 本书 Ch1–80 ← E 章",
        "",
        "| 本书 | 借 E 哪一章（功能） |",
        "|------|---------------------|",
    ]
    for n in range(1, 81):
        lines.append(f"| Ch{n} | {OUR_TO_E.get(n, '—')} |")
    lines += [
        "",
        "## E 逐章目录（扫描）",
        "",
        "| E | 标题 | 行 | 字数 | 模块 | 功能 | 可借/禁 |",
        "|---|------|----|------|------|------|---------|",
    ]
    by_ch = {p["chapter"]: p for p in payloads}
    for ch in chapters:
        p = by_ch[ch["num"]]
        meta = E_CRAFT[ch["num"]]
        mods = ",".join(m.replace("M", "")[:2] + m[3:5] if False else m[1:3] for m in p["modules_hit"]) or "—"
        # shorter module list
        mods = ",".join(x.replace("_", "")[:6] for x in p["modules_hit"]) or "—"
        ban_flag = "禁抽" if meta["borrow"] == "—" or meta["fn"].startswith("绯闻") or "迷妹" in meta["fn"] or "女孩" in meta["fn"] else meta["borrow"][:18]
        lines.append(
            f"| {ch['num']} | {ch['title'].replace('|', '/')} | L{ch['start_line']} | {ch['chars']} | {mods} | {meta['fn']} | {ban_flag} |"
        )
    path = OUT / "精读_E_球盲太子.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote", path)


def main() -> None:
    CHDIR.mkdir(parents=True, exist_ok=True)
    print("Loading", SRC)
    lines = load_lines(SRC)
    chapters = parse_chapters(lines, 83)
    print("parsed", len(chapters), "chapters")
    have = {c["num"] for c in chapters}
    missing = [i for i in range(1, 84) if i not in have]
    if missing:
        print("MISSING", missing)
        raise SystemExit(1)

    book_dir = CHDIR / BOOK
    book_dir.mkdir(exist_ok=True)
    all_by_module: dict[str, list[dict]] = defaultdict(list)
    payloads = []

    for ch in chapters:
        entries = analyze_e(ch)
        meta = E_CRAFT[ch["num"]]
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
        if ch["num"] % 20 == 0:
            print(f"  E Ch{ch['num']} hits={len(entries)}")

    (book_dir / "_summary.json").write_text(
        json.dumps(
            {
                "book": BOOK,
                "name": BOOK_NAME,
                "path": str(SRC.relative_to(ROOT)).replace("\\", "/"),
                "chapters": len(chapters),
                "missing": missing,
                "total_entries": sum(len(p["entries"]) for p in payloads),
                "note": "选读。射门流只借层次。禁长传屠榜/女主/莱斯特城线。",
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    # append E rows to chapter_index without dropping A/B/C
    idx_path = CHDIR / "chapter_index.csv"
    old_rows = []
    if idx_path.exists():
        old_rows = [r for r in idx_path.read_text(encoding="utf-8-sig").splitlines() if r.strip()]
        old_rows = [r for r in old_rows if not r.startswith("E,")]
    if not old_rows:
        old_rows = ["书,章,标题,起始行,字数,命中模块数,模块列表"]
    for p in payloads:
        title = p["title"].replace(",", "，")[:40]
        mods = ",".join(e["module"][:3] for e in p["entries"])
        old_rows.append(
            f"{BOOK},{p['chapter']},{title},L{p['start_line']},{p['chars']},{len(p['entries'])},{mods}"
        )
    idx_path.write_text("\n".join(old_rows) + "\n", encoding="utf-8-sig")

    append_module_e_section(all_by_module)
    write_jingdu(chapters, payloads)

    stats = {mid: len(all_by_module.get(mid, [])) for mid in MODULE_TITLES if all_by_module.get(mid)}
    print("DONE E stats", stats)


if __name__ == "__main__":
    main()

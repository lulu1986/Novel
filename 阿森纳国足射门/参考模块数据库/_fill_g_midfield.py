# -*- coding: utf-8 -*-
"""Scan 参考 G《天才中场，我入西班牙带飞世界杯》Ch1–200。必读入库并插入 Map G 列。"""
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
SRC = ROOT / "参考文章" / "天才中场，我入西班牙带飞世界杯.txt"
OUT = ROOT / "参考模块数据库"
CHDIR = OUT / "chapters_craft"
MOD = OUT / "modules"
BOOK = "G"
BOOK_NAME = "天才中场"
MAX_CH = 200
BAN_CH = {79, 143, 144, 186, 195}
DEFAULT_BAN = (
    "全能中场／B2B／八爪鱼当身份；入西班牙国家队；利物浦／克洛普／萨拉赫原班当 2011 阿森纳；"
    "皮尔洛传球／直塞／组织核心主菜；积分抽卡／星海浸泡游戏腔；场上喊里瑟／卡卡；"
    "女主玛利亚／德洛芮斯；经纪人巴内特卷一深谈；蛮牛冲撞口头禅"
)

# 本书 Ch1–80 ← G（只借层次；远射／中场身份全部改挂亨利禁区）
OUR_TO_G: dict[int, str] = {
    1: "Ch1 替补登场激活（误以为远射必进＝误点喜剧；禁全能中场星海）",
    2: "Ch1／Ch2 面板说明书（改射门面板；禁积分抽卡）",
    3: "Ch2 击碎黑暗的世界波（改公园亨利；卷一禁远射身份）",
    4: "Ch4／Ch5 青训邀约加盟（改科尔尼一线队；禁克洛普原班）",
    5: "Ch16 热搜爆炸",
    6: "Ch5 加盟更衣室",
    7: "Ch7 降维打击合练（改连进两脚）",
    8: "Ch20 年轻球员派对（改张伯伦扑空）",
    9: "Ch11 看看几斤几两（自己看片）",
    10: "Ch6／Ch10 生抗冲撞（改肩膀髋；禁蛮牛词）",
    11: "Ch11 验货看盘",
    12: "Ch3 我需要出场时间（任务）",
    13: "Ch13 危难之际机会（蹲名单）",
    14: "Ch2 里瑟技能仪式（改米尔纳直发；禁抽卡／榴弹炮当身份）",
    15: "Ch15 希望之子混采",
    16: "Ch17 首发紧张",
    17: "Ch14／Ch15 挺身而出替补进球",
    18: "Ch20 派对更衣室兑现",
    19: "Ch9 集锦独处",
    20: "Ch16 热搜爆炸弹幕",
    21: "Ch48 身价／数据露面",
    22: "Ch16 热搜两派",
    23: "Ch18／Ch19 隐身＋高墙拦截（被针对封起脚）",
    24: "Ch11 验货选怎么打",
    25: "Ch21 老少组合学嘴",
    26: "Ch17 首发任务",
    27: "Ch18 隐身半场",
    28: "Ch26／Ch27 贴地斩／君临打脸（改抽射；禁中场杀手定位）",
    29: "Ch16 三轨热搜",
    30: "Ch15 希望之子外号（改公园亨利）",
    31: "Ch45 不会累的怪物加练（禁怪物词；写加练）",
    32: "Ch64 杰拉德专访侧面（改温格）",
    33: "Ch77 瓜帅别放过（对手放话）",
    34: "Ch24 专治恶霸丑陋对抗进球",
    35: "Ch29 第二技能仪式（改克劳奇；禁皮尔洛传球）",
    36: "Ch19 高墙封路",
    37: "Ch18 隐身半场",
    38: "Ch31 光打雷不下雨（改中柱未进）",
    39: "Ch15 混采希望之子",
    40: "Ch41 太阳报出手（禁女主代言桃色）",
    41: "Ch60 第三技能仪式（改亨利满级；禁卡卡抽奖）",
    42: "Ch101 超远吊射预告（禁区外；卷一不当身份）",
    43: "Ch49—51 帽子戏法仪式（改两球拆拍）",
    44: "Ch16 质疑涌来",
    45: "Ch45 消耗停练",
    46: "Ch8 半场打卡下班举手",
    47: "Ch26 贴地斩（改罗本急停内切）",
    48: "Ch64 专访短场",
    49: "Ch32 寒剑出鞘（改捅空门喜剧；禁助攻主菜）",
    50: "Ch21 老少组合（改宫市；禁传球连线）",
    51: "Ch76／Ch77 天王山前瞻",
    52: "Ch78 伊蒂哈德滑跪打脸（改抽射；看一眼走回中圈）",
    53: "Ch38 国家队考察（改亚洲名片；禁入西班牙）",
    54: "Ch64 专访绕开场外",
    55: "Ch23 血战抢点",
    56: "Ch45 消耗",
    57: "Ch14 挺身而出自己打进",
    58: "Ch21 一拍即合（改温格说好）",
    59: "Ch96 金童奖（改金靴 14 球）",
    60: "Ch62 船留在码头（送别对照）",
    61: "Ch84 领跑保住",
    62: "Ch74 个人奖项定格改 14 球",
    63: "Ch38 国家队暗线（改足协碎片；禁西班牙征召）",
    64: "Ch9 集锦被拍",
    65: "Ch21 老少职业课",
    66: "Ch48 身价询价",
    67: "Ch28 第一份合同（卷一只邮件；禁巴内特深谈）",
    68: "Ch47 冈崎挑衅二次（改足协）",
    69: "Ch54 你很出色但不是跟我比（改金句；禁中场比较）",
    70: "Ch80 致所有为梦想（改温格只谈踢球）",
    71: "Ch64 采访",
    72: "Ch80 信任／梦想（只谈踢球）",
    73: "Ch76 备战下阶段",
    74: "Ch16 热搜深度稿",
    75: "Ch161 任意球大师钩（禁区外；卷一不当身份）",
    76: "Ch28 合同他不问",
    77: "Ch188 合同升级（第二次电话）",
    78: "Ch20 派对玩笑（改球衣）",
    79: "Ch16 集锦弹幕",
    80: "Ch127 一线国家队征召钩（改足协管控；禁入西班牙）",
}

G_EXTRA = [
    ("M11_系统叮获卡", "星海/抽技能", ["星海", "抽取", "技能池", "积分"]),
    ("M01_比赛", "远射/重炮", ["远射", "榴弹炮", "世界波", "重炮"]),
    ("M13_直播解说", "詹指导/传奇解说", ["詹指导", "杰拉德", "直播间"]),
]


def meta_for(num: int, title: str) -> dict[str, str]:
    if num in BAN_CH or any(k in title for k in ("哥哥你好帅", "玛利亚", "德洛芮斯", "鲜花")):
        return {"fn": title, "borrow": "—", "ban": "全书禁抽女主／绯闻活动"}
    return {
        "fn": (title or "无题").strip("“”")[:40],
        "borrow": "进球仪式／打脸／三轨／获卡层次改亨利直发；禁全能中场与抽卡",
        "ban": DEFAULT_BAN,
    }


def analyze_g(ch: dict) -> list[dict]:
    entries = analyze_chapter(ch, BOOK)
    text = ch["text"]
    have = {e["module"] for e in entries}
    for mid, tag, keys in G_EXTRA:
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
                "write_hint": f"参考G第{ch['num']}章《{ch['title']}》；进球仪式可借。禁全能中场、禁抽卡、禁女主。",
            }
        )
        have.add(mid)
    meta = meta_for(ch["num"], ch["title"])
    for e in entries:
        e["function"] = meta["fn"]
        e["borrow"] = meta["borrow"]
        e["ban"] = meta["ban"]
    return entries


def append_module_g(all_by_module: dict[str, list[dict]]) -> None:
    marker = "# 章级精读入库（G 天才中场 Ch1—200）"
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
            f"> 共 {len(entries)} 条。编号 `G{mid[:3]}-CH-章号`。**必读。** 进球仪式可借。禁全能中场／抽卡／入西班牙／女主。",
            "",
        ]
        for e in entries:
            eid = f"G{mid[:3]}-CH-{e['ch']:03d}"
            section += [
                f"## {eid}",
                f"- **来源**：参考G 第{e['ch']}章《{e['ch_title']}》（约 L{e['start_line']}）",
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
        "# 精读 G ·《天才中场，我入西班牙带飞世界杯》（年少阿奎 · 扫 1–200）· 必读",
        "",
        "> 路径：`参考文章/天才中场，我入西班牙带飞世界杯.txt`  ",
        "> 全书 583 章；入库口径与 A–F 相同，先精读 **第1—200章**。  ",
        "> JSON：`chapters_craft/G/Chxxx.json`。写本书每章必须读 Map 对应 G 章 txt。",
        "",
        "**地位：与 A–F 同级必读。** 这本是 2017 利物浦全能中场＋积分抽技能＋入西班牙。本书是 2011 阿森纳偏科射手。必读是为了抽「误以为远射必进」「世界波仪式」「替补挺身」「被针对隐身」「旧东家／德比打脸」「获卡海面仪式」，不是写成 B2B 中场。",
        "",
        "## 维度一 · 文笔",
        "",
        "开篇不铺穿越：友谊赛火药 → 替补登场 → 系统叮。Ch1 电话调戏教员女儿**不借**。  ",
        "进球用短爆发：砰、GOAL、解说喊名字。拆段写，勿堆四个感叹号。  ",
        "三轨：场上 → 詹指导／传奇解说室（杰拉德跑动夸）→ 华国弹幕。本书解说不写广告词，传奇解说改詹骏／张路或温格侧面。  ",
        "赛后用传奇推特／标题列表快进，禁「有人说」。  ",
        "误读喜剧：Ch1 看见「重炮星海」立刻远射，原来只是成长加持——对齐本书误点到射门。",
        "",
        "## 维度二 · 设定基因（必须反向）",
        "",
        "G：重炮型全能中场，进可攻退可守，远射＋拦截＋传球全能。  ",
        "本书：开局射门 58、对抗 44；Ch2 亨利后射门 76。第一选择永远是打进网。喜剧来自「只会进球却被问组织」。  ",
        "出场时间是系统继续成长的开关——本书改「真正比赛打进一球」，不写积分门槛。  ",
        "入西班牙 U17／一线队征召 → 本书华国国际比赛日碎片，**禁止**改国籍去西班牙。",
        "",
        "## 维度三 · 危机",
        "",
        "蓝狐没出场（Ch3）→ 被针对隐身（Ch18）→ 高墙拦截（Ch19）→ 瓜帅点名封无球（Ch77）。  ",
        "解法必须是自己打进，不写疯狗拦截／组织拆墙当主菜。  ",
        "体能「不会累的怪物」只借消耗层，禁怪物／蛮牛词。",
        "",
        "## 维度四 · 系统／卡（改挂本书四张）",
        "",
        "| G 设定 | 挂本书 | 禁 |",
        "|--------|--------|---|",
        "| 星海成长加持＋20 点自选 | 误点喜剧／面板刺痛 | 星海浸泡、积分奖池 |",
        "| 每 300 积分抽技能 | 里程碑直发卡 | 抽卡翻海面当正文主戏连场 |",
        "| 里瑟榴弹炮（Ch2） | 单场远射高光或卷二钩；亨利仍是禁区主菜 | 卷一远射身份；场上喊里瑟 |",
        "| 皮尔洛超凡传球（Ch29） | 不借主菜 | 传球精准度％、组织核心 |",
        "| 追风卡卡（Ch60） | 罗本急停内切的速度层 | 场上喊卡卡；中场带球推进身份 |",
        "| 劳德鲁普视野（约 Ch90 前） | 射门线／选角度 | 中场视野说明书 |",
        "| 任意球大四喜（Ch161–163） | Ch42／75 禁区外钩 | 卷一当身份 |",
        "",
        "获卡仪式可借：海面浮金光 → 名字 → 一句评价 → 体感。本书无抽奖、无箱，改「获得×阶技能卡」。",
        "",
        "## 维度五 · 爽点",
        "",
        "世界波击碎质疑（Ch2）；替补挺身而出（Ch14）；帽子戏法连三章拆拍（Ch49–51）；倒钩（Ch70）可借非常规进球层给亨利；滑跪打脸曼城（Ch78）改看一眼走回中圈。  ",
        "一场一个爽点做透。禁助攻穿裆／一脚磕传一穿二当主菜（Ch92／Ch105）。",
        "",
        "## 维度六 · 独特元素",
        "",
        "利物浦传奇解说室起哄（杰拉德／卡拉格）——改国内解说或更衣室，不写 2017 利物浦原班当队友。  ",
        "公开训练请球迷（Ch30）可借场外一层。  ",
        "代言／发型／摩托车（Ch33／75）走俱乐部商务，禁个人经纪人巴内特操办金童奖。  ",
        "国家队线只作华国窗口对照，禁入西班牙、禁卡西利亚斯原桥。",
        "",
        "**禁抽**：Ch79 玛利亚挥手、Ch143–144 共同出席／滑雪、Ch186 鲜花、Ch195 德洛芮斯；开篇教员女儿签名。",
        "",
        "## 本书 Ch1–80 ← G 章",
        "",
        "| 本书 | 借 G 哪一章 |",
        "|------|-------------|",
    ]
    for n in range(1, 81):
        lines.append(f"| Ch{n} | {OUR_TO_G.get(n, '—')} |")
    lines += [
        "",
        "## G 逐章目录（扫描）",
        "",
        "| G | 标题 | 行 | 字数 | 模块 |",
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
    path = OUT / "精读_G_天才中场.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote", path)


def insert_g_column() -> None:
    path = ROOT / "章节功能Map.md"
    text = path.read_text(encoding="utf-8")
    text = text.replace(
        "| 本书 | 核心功能（为什么对应） | A（国足开除） | B（满级传球） | C（点满球王） | D（必进路线·必读） | E（球盲太子·必读） | F（阿德里亚诺·必读） |",
        "| 本书 | 核心功能（为什么对应） | A（国足开除） | B（满级传球） | C（点满球王） | D（必进路线·必读） | E（球盲太子·必读） | F（阿德里亚诺·必读） | G（天才中场·必读） |",
    )
    text = text.replace(
        "|------|------------------------|---------------|---------------|---------------|---------------------|---------------------|---------------------|",
        "|------|------------------------|---------------|---------------|---------------|---------------------|---------------------|---------------------|---------------------|",
    )
    text = text.replace(
        "| 本书 | 核心功能 | A | B | C | D（必读） | E（必读） | F（必读） |",
        "| 本书 | 核心功能 | A | B | C | D（必读） | E（必读） | F（必读） | G（必读） |",
    )
    text = text.replace(
        "|------|----------|---|---|---|-----------|-----------|-----------|",
        "|------|----------|---|---|---|-----------|-----------|-----------|-----------|",
    )
    out = []
    n = 0
    for line in text.splitlines():
        if line.startswith("| **Ch") and line.count("|") == 9:
            parts = line.split("|")
            m = re.match(r"\s*\*\*Ch(\d+)\*\*", parts[1])
            gcell = OUR_TO_G.get(int(m.group(1)), "—") if m else "—"
            parts = parts[:9] + [f" {gcell} "] + parts[9:]
            line = "|".join(parts)
            n += 1
        out.append(line)
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"inserted G column rows={n}")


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
        entries = analyze_g(ch)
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
            print(f"  G Ch{ch['num']} hits={len(entries)}")

    (book_dir / "_summary.json").write_text(
        json.dumps(
            {
                "book": BOOK,
                "name": BOOK_NAME,
                "path": "参考文章/天才中场，我入西班牙带飞世界杯.txt",
                "chapters": len(chapters),
                "missing": missing,
                "total_entries": sum(len(p["entries"]) for p in payloads),
                "note": "必读。进球仪式可借。禁全能中场/抽卡/入西班牙/女主。",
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
        old_rows = [r for r in old_rows if not r.startswith("G,")]
    if not old_rows:
        old_rows = ["书,章,标题,起始行,字数,命中模块数,模块列表"]
    for p in payloads:
        title = p["title"].replace(",", "，")[:40]
        mods = ",".join(e["module"][:3] for e in p["entries"])
        old_rows.append(
            f"{BOOK},{p['chapter']},{title},L{p['start_line']},{p['chars']},{len(p['entries'])},{mods}"
        )
    idx_path.write_text("\n".join(old_rows) + "\n", encoding="utf-8-sig")

    append_module_g(all_by_module)
    write_jingdu(chapters, payloads)
    insert_g_column()
    print("DONE G", {k: len(v) for k, v in all_by_module.items() if v})


if __name__ == "__main__":
    main()

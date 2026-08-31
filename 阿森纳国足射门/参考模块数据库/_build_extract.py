# -*- coding: utf-8 -*-
"""
Extract craft snippets from reference novels A/B/C into numbered module DBs.
Does NOT dump full copyrighted chapters — stores short windows + craft tags for rewriting.
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了")
REF = ROOT / "参考文章"
OUT = ROOT / "参考模块数据库"
RAW = OUT / "raw_extract"
MOD = OUT / "modules"

BOOKS = {
    "A": REF / "足球球盲太子开局梭哈长传" / "足球：国足开除，转身捧起欧洲杯.txt",
    "B": REF / "满级传球的我，梅西C罗馋哭了.txt",
    "C": REF / "开局点满球王属性，梅西惊呆了.txt",
}

# module_id -> (title, keywords, max_hits_per_book)
MODULES = {
    "M01_比赛": (
        "比赛/踢球",
        [
            "开球",
            "助攻",
            "直塞",
            "看台",
            "解说",
            "进球",
            "角球",
            "任意球",
            "越位",
            "换人",
            "半场",
            "终场",
            "门将",
            "头球",
            "传中",
            "反击",
            "逼抢",
            "越位",
            "哨响",
            "比分",
        ],
        40,
    ),
    "M02_发布会": (
        "发布会/混合区采访",
        [
            "发布会",
            "记者问",
            "新闻发布会",
            "混合区",
            "接受采访",
            "面对镜头",
            "媒体",
            "提问",
            "赛后采访",
            "麦克风",
        ],
        25,
    ),
    "M03_恋爱": (
        "快速谈恋爱/约会吃饭",
        [
            "请你吃饭",
            "女朋友",
            "约会",
            "餐厅",
            "丽娜",
            "牵手",
            "亲吻",
            "告白",
            "心动",
            "一起吃饭",
            "咖啡馆",
            "送她",
            "拥抱",
        ],
        30,
    ),
    "M04_队友训练": (
        "队友/训练/恢复日闲聊",
        [
            "训练场",
            "恢复性训练",
            "恢复训练",
            "拉伸",
            "对抗",
            "传球训练",
            "队友",
            "更衣室训练",
            "加练",
            "腿酸",
            "累不累",
            "慢跑",
            "热身",
            "战术板",
            "锥桶",
        ],
        35,
    ),
    "M05_广告": (
        "拍广告/代言/商务",
        [
            "广告",
            "代言",
            "品牌",
            "耐克",
            "阿迪",
            "拍摄",
            "摄影棚",
            "商务",
            "合同",
            "代言费",
            "杂志",
            "海报",
        ],
        20,
    ),
    "M06_大巴": (
        "赛后/客场大巴",
        [
            "大巴",
            "巴士",
            "回程",
            "车上",
            "车厢",
            "前往球场",
            "坐上了大巴",
            "球队大巴",
        ],
        20,
    ),
    "M07_女友聊天": (
        "和女朋友聊天/短信",
        [
            "短信",
            "微信",
            "手机震",
            "回消息",
            "发来",
            "聊天",
            "语音",
            "太棒了",
            "你都瘦了",
            "早点睡",
            "剪辑",
        ],
        25,
    ),
    "M08_更衣室恢复": (
        "更衣室/赛后恢复",
        [
            "更衣室",
            "冰袋",
            "按摩",
            "冲澡",
            "洗澡",
            "换衣",
            "护腿板",
            "队医",
            "香蕉",
            "电解质",
            "蛋白",
            "毛巾",
        ],
        30,
    ),
    "M09_庆祝": (
        "进球/助攻庆祝",
        [
            "传得漂亮",
            "搂住",
            "扑上去",
            "击掌",
            "庆祝",
            "抱住",
            "滑跪",
            "角旗",
            "这脚传",
            "喂得",
        ],
        25,
    ),
    "M10_论坛媒体": (
        "论坛/网民/国内舆论",
        [
            "贴吧",
            "论坛",
            "球迷",
            "弹幕",
            "热搜",
            "网友",
            "水军",
            "标题",
            "报社",
            "社死",
            "截图",
        ],
        25,
    ),
}


def load_lines(path: Path) -> list[str]:
    raw = path.read_bytes()
    for enc in ("utf-8-sig", "utf-8", "gb18030", "gbk"):
        try:
            return raw.decode(enc).splitlines()
        except Exception:
            continue
    raise RuntimeError(path)


def find_hits(lines: list[str], keywords: list[str], max_hits: int) -> list[dict]:
    """Return spaced hits: avoid clustering every line."""
    hits = []
    last_keep = -999
    # precompile
    for i, line in enumerate(lines):
        s = line.strip().replace("\u3000", "")
        if len(s) < 8:
            continue
        matched = [k for k in keywords if k in s]
        if not matched:
            continue
        if i - last_keep < 80:  # spacing
            continue
        # context window
        a = max(0, i - 2)
        b = min(len(lines), i + 4)
        window = [lines[j].strip().replace("\u3000", "") for j in range(a, b)]
        window = [w for w in window if w]
        snippet = " / ".join(window)[:280]
        hits.append(
            {
                "line": i + 1,
                "keys": matched[:3],
                "snippet": snippet,
            }
        )
        last_keep = i
        if len(hits) >= max_hits:
            break
    return hits


def craft_hint(module: str, keys: list[str], snippet: str) -> str:
    """Short craft tip — what to borrow as LAYER, not sentence."""
    tips = {
        "M01_比赛": "借层次：球路→对手反应→看台/解说→比分；一句一事写触球。",
        "M02_发布会": "借层次：记者提问完整句→教练/球员完整回答→可带不服或绕开；禁电报短答。",
        "M03_恋爱": "借层次：点菜/打趣/关心身体/玩笑；主角可愣可嘴笨；禁菜名清单。",
        "M04_队友训练": "借层次：问累不累/腿酸、损上一场、要球、对抗玩笑；禁泄未公布名单。",
        "M05_广告": "借层次：棚里灯光/造型师/重拍/台词别扭；商务谈条件用完整人话。",
        "M06_大巴": "借层次：耳机/刷手机/后排比划进球/有人吵有人睡；可接短信，勿每场报九点科尔尼。",
        "M07_女友聊天": "借层次：先夸或心疼→再约见面/交片；完整人话；禁派活腔与催睡复读。",
        "M08_更衣室恢复": "借层次：按摩/拉伸/香蕉电解质/换衣复盘；冰袋仅真伤；教练叮嘱说人话。",
        "M09_庆祝": "借层次：抱/扑/搂 + 直夸这一脚；禁算账酷句与时间轴盖章。",
        "M10_论坛媒体": "借层次：两派吵架、完整跟帖大白话；禁半截电报楼。",
    }
    base = tips.get(module, "借层次与口吻，改写到读不出原文。")
    return f"{base} 触发词：{'/'.join(keys)}"


def main():
    OUT.mkdir(exist_ok=True)
    RAW.mkdir(exist_ok=True)
    MOD.mkdir(exist_ok=True)

    book_lines = {}
    for code, path in BOOKS.items():
        print("loading", code, path.name)
        book_lines[code] = load_lines(path)
        print(" ", len(book_lines[code]), "lines")

    usage_rows = ["条目ID,模块,场景摘要,来源书,约行号,本书已用章,备注"]
    index_lines = [
        "# 参考模块数据库 · 总索引",
        "",
        "> 写法：写某类场面 → 打开对应模块 → 选**未用或久未用**的条目编号 → 只借层次/口吻改写 → 在 `用量对账.csv` 登记。",
        "> 禁止整段粘贴参考原文；条目里的 snippet 仅作定位，正文必须重写。",
        "",
        "## 模块一览",
        "",
        "| 模块ID | 名称 | 文件 |",
        "|--------|------|------|",
    ]

    for mid, (title, keywords, max_hits) in MODULES.items():
        entries = []
        raw_dump = {"module": mid, "title": title, "by_book": {}}
        seq = 0
        for code, lines in book_lines.items():
            hits = find_hits(lines, keywords, max_hits)
            raw_dump["by_book"][code] = hits
            for h in hits:
                seq += 1
                eid = f"{mid.split('_')[0]}-{code}{seq:03d}"
                # renumber per module globally at end — use Mxx-NNN
        # rebuild with global numbering
        all_hits = []
        for code, lines in book_lines.items():
            for h in find_hits(lines, keywords, max_hits):
                all_hits.append((code, h))

        md = [
            f"# {mid} · {title}",
            "",
            f"关键词池：{'、'.join(keywords[:12])}…",
            "",
            "每条含：ID｜来源｜写法借什么｜定位摘录（勿照搬）｜本书已用章",
            "",
            "---",
            "",
        ]
        for n, (code, h) in enumerate(all_hits, 1):
            eid = f"{mid[:3]}-{n:03d}"
            hint = craft_hint(mid, h["keys"], h["snippet"])
            # short scene label from first key
            scene = h["keys"][0]
            md.append(f"## {eid}")
            md.append(f"- **来源**：参考{code} 约 L{h['line']}")
            md.append(f"- **场景标签**：{scene}（触发：{'/'.join(h['keys'])}）")
            md.append(f"- **借什么（层次）**：{hint}")
            md.append(f"- **定位摘录（禁粘贴进正文）**：{h['snippet'][:200]}")
            md.append(f"- **本书已用章**：—")
            md.append("")
            usage_rows.append(
                f"{eid},{title},{scene},参考{code},L{h['line']},—,"
            )

        path = MOD / f"{mid}.md"
        path.write_text("\n".join(md), encoding="utf-8")
        (RAW / f"{mid}.json").write_text(
            json.dumps(
                {"module": mid, "title": title, "count": len(all_hits), "hits": [
                    {"id": f"{mid[:3]}-{i+1:03d}", "book": c, **h}
                    for i, (c, h) in enumerate(all_hits)
                ]},
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
        index_lines.append(f"| {mid} | {title} | [`modules/{mid}.md`](modules/{mid}.md) | 约{len(all_hits)}条 |")
        print(mid, "entries", len(all_hits))

    # fix index table header - I used 4 cols inconsistently
    index_lines = [
        "# 参考模块数据库 · 总索引",
        "",
        "> **怎么用**：写某类场面 → 打开对应 `modules/Mxx_*.md` → 选一条「本书已用章：—」或很久没用过的编号 → **只借层次/口吻改写** → 在 `用量对账.csv` 把该章写上。",
        ">",
        "> **硬规则**：禁止整段粘贴参考原文；同一条目不要连续两章复用；相邻同类场面尽量换编号。",
        ">",
        "> 参考书：A=国足开除欧洲杯｜B=满级传球｜C=点满球王属性",
        "",
        "## 模块一览",
        "",
        "| 模块ID | 名称 | 文件 |",
        "|--------|------|------|",
    ]
    for mid, (title, _, _) in MODULES.items():
        # recount from file
        text = (MOD / f"{mid}.md").read_text(encoding="utf-8")
        cnt = text.count("\n## M")
        index_lines.append(f"| `{mid}` | {title} | [modules/{mid}.md](modules/{mid}.md) · {cnt}条 |")

    index_lines += [
        "",
        "## 扩展模块（可继续加）",
        "",
        "- 需要新场面类型时：在本目录加 `M11_xxx.md`，条目从 `M11-001` 起编，并登记进本索引与 `用量对账.csv`。",
        "- 建议可加：酒店独处结算、赛前通道火药、国内直播解说加长、系统叮/获卡灌入…",
        "",
        "## 与章节功能 Map 的关系",
        "",
        "- `章节功能Map.md` 管「这章对应参考书哪类剧情功能」。",
        "- **本数据库**管「写比赛/训练/恋爱/大巴…时，具体可轮换的写法库存」。",
        "- 两者一起用：先查功能 Map 打开参考章，再查本库选未用编号改写。",
        "",
    ]
    (OUT / "README.md").write_text("\n".join(index_lines), encoding="utf-8")

    # rebuild usage csv cleanly from modules
    usage = ["条目ID,模块,场景标签,来源书,约行号,本书已用章,备注"]
    for mid in MODULES:
        data = json.loads((RAW / f"{mid}.json").read_text(encoding="utf-8"))
        title = data["title"]
        for h in data["hits"]:
            usage.append(
                f"{h['id']},{title},{h['keys'][0]},参考{h['book']},L{h['line']},—,"
            )
    (OUT / "用量对账.csv").write_text("\n".join(usage), encoding="utf-8-sig")

    # chapter ledger template
    (OUT / "章节选用记录.md").write_text(
        "\n".join(
            [
                "# 章节选用记录（写完必填）",
                "",
                "格式：每章一行或一块，列出本场用到的模块条目编号。",
                "",
                "## 示例",
                "",
                "### Ch21",
                "- M04-012 恢复日问腿酸",
                "- M07-003 女友短信先夸再约",
                "- M08-008 更衣室按摩+香蕉（非冰袋）",
                "",
                "---",
                "",
                "## 本书已记",
                "",
                "（从当前章开始往后填）",
                "",
            ]
        ),
        encoding="utf-8",
    )
    print("done")


if __name__ == "__main__":
    main()

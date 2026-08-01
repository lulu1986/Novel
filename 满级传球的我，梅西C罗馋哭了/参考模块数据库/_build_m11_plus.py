# -*- coding: utf-8 -*-
"""Build only M11–M15 extension modules; append usage CSV; refresh README rows."""
from __future__ import annotations

import json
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

NEW_MODULES = {
    "M11_系统叮获卡": (
        "系统叮/获卡灌入/属性结算",
        [
            "叮",
            "系统",
            "技能卡",
            "获得",
            "属性",
            "脑海",
            "灌入",
            "面板",
            "奖励",
            "球星",
            "卡背",
            "战力",
        ],
        30,
    ),
    "M12_通道火药": (
        "赛前通道/客场进场火药",
        [
            "通道",
            "护栏",
            "中指",
            "嘘声",
            "进场",
            "客场",
            "球迷谩骂",
            "竖中指",
            "飞吻",
            "死敌",
            "大巴车",
            "砸向",
        ],
        25,
    ),
    "M13_直播解说": (
        "国内直播/解说加长",
        [
            "詹俊",
            "詹骏",
            "张路",
            "直播间",
            "解说",
            "黄健祥",
            "乐视",
            "观众朋友们",
            "慢镜",
            "回放",
        ],
        30,
    ),
    "M14_酒店独处": (
        "酒店/公寓独处结算",
        [
            "酒店",
            "公寓",
            "关灯",
            "独处",
            "床头",
            "窗外",
            "面板",
            "属性提升",
            "躺在床上",
            "刷完卡",
        ],
        25,
    ),
    "M15_半场布置": (
        "半场更衣室/教练布置",
        [
            "半场",
            "战术板",
            "布置",
            "教练",
            "下半场",
            "别硬塞",
            "往边路",
            "中路",
            "换人",
            "调整",
        ],
        25,
    ),
}

CRAFT = {
    "M11_系统叮获卡": "借层次：叮→任务完成/获卡→脑海灌入要领与实战镜头→属性跳变→攥脚/脚感对上；禁只写卡背定格空收束；卡名独处亮。",
    "M12_通道火药": "借层次：客场嘘声/护栏手势→有名球员接住反应→进通道；禁匿名下流手势空镜；恐吓写成完整人话。",
    "M13_直播解说": "借层次：报名单/换人→夸具体那一脚→张路补一句；禁「答卷交了」电报腔；禁解说标签「张路接：」。",
    "M14_酒店独处": "借层次：进门→恢复动作轮换→系统结算→关灯；勿每场冰袋翻面+九点科尔尼。",
    "M15_半场布置": "借层次：谁/干什么/为什么说全；禁电报短句串；按比分换气氛，禁复读闷+灌水+咬护齿。",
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
    hits = []
    last_keep = -999
    for i, line in enumerate(lines):
        s = line.strip().replace("\u3000", "")
        if len(s) < 8:
            continue
        matched = [k for k in keywords if k in s]
        if not matched:
            continue
        if i - last_keep < 80:
            continue
        a, b = max(0, i - 2), min(len(lines), i + 4)
        window = [lines[j].strip().replace("\u3000", "") for j in range(a, b) if lines[j].strip()]
        snippet = " / ".join(window)[:280]
        hits.append({"line": i + 1, "keys": matched[:3], "snippet": snippet})
        last_keep = i
        if len(hits) >= max_hits:
            break
    return hits


def main():
    book_lines = {c: load_lines(p) for c, p in BOOKS.items()}
    usage_extra = []
    counts = {}

    for mid, (title, keywords, max_hits) in NEW_MODULES.items():
        all_hits = []
        for code, lines in book_lines.items():
            for h in find_hits(lines, keywords, max_hits):
                all_hits.append((code, h))

        tip = CRAFT[mid]
        md = [
            f"# {mid} · {title}",
            "",
            f"关键词池：{'、'.join(keywords[:10])}…",
            "",
            f"## 工艺卡总览",
            "",
            f"**借什么**：{tip}",
            "",
            "**选用**：按场景标签挑一条 → 改写进正文 → 登记已用章。",
            "",
            "---",
            "",
        ]
        prefix = mid[:3]
        for n, (code, h) in enumerate(all_hits, 1):
            eid = f"{prefix}-{n:03d}"
            scene = h["keys"][0]
            md += [
                f"## {eid}",
                f"- **来源**：参考{code} 约 L{h['line']}",
                f"- **场景标签**：{scene}（触发：{'/'.join(h['keys'])}）",
                f"- **借什么（层次）**：{tip} 触发词：{'/'.join(h['keys'])}",
                f"- **可写要点**：围绕「{scene}」拆成一句一事；完整大白话；勿与相邻章撞同一套动作。",
                f"- **禁写**：整段粘贴摘录；电报短句；本书已有口头禅复读。",
                f"- **定位摘录（禁粘贴进正文）**：{h['snippet'][:200]}",
                f"- **本书已用章**：—",
                "",
            ]
            usage_extra.append(f"{eid},{title},{scene},参考{code},L{h['line']},—,")

        (MOD / f"{mid}.md").write_text("\n".join(md), encoding="utf-8")
        (RAW / f"{mid}.json").write_text(
            json.dumps(
                {
                    "module": mid,
                    "title": title,
                    "count": len(all_hits),
                    "hits": [
                        {"id": f"{prefix}-{i+1:03d}", "book": c, **h}
                        for i, (c, h) in enumerate(all_hits)
                    ],
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
        counts[mid] = len(all_hits)
        print(mid, len(all_hits))

    # append usage csv
    csv_path = OUT / "用量对账.csv"
    old = csv_path.read_text(encoding="utf-8-sig")
    # drop previous M11+ if re-run
    lines = [ln for ln in old.splitlines() if not ln.startswith(("M11-", "M12-", "M13-", "M14-", "M15-"))]
    lines.extend(usage_extra)
    csv_path.write_text("\n".join(lines) + "\n", encoding="utf-8-sig")

    # write quick ref for extensions
    quick = '''# 速查 · 扩展场面池（M11—M15）

写系统结算、客场通道、解说加长、酒店独处、半场布置时，**先抽本表编号**，再到 `modules/M1x_*.md` 找定位。

---

## SYS · 系统叮 / 获卡灌入（M11）

| 编号 | 写法切口 |
|------|----------|
| SYS-001 | 叮一声 → 任务完成框完整写出 |
| SYS-002 | 奖励随机属性 → 属性提升——分项跳变 |
| SYS-003 | 获得技能卡 → 卡名独处亮出 |
| SYS-004 | 脑海灌入：要领 + 实战镜头叠进脑子 |
| SYS-005 | 脚感对上近日触球；攥脚/抬脚试一下收束 |
| SYS-006 | 综合战力跳一下（可维持） |
| SYS-007 | 禁：只写卡背定格、禁赛前泄露卡名 |
| SYS-008 | 禁：场上元解释「XX卡在脚感里显形」 |

---

## TUN · 通道 / 客场火药（M12）

| 编号 | 写法切口 |
|------|----------|
| TUN-001 | 进场嘘声一阵紧过一阵 |
| TUN-002 | 护栏比中指 → 立刻落到有名球员反应（回飞吻/笑骂） |
| TUN-003 | 通道里对手完整恐吓句（禁电报「新人？××。」） |
| TUN-004 | 客队席围巾不多但喊得卖力（人少卖力，禁嗓门却硬） |
| TUN-005 | 主队看台队歌压客队起哄 |
| TUN-006 | 禁：匿名观众脏话+肘击小品 |

---

## COM · 国内直播解说（M13）

| 编号 | 写法切口 |
|------|----------|
| COM-001 | 报大名单/换人灯牌，嗓子一紧 |
| COM-002 | 詹俊抬高声音夸具体那一脚 |
| COM-003 | 张路接着说：补一层对比/历史联想 |
| COM-004 | 慢镜回放落点，解说把线路说清 |
| COM-005 | 禁：「张路接：」「答卷交了」电报腔 |
| COM-006 | 禁：每场同一套开场句复读 |

---

## SOL · 酒店/公寓独处（M14）

| 编号 | 写法切口 |
|------|----------|
| SOL-001 | 刷卡进门 → 恢复动作（查 REC，勿冰袋复读） |
| SOL-002 | 系统结算放独处 |
| SOL-003 | 窗外车灯/夜色一句带过 |
| SOL-004 | 关灯前定闹钟即可，禁群发九点科尔尼模板 |
| SOL-005 | 可刷眼论坛后划掉，懒得吵 |

---

## HAF · 半场更衣室布置（M15）

| 编号 | 写法切口 |
|------|----------|
| HAF-001 | 按比分换气氛：落后/闷平/领先说法不同 |
| HAF-002 | 教练完整口语：谁、干什么、不听话怎样 |
| HAF-003 | 球员喘着气接一句具体抱怨（碰不到舒服球） |
| HAF-004 | 禁：边路有××。中路硬塞。我换人。电报串 |
| HAF-005 | 禁：闷+灌水+咬护齿每场复读 |

---

关联：`M11_系统叮获卡.md` · `M12_通道火药.md` · `M13_直播解说.md` · `M14_酒店独处.md` · `M15_半场布置.md`
'''
    (OUT / "速查_扩展场面池.md").write_text(quick, encoding="utf-8")

    # patch README module table
    readme = (OUT / "README.md").read_text(encoding="utf-8")
    # replace extension section
    new_rows = "\n".join(
        f"| `{mid}` | {NEW_MODULES[mid][0]} | [modules/{mid}.md](modules/{mid}.md) · {counts[mid]}条 |"
        for mid in NEW_MODULES
    )
    if "| `M10_论坛媒体`" in readme:
        # insert after M10 row
        marker = "| `M10_论坛媒体` | 论坛/网民/国内舆论 | [modules/M10_论坛媒体.md](modules/M10_论坛媒体.md) · 75条 |"
        if marker in readme and "M11_系统叮获卡" not in readme:
            readme = readme.replace(marker, marker + "\n" + new_rows)
        # replace 扩展模块 section
        old_ext = """## 扩展模块（可继续加）

- 需要新场面类型时：在本目录加 `M11_xxx.md`，条目从 `M11-001` 起编，并登记进本索引与 `用量对账.csv`。
- 建议可加：酒店独处结算、赛前通道火药、国内直播解说加长、系统叮/获卡灌入…
"""
        new_ext = """## 扩展模块（已加 M11—M15）

另见浓缩速查：[`速查_扩展场面池.md`](速查_扩展场面池.md)（SYS / TUN / COM / SOL / HAF）。

还可继续加：球迷场外偶遇、合同谈判桌、青训食堂、伤病康复日…
"""
        if old_ext in readme:
            readme = readme.replace(old_ext, new_ext)
        # update step 1 mention
        readme = readme.replace(
            "选 TALK/REC（及文末 BUS/SMS）编号",
            "选 TALK/REC/BUS/SMS，或 [`速查_扩展场面池.md`](速查_扩展场面池.md) 的 SYS/TUN/COM/SOL/HAF",
        )
        (OUT / "README.md").write_text(readme, encoding="utf-8")

    print("counts", counts)


if __name__ == "__main__":
    main()

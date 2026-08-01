# -*- coding: utf-8 -*-
"""
Read reference books A/B/C chapters 1–200 end-to-end.
For each chapter, detect writing craft → assign to modules → fill DB.
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了")
REF = ROOT / "参考文章"
OUT = ROOT / "参考模块数据库"
CHDIR = OUT / "chapters_craft"
MOD = OUT / "modules"

BOOKS = {
    "A": (
        REF / "足球球盲太子开局梭哈长传" / "足球：国足开除，转身捧起欧洲杯.txt",
        "国足开除·欧洲杯",
    ),
    "B": (REF / "满级传球的我，梅西C罗馋哭了.txt", "满级传球"),
    "C": (REF / "开局点满球王属性，梅西惊呆了.txt", "点满球王"),
}

# module -> list of (tag, keywords)
MODULE_RULES: dict[str, list[tuple[str, list[str]]]] = {
    "M01_比赛": [
        ("开球/比分推进", ["开球", "比分", "半场", "终场", "哨响", "补时"]),
        ("传球/助攻破局", ["助攻", "直塞", "传球", "助攻成功", "精准传球"]),
        ("定位球/角球", ["角球", "任意球", "点球", "头球"]),
        ("逼抢/高压", ["逼抢", "高压", "反抢", "围抢"]),
        ("换人", ["换人", "替补上场", "第四官员"]),
    ],
    "M02_发布会": [
        ("发布会问答", ["发布会", "新闻发布会", "记者问", "提问"]),
        ("混合区采访", ["混合区", "接受采访", "赛后采访", "麦克风"]),
    ],
    "M03_恋爱": [
        ("约会吃饭", ["请你吃饭", "餐厅", "约会", "咖啡馆", "一起吃饭"]),
        ("亲密推进", ["牵手", "亲吻", "告白", "女朋友", "拥抱"]),
    ],
    "M04_队友训练": [
        ("训练课", ["训练场", "对抗", "热身", "加练", "传球训练"]),
        ("恢复日闲聊", ["恢复性训练", "恢复训练", "拉伸", "腿酸", "累不累"]),
        ("队友互动", ["队友", "更衣室里", "撞了撞", "拍了拍"]),
    ],
    "M05_广告": [
        ("代言拍摄", ["广告", "代言", "摄影棚", "拍摄", "品牌", "耐克", "阿迪"]),
        ("商务合同", ["商务", "代言费", "赞助"]),
    ],
    "M06_大巴": [
        ("大巴车厢", ["大巴", "巴士", "回程", "球队大巴", "坐上了大巴"]),
    ],
    "M07_女友聊天": [
        ("短信微信", ["短信", "微信", "回消息", "手机震", "发来一条"]),
        ("夸/心疼", ["太棒了", "你都瘦了", "早点睡", "我好心疼"]),
    ],
    "M08_更衣室恢复": [
        ("更衣室", ["更衣室", "换衣", "护腿板", "毛巾"]),
        ("恢复动作", ["冰袋", "按摩", "队医", "冲澡", "香蕉", "拉伸"]),
    ],
    "M09_庆祝": [
        ("进球庆祝", ["庆祝", "搂住", "扑上去", "击掌", "滑跪", "传得漂亮", "抱住"]),
    ],
    "M10_论坛媒体": [
        ("论坛网民", ["贴吧", "论坛", "网友", "热搜", "弹幕", "水军"]),
        ("媒体标题", ["标题", "报纸", "报社", "社死"]),
    ],
    "M11_系统叮获卡": [
        ("系统叮", ["叮", "系统提示", "任务完成", "奖励"]),
        ("获卡灌入", ["技能卡", "获得", "脑海", "面板", "属性提升", "球神系统", "绿茵"]),
    ],
    "M12_通道火药": [
        ("客场火药", ["通道", "护栏", "中指", "嘘声", "谩骂", "死敌", "进场"]),
    ],
    "M13_直播解说": [
        ("解说直播", ["解说", "直播间", "詹俊", "詹骏", "张路", "黄健祥", "观众朋友们"]),
    ],
    "M14_酒店独处": [
        ("独处结算", ["酒店", "公寓", "关灯", "床头", "躺在", "窗外"]),
    ],
    "M15_半场布置": [
        ("半场布置", ["半场", "战术板", "下半场", "布置", "调整战术"]),
    ],
    "M16_球迷场外": [
        ("场外偶遇", ["球迷", "要签名", "合影", "偶遇", "被围住", "索要签名"]),
    ],
    "M17_合同谈判": [
        ("合同谈判", ["合同", "年薪", "签约", "经纪人", "转会费", "解约金", "签字"]),
    ],
    "M18_青训食堂": [
        ("食堂日常", ["食堂", "吃饭", "餐厅里", "午餐", "晚餐", "端着盘子"]),
    ],
    "M19_伤病康复": [
        ("伤病康复", ["受伤", "伤缺", "康复", "队医检查", "伤病", "韧带", "脚踝伤"]),
    ],
}

MODULE_TITLES = {
    "M01_比赛": "比赛/踢球",
    "M02_发布会": "发布会/混合区采访",
    "M03_恋爱": "快速谈恋爱/约会吃饭",
    "M04_队友训练": "队友/训练/恢复日闲聊",
    "M05_广告": "拍广告/代言/商务",
    "M06_大巴": "赛后/客场大巴",
    "M07_女友聊天": "和女朋友聊天/短信",
    "M08_更衣室恢复": "更衣室/赛后恢复",
    "M09_庆祝": "进球/助攻庆祝",
    "M10_论坛媒体": "论坛/网民/国内舆论",
    "M11_系统叮获卡": "系统叮/获卡灌入/属性结算",
    "M12_通道火药": "赛前通道/客场进场火药",
    "M13_直播解说": "国内直播/解说加长",
    "M14_酒店独处": "酒店/公寓独处结算",
    "M15_半场布置": "半场更衣室/教练布置",
    "M16_球迷场外": "球迷场外偶遇/签名",
    "M17_合同谈判": "合同/转会谈判桌",
    "M18_青训食堂": "青训/一线队食堂日常",
    "M19_伤病康复": "伤病/康复日",
}

CRAFT_HINT = {
    "M01_比赛": "借层次：球路→对手反应→看台/解说→比分；一句一事写触球。",
    "M02_发布会": "借层次：完整提问→完整回答；可带不服或绕开。",
    "M03_恋爱": "借层次：点菜/打趣/关心；主角可愣可嘴笨；禁菜名清单。",
    "M04_队友训练": "借层次：问腿酸/损上一场/要球；禁泄未公布名单。",
    "M05_广告": "借层次：棚灯/重拍/台词别扭；商务条件说人话。",
    "M06_大巴": "借层次：耳机/刷手机/后排比划；勿报九点科尔尼模板。",
    "M07_女友聊天": "借层次：先夸或心疼→再约见面；完整人话。",
    "M08_更衣室恢复": "借层次：按摩/拉伸/补给轮换；冰袋仅真伤。",
    "M09_庆祝": "借层次：抱扑搂+直夸这一脚；禁算账酷句。",
    "M10_论坛媒体": "借层次：两派完整跟帖；禁半截电报楼。",
    "M11_系统叮获卡": "借层次：叮→完成/获卡→脑海灌入→属性跳；禁空卡背。",
    "M12_通道火药": "借层次：嘘声/手势→有名球员接住；恐吓完整人话。",
    "M13_直播解说": "借层次：报名单→夸具体脚→第二解说补一层。",
    "M14_酒店独处": "借层次：进门→恢复动作→系统结算→关灯。",
    "M15_半场布置": "借层次：按比分换气氛；教练口语写全谁干什么。",
    "M16_球迷场外": "借层次：被认出/要签名/合影；主角反应轮换，勿每场同一套。",
    "M17_合同谈判": "借层次：数字/年限/态度；禁在谈判桌当场敲背号（本书设定）。",
    "M18_青训食堂": "借层次：座位/打饭/损友挨坐；关心一句到位。",
    "M19_伤病康复": "借层次：队医结论/恢复训练强度/归队试触球；勿神医秒好无交代。",
}


def load_lines(path: Path) -> list[str]:
    raw = path.read_bytes()
    for enc in ("utf-8-sig", "utf-8", "gb18030", "gbk"):
        try:
            return raw.decode(enc).splitlines()
        except Exception:
            continue
    raise RuntimeError(path)


def parse_chapters(lines: list[str], max_ch: int = 200) -> list[dict]:
    """Return list of {num, title, start, end, text} for chapters 1..max_ch."""
    header_re = re.compile(r"^第\s*(\d+)\s*章\s*(.*)$")
    headers = []
    for i, line in enumerate(lines):
        s = line.strip().replace("\u3000", " ").strip()
        m = header_re.match(s)
        if m:
            num = int(m.group(1))
            title = (m.group(2) or "").strip()
            headers.append((num, title, i))
    # keep first occurrence of each chapter number in range
    seen = {}
    for num, title, i in headers:
        if 1 <= num <= max_ch and num not in seen:
            seen[num] = (title, i)
    ordered = sorted(seen.items(), key=lambda x: x[0])
    chapters = []
    for idx, (num, (title, start)) in enumerate(ordered):
        if idx + 1 < len(ordered):
            end = ordered[idx + 1][1][1]
        else:
            # until next header after max or +8000 lines cap
            end = min(len(lines), start + 6000)
            for j in range(start + 1, min(len(lines), start + 8000)):
                s = lines[j].strip().replace("\u3000", " ")
                m = header_re.match(s)
                if m and int(m.group(1)) != num:
                    end = j
                    break
        body = "\n".join(lines[start:end])
        chapters.append(
            {
                "num": num,
                "title": title,
                "start_line": start + 1,
                "end_line": end,
                "text": body,
                "chars": len(body),
            }
        )
    return chapters


def evidence_lines(text: str, keywords: list[str], limit: int = 2) -> list[str]:
    ev = []
    for line in text.splitlines():
        s = line.strip().replace("\u3000", "")
        if len(s) < 10 or len(s) > 120:
            continue
        if any(k in s for k in keywords):
            # skip pure chapter titles
            if re.match(r"^第\s*\d+\s*章", s):
                continue
            ev.append(s[:100])
            if len(ev) >= limit:
                break
    return ev


def analyze_chapter(ch: dict, book: str) -> list[dict]:
    """Return craft entries for this chapter."""
    text = ch["text"]
    entries = []
    for mid, rules in MODULE_RULES.items():
        for tag, keys in rules:
            # require at least one hit
            hits = sum(text.count(k) for k in keys)
            if hits < 1:
                continue
            # threshold: at least 2 hits OR 1 strong unique key
            strong = any(text.count(k) >= 1 and len(k) >= 3 for k in keys)
            if hits < 2 and not strong:
                continue
            if hits < 2:
                # single weak common word skip
                if keys[0] in ("叮", "系统", "合同", "球迷", "队友") and hits < 3:
                    continue
            ev = evidence_lines(text, keys, 2)
            if not ev:
                continue
            entries.append(
                {
                    "module": mid,
                    "tag": tag,
                    "book": book,
                    "ch": ch["num"],
                    "ch_title": ch["title"],
                    "start_line": ch["start_line"],
                    "hit_score": hits,
                    "evidence": ev,
                    "craft": CRAFT_HINT[mid],
                    "write_hint": f"参考{book}第{ch['num']}章《{ch['title'] or '无题'}》出现「{tag}」写法；改写时保留层次，换本书人名/队名/口吻。",
                }
            )
    # dedupe per module keep highest score tag
    best = {}
    for e in entries:
        mid = e["module"]
        if mid not in best or e["hit_score"] > best[mid]["hit_score"]:
            best[mid] = e
    return list(best.values())


def main():
    CHDIR.mkdir(parents=True, exist_ok=True)
    MOD.mkdir(parents=True, exist_ok=True)

    all_by_module: dict[str, list[dict]] = defaultdict(list)
    index_rows = ["书,章,标题,起始行,字数,命中模块数,模块列表"]

    for book, (path, name) in BOOKS.items():
        print(f"=== Loading {book} {name}")
        lines = load_lines(path)
        chapters = parse_chapters(lines, 200)
        print(f"  parsed chapters: {len(chapters)} (want ~200)")
        # fill missing numbers note
        have = {c["num"] for c in chapters}
        missing = [i for i in range(1, 201) if i not in have]
        if missing:
            print(f"  missing chapter nums (first 20): {missing[:20]}")

        book_dir = CHDIR / book
        book_dir.mkdir(exist_ok=True)
        book_summary = []

        for ch in chapters:
            entries = analyze_chapter(ch, book)
            payload = {
                "book": book,
                "book_name": name,
                "chapter": ch["num"],
                "title": ch["title"],
                "start_line": ch["start_line"],
                "end_line": ch["end_line"],
                "chars": ch["chars"],
                "modules_hit": [e["module"] for e in entries],
                "entries": entries,
            }
            (book_dir / f"Ch{ch['num']:03d}.json").write_text(
                json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
            )
            for e in entries:
                all_by_module[e["module"]].append(e)
            mods = ",".join(e["module"][:3] for e in entries)
            index_rows.append(
                f"{book},{ch['num']},{ch['title'][:30]},L{ch['start_line']},{ch['chars']},{len(entries)},{mods}"
            )
            book_summary.append(payload)
            if ch["num"] % 50 == 0:
                print(f"  {book} Ch{ch['num']} hits={len(entries)}")

        (book_dir / "_summary.json").write_text(
            json.dumps(
                {
                    "book": book,
                    "name": name,
                    "chapters": len(chapters),
                    "missing": missing,
                    "total_entries": sum(len(c["entries"]) for c in book_summary),
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )

    # write/merge module markdown chapter sections
    usage_extra = []
    for mid, title in MODULE_TITLES.items():
        entries = all_by_module.get(mid, [])
        # sort by book, chapter
        entries.sort(key=lambda e: (e["book"], e["ch"]))
        # limit very huge modules? User said fill full - keep all but cap evidence
        section = [
            "",
            "---",
            "",
            f"# 章级精读入库（三本参考书 Ch1—200）· {mid}",
            "",
            f"> 本段由逐章扫描生成，共 {len(entries)} 条。编号格式：`{mid[:3]}-CH-书章号`。只借层次，禁粘贴证据句进正文。",
            "",
        ]
        for e in entries:
            eid = f"{mid[:3]}-CH-{e['book']}{e['ch']:03d}"
            section += [
                f"## {eid}",
                f"- **来源**：参考{e['book']} 第{e['ch']}章《{e['ch_title'] or '无题'}》（约 L{e['start_line']}）",
                f"- **场景标签**：{e['tag']}",
                f"- **借什么（层次）**：{e['craft']}",
                f"- **章内写法提示**：{e['write_hint']}",
                f"- **证据句（禁粘贴）**：{' ｜ '.join(e['evidence'])}",
                f"- **本书已用章**：—",
                "",
            ]
            usage_extra.append(
                f"{eid},{title},{e['tag']},参考{e['book']}Ch{e['ch']},L{e['start_line']},—,"
            )

        path = MOD / f"{mid}.md"
        if path.exists() and mid.startswith("M") and int(mid[1:3]) <= 15:
            # append chapter section; remove old chapter section if re-run
            old = path.read_text(encoding="utf-8")
            cut = old.find("# 章级精读入库")
            if cut >= 0:
                # also cut preceding ---
                cut2 = old.rfind("---", 0, cut)
                old = old[: cut2 if cut2 >= 0 else cut].rstrip() + "\n"
            path.write_text(old + "\n".join(section), encoding="utf-8")
        else:
            # new module file
            head = [
                f"# {mid} · {title}",
                "",
                f"## 工艺卡总览",
                "",
                f"**借什么**：{CRAFT_HINT[mid]}",
                "",
                "**选用**：挑一条章级条目 → 改写 → 登记已用章。",
                "",
            ]
            path.write_text("\n".join(head + section), encoding="utf-8")

        # raw json dump
        (OUT / "raw_extract" / f"{mid}_ch1_200.json").write_text(
            json.dumps(entries, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print(mid, "chapter-entries", len(entries))

    (CHDIR / "chapter_index.csv").write_text(
        "\n".join(index_rows), encoding="utf-8-sig"
    )

    # append usage — drop old CH- entries first
    csv_path = OUT / "用量对账.csv"
    old = csv_path.read_text(encoding="utf-8-sig").splitlines()
    kept = [ln for ln in old if "-CH-" not in ln.split(",")[0]]
    # also ensure header
    if not kept or not kept[0].startswith("条目ID"):
        kept = ["条目ID,模块,场景标签,来源书,约行号,本书已用章,备注"] + [
            ln for ln in kept if ln and not ln.startswith("条目ID")
        ]
    kept.extend(usage_extra)
    csv_path.write_text("\n".join(kept) + "\n", encoding="utf-8-sig")

    # stats
    stats = {mid: len(all_by_module.get(mid, [])) for mid in MODULE_TITLES}
    (CHDIR / "_fill_stats.json").write_text(
        json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("DONE stats", stats)


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""Supplemental rescan for sparse modules with richer keywords."""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

# reuse core from fill script via import
import importlib.util

ROOT = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\参考模块数据库")
spec = importlib.util.spec_from_file_location("fill", ROOT / "_fill_ch1_200.py")
fill = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fill)

# richer rules for sparse modules
EXTRA = {
    "M03_恋爱": [
        ("约会吃饭", ["请你吃饭", "请吃饭", "餐厅", "约会", "咖啡馆", "点菜", "请客", "一起吃", "西餐厅"]),
        ("亲密推进", ["牵手", "亲吻", "告白", "女朋友", "拥抱", "脸红", "心动", "喜欢你", "送她回家"]),
        ("女主互动", ["丽娜", "她笑着", "女孩", "教女"]),
    ],
    "M06_大巴": [
        ("大巴车厢", ["大巴", "巴士", "回程", "球队大巴", "坐上了大巴", "车上", "车厢", "前往球场的路上"]),
    ],
    "M07_女友聊天": [
        ("短信微信", ["短信", "微信", "回消息", "手机震", "发来", "聊天记录", "语音"]),
        ("夸/心疼", ["太棒了", "你都瘦了", "早点睡", "我好心疼", "小心身体", "别熬夜"]),
    ],
    "M14_酒店独处": [
        ("独处结算", ["酒店", "公寓", "关灯", "床头", "躺在", "窗外", "房间里", "自己回到"]),
    ],
    "M18_青训食堂": [
        ("食堂日常", ["食堂", "打饭", "端着盘子", "午餐", "晚餐", "早饭", "挨着坐", "餐厅", "吃早餐", "吃午饭"]),
    ],
}


def main():
    all_extra = defaultdict(list)
    for book, (path, name) in fill.BOOKS.items():
        lines = fill.load_lines(path)
        chapters = fill.parse_chapters(lines, 200)
        for ch in chapters:
            text = ch["text"]
            for mid, rules in EXTRA.items():
                best = None
                for tag, keys in rules:
                    hits = sum(text.count(k) for k in keys)
                    if hits < 2:
                        continue
                    ev = fill.evidence_lines(text, keys, 2)
                    if not ev:
                        continue
                    e = {
                        "module": mid,
                        "tag": tag,
                        "book": book,
                        "ch": ch["num"],
                        "ch_title": ch["title"],
                        "start_line": ch["start_line"],
                        "hit_score": hits,
                        "evidence": ev,
                        "craft": fill.CRAFT_HINT[mid],
                        "write_hint": f"参考{book}第{ch['num']}章《{ch['title'] or '无题'}》出现「{tag}」写法；改写时保留层次，换本书人名/队名/口吻。",
                    }
                    if best is None or hits > best["hit_score"]:
                        best = e
                if best:
                    all_extra[mid].append(best)

    # rewrite sparse module chapter sections completely from combined old+new unique by book+ch
    for mid, new_entries in all_extra.items():
        raw_path = ROOT / "raw_extract" / f"{mid}_ch1_200.json"
        old = []
        if raw_path.exists():
            old = json.loads(raw_path.read_text(encoding="utf-8"))
        merged = {}
        for e in old + new_entries:
            key = (e["book"], e["ch"])
            if key not in merged or e["hit_score"] > merged[key]["hit_score"]:
                merged[key] = e
        entries = sorted(merged.values(), key=lambda e: (e["book"], e["ch"]))
        title = fill.MODULE_TITLES[mid]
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
        path = ROOT / "modules" / f"{mid}.md"
        old_md = path.read_text(encoding="utf-8") if path.exists() else f"# {mid} · {title}\n"
        cut = old_md.find("# 章级精读入库")
        if cut >= 0:
            cut2 = old_md.rfind("---", 0, cut)
            old_md = old_md[: cut2 if cut2 >= 0 else cut].rstrip() + "\n"
        path.write_text(old_md + "\n".join(section), encoding="utf-8")
        raw_path.write_text(json.dumps(entries, ensure_ascii=False, indent=2), encoding="utf-8")
        print(mid, len(entries))


if __name__ == "__main__":
    main()

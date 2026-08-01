# -*- coding: utf-8 -*-
"""全文扫描：AI味/电报/装酷抽象（只报不改）"""
from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BODY = ROOT / "正文.txt"
OUT = Path(__file__).resolve().parent / "scan_AI味_三轮.txt"

# (标签, 正则, 是否整行短句)
PATTERNS: list[tuple[str, str]] = [
    ("装酷抽象", r"眼神复杂|气氛微妙|意味深长|若有所思|心头一暖|心头一紧|不由自主|下意识地(?:攥|握|点)"),
    ("节拍电报", r"节拍(?:带住|带着|稳住|你来带)|带着节拍|出球节拍"),
    ("装酷短词", r"别飘|你少看|装进口袋|比嘴硬|真行(?![啊吗])|值钱|钉死了|找缝|撕缝|直缝"),
    ("空夸干净", r"传得.{0,4}干净|传球.{0,4}干净|传干净|落点干净|落点选得干净"),
    ("半截对白", r'^"[^"]{1,6}。"\s*$'),
    ("旁白短盖章", r"^(进了|平局|球还在|空当还在|不等|哨响|出脚|虎扑刷屏)。$"),
    ("短信电报旁白", r"手机震|他又?回[：:]|又一条[：:]|回说[^。]{0,20}又补"),
    ("解说标签", r"(?:詹俊|张路|贺炜|董路)接[：:]|答卷交了|他在交|标题就四个字"),
    ("AI安慰", r"平局难看.?可总比输强|总比输强"),
    ("嘲讽电报", r"传球挺帅.?下次禁区见|一停躲坎特？|封面出来了没？|你不生气？"),
    ("场面电报串", r"更衣室里(?:闷|很沉闷)。|扎卡(?:只顾着)?往嘴里灌水"),
    ("读嘴战术", r"嘴型很清楚"),
    ("元解释", r"卡在脚感里显形|脑海(?:里)?涌入|系统面板"),
    ("标签介绍", r"身体硬|支点强|身体不软|那套高压|缩成一团"),
    ("命令硬短信", r"跟我说清楚|装进口袋|别跟我比谁更累"),
    ("复读眨眼", r"俏皮的?眨眼表情"),
    ("算账庆祝", r"晚了十(?:来)?分钟.?但够用|总算及格"),
]

def main() -> None:
    lines = BODY.read_text(encoding="utf-8").splitlines()
    # 章号粗定位
    ch = 0
    ch_at: list[int] = []
    for i, line in enumerate(lines):
        m = re.match(r"^第([一二三四五六七八九十两〇零\d]+)章", line)
        if m:
            ch += 1
            ch_at.append(i)

    def line_to_ch(idx: int) -> int:
        c = 0
        for j, start in enumerate(ch_at):
            if idx >= start:
                c = j + 1
            else:
                break
        return c

    hits: list[tuple[int, int, str, str]] = []
    for i, line in enumerate(lines):
        s = line.strip()
        if not s or s.startswith("---") or s.startswith("第") and "章" in s[:6]:
            continue
        for tag, pat in PATTERNS:
            if re.search(pat, s):
                # 技能卡名「节拍」可略过部分
                if tag == "节拍电报" and ("技能" in s or "一阶" in s or "贝纳永" in s):
                    continue
                if tag == "元解释" and ("脑海" in s) and ("涌入" in s or "要领" in s):
                    # 获卡灌入合法，标低优先
                    tag = "获卡灌入(可留)"
                hits.append((line_to_ch(i), i + 1, tag, s[:120]))

    by_tag: dict[str, list] = defaultdict(list)
    for h in hits:
        by_tag[h[2]].append(h)

    out = []
    out.append(f"正文行数: {len(lines)}")
    out.append(f"命中合计: {len(hits)}（含可留）")
    out.append("")
    for tag in sorted(by_tag.keys(), key=lambda t: -len(by_tag[t])):
        items = by_tag[tag]
        out.append(f"## {tag} ×{len(items)}")
        for chn, ln, _, snip in items[:40]:
            out.append(f"  Ch{chn} L{ln}: {snip}")
        if len(items) > 40:
            out.append(f"  …另有 {len(items)-40} 条")
        out.append("")

    # 额外：孤立双字对白抽样
    short_dlg = []
    for i, line in enumerate(lines):
        if re.match(r'^"[^"]{1,8}"\s*$', line.strip()):
            short_dlg.append((line_to_ch(i), i + 1, line.strip()))
    out.append(f"## 短对白(≤8字整行) ×{len(short_dlg)}")
    for chn, ln, snip in short_dlg[:60]:
        out.append(f"  Ch{chn} L{ln}: {snip}")
    if len(short_dlg) > 60:
        out.append(f"  …另有 {len(short_dlg)-60} 条")

    OUT.write_text("\n".join(out), encoding="utf-8")
    print(f"wrote {OUT}")
    print(f"hits={len(hits)} short_dlg={len(short_dlg)}")

if __name__ == "__main__":
    main()

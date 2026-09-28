# -*- coding: utf-8 -*-
"""Extract how 参考A Ch1-100 actually write (from txt, not JSON)."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "参考文章" / "足球：国足开除，转身捧起欧洲杯.txt"
OUT = ROOT / "流水线" / "logs" / "抽取_参考A_Ch1-100_怎么写.md"

CHAPTER_RE = re.compile(r"^第(\d+)章[ \t]*(.*)$")
SPEAKER_RE = re.compile(
    r"([^\s，。！？、\"“”]{1,12})(?:说道|问道|喊道|笑道|吼道|答道|冷笑|拍了拍手|转过头)"
)
QUOTE_NAME_RE = re.compile(
    r"^[\s\u3000]*([^\s，。！？]{1,10})(?:说道|问道|喊道|笑道|吼道)[：:]?\s*$"
)

LAYER_PATTERNS = [
    ("顶撞/除名", re.compile(r"开除|领队|规矩|不给钱")),
    ("系统叮/发卡", re.compile(r"叮|技能卡|系统")),
    ("辱华/立赌", re.compile(r"华夏人|打赌|视频为证|爸爸")),
    ("进球", re.compile(r"球进了|破门|帽子戏法|世界波")),
    ("打偏/中柱", re.compile(r"打在|偏出|中柱|横梁|边网")),
    ("履约/兑账", re.compile(r"请|兑现|赌约|功能饮料|饭")),
    ("解约", re.compile(r"解约|合同|单方面")),
    ("锁门/更衣室", re.compile(r"更衣室|锁门|柜门")),
    ("试训/签约", re.compile(r"试训|签约|合同|周薪")),
    ("发布会", re.compile(r"发布会|记者")),
    ("大巴/进场", re.compile(r"大巴|球场|嘘声|通道")),
    ("邻座/队友嘴", re.compile(r"坐在.{0,8}旁边|手抖|格策|莱万|香川")),
    ("替补席观察", re.compile(r"替补席|坐在场边|看了")),
    ("换人/准备", re.compile(r"准备|换人|第四官员")),
    ("解说三轨", re.compile(r"詹骏|张路|解说|体育五套")),
    ("国内标题/论坛", re.compile(r"贴吧|论坛|热搜|标题|网友")),
    ("半场布置", re.compile(r"中场休息|更衣室里|半场")),
    ("打脸/嘴炮", re.compile(r"再说一遍|嘴巴|闭嘴|打脸")),
    ("铁桶/被封", re.compile(r"铁桶|密集|封死|砍叶")),
    ("丽娜/女主", re.compile(r"丽娜|女朋友|请吃饭")),
    ("报价/经纪人", re.compile(r"门德斯|报价|解约金|经纪人")),
]


def load_chapters(text: str) -> list[tuple[int, str, int, str]]:
    lines = text.splitlines()
    starts: list[tuple[int, int, str]] = []
    for i, line in enumerate(lines, 1):
        m = CHAPTER_RE.match(line.strip())
        if m:
            starts.append((int(m.group(1)), i, (m.group(2) or "").strip()))
    out = []
    for idx, (n, start, title) in enumerate(starts):
        end = starts[idx + 1][1] - 1 if idx + 1 < len(starts) else len(lines)
        body = "\n".join(lines[start : end])
        out.append((n, title, start, body))
    return out


def first_beats(body: str, n: int = 6) -> list[str]:
    paras = []
    for p in body.split("\n"):
        t = p.strip().replace("\u3000", "")
        if not t or t.startswith("第") and "章" in t[:6]:
            continue
        if t in {"----------------------------------------"}:
            continue
        paras.append(t)
        if len(paras) >= n:
            break
    return paras


def last_beats(body: str, n: int = 3) -> list[str]:
    paras = []
    for p in body.split("\n"):
        t = p.strip().replace("\u3000", "")
        if t:
            paras.append(t)
    return paras[-n:] if paras else []


def speakers(body: str) -> list[str]:
    names = []
    for line in body.split("\n"):
        t = line.strip().replace("\u3000", "")
        m = QUOTE_NAME_RE.match(t)
        if m:
            names.append(m.group(1))
            continue
        for m2 in SPEAKER_RE.finditer(t):
            names.append(m2.group(1))
    # keep order, unique
    seen = set()
    out = []
    for x in names:
        x = re.sub(r"^[\"“”']+|[\"“”']+$", "", x)
        if x and x not in seen and len(x) <= 8:
            seen.add(x)
            out.append(x)
    return out[:12]


def layers_in_order(body: str) -> list[str]:
    found = []
    seen = set()
    # scan in 800-char windows to keep order
    step = 400
    for i in range(0, len(body), step):
        chunk = body[i : i + step + 200]
        for name, pat in LAYER_PATTERNS:
            if name not in seen and pat.search(chunk):
                seen.add(name)
                found.append(name)
    return found


def one_line(s: str, limit: int = 42) -> str:
    s = re.sub(r"\s+", "", s)
    s = s.replace('"', "").replace("“", "").replace("”", "")
    if len(s) > limit:
        return s[:limit] + "…"
    return s


def main() -> None:
    text = SRC.read_text(encoding="utf-8")
    chapters = [c for c in load_chapters(text) if 1 <= c[0] <= 100]
    lines = [
        "# 抽取底稿 · 参考A Ch1–100 怎么写（脚本从正文抽，供人工表用）",
        "",
        f"源：`{SRC.as_posix()}`",
        "禁止把本文件原句贴进本书正文。",
        "",
        "| A | 标题 | L | 字 | 开场先写 | 谁开口 | 层次顺序 | 章停在 |",
        "|---|------|---|----|----------|--------|----------|--------|",
    ]
    for n, title, start, body in chapters:
        chars = len(re.sub(r"\s+", "", body))
        open_ = " / ".join(one_line(p, 28) for p in first_beats(body, 3))
        close_ = one_line(last_beats(body, 1)[0], 36) if last_beats(body, 1) else ""
        who = "、".join(speakers(body)) or "（少具名嘴）"
        lay = " → ".join(layers_in_order(body)) or "—"
        lines.append(
            f"| {n} | {title} | {start} | {chars} | {open_} | {who} | {lay} | {close_} |"
        )
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(chapters)} chapters)")


if __name__ == "__main__":
    main()

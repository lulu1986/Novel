# -*- coding: utf-8 -*-
"""卷一开篇 +2：旧 Ch3+ → +2。只动本书章号，保护参考 A–G 章号。"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

PROTECT = [
    r"对标参考A\s*Ch[\d～~\-–—]+",
    r"对标A\s*Ch[\d～~\-–—]+",
    r"参考A\s*Ch[\d～~\-–—]+",
    r"参考[A-G]\s*[·.]?\s*Ch[\d～~\-–—]+",
    r"学\s*[A-G]\s*Ch[\d～~\-–—]+",
    r"已读[A-G]\s*Ch[\d～~\-–—]+",
    r"(?<![A-Za-z])[A-G]\s+Ch[\d～~\-–—]+(?:\s*[～~\-–—]\s*\d+)*",
    r"M\d+-CH-[A-Z]\d+",
    r"校准_参考A_Ch\d+",
    r"Ch6-50_五镜",
    r"Ch51-100_三镜",
    r"Ch101-150",
    r"Ch93[–\-]200",
    r"Ch91[–\-]200",
    r"Ch201[–\-]300",
    r"章节大纲_Ch1-80",
    r"Ch1-80_执行总表",
    r"CLAUDE网页_Ch\d",
    r"上一本\s*Ch[\d～~\-–—／/、]+",
    r"Ch6[–\-]50 用五镜",
    r"Ch51[–\-]100",
    r"已稳禁写（Ch5",
]


def shift_n(n: int) -> int:
    return n + 2 if 3 <= n <= 80 else n


def protect(text: str):
    held = []

    def save(m):
        held.append(m.group(0))
        return f"\x00P{len(held) - 1}\x00"

    for pat in PROTECT:
        text = re.sub(pat, save, text)
    return text, held


def unprotect(text: str, held):
    def restore(m):
        return held[int(m.group(1))]

    return re.sub(r"\x00P(\d+)\x00", restore, text)


def shift_ch_token(m):
    a = shift_n(int(m.group(1)))
    rest = m.group(2) or ""
    if rest:
        dash = rest[0]
        b = shift_n(int(rest[1:]))
        return f"Ch{a}{dash}{b}"
    return f"Ch{a}"


def shift_book_chs(text: str) -> str:
    text, held = protect(text)
    text = re.sub(r"第(\d+)章", lambda m: f"第{shift_n(int(m.group(1)))}章", text)
    text = re.sub(
        r"Ch(\d+)([～~\-–—]\d+)?",
        shift_ch_token,
        text,
    )
    text = unprotect(text, held)
    # 章数口径：前5章发完亨利＋罗本 → 前7章（插入青年队两章）
    text = text.replace("前 5 章必须发完", "前 7 章必须发完")
    text = text.replace("前5章必须发完", "前7章必须发完")
    text = text.replace("前5章发完亨利", "前7章发完亨利")
    text = text.replace("1–80章", "1–82章")
    text = text.replace("1-80章", "1-82章")
    return text


def shift_map_book_col(text: str) -> str:
    """只改表格第一列 **ChN**，A–G 列不动。"""

    def repl(m):
        n = int(m.group(1))
        if 3 <= n <= 80:
            return f"| **Ch{n + 2}** |"
        return m.group(0)

    return re.sub(r"\|\s*\*\*Ch(\d+)\*\*\s*\|", repl, text)


def main():
    # 1) 总纲：先整体顺延本书章号，再回头插入新 Ch3/Ch4（在调用方用补丁）
    gang = ROOT / "阿森纳国足开除流_整合文本.txt"
    gang.write_text(shift_book_chs(gang.read_text(encoding="utf-8")), encoding="utf-8")

    sysf = ROOT / "系统文设定方案_阿森纳国足开除流.md"
    sysf.write_text(shift_book_chs(sysf.read_text(encoding="utf-8")), encoding="utf-8")

    hua = ROOT / "华国国际比赛日_全书规划.md"
    hua.write_text(shift_book_chs(hua.read_text(encoding="utf-8")), encoding="utf-8")

    cups = ROOT / "英格兰两杯_全书规划.md"
    cups.write_text(shift_book_chs(cups.read_text(encoding="utf-8")), encoding="utf-8")

    const = ROOT / ".cursor" / "rules" / "writing-constitution.mdc"
    const.write_text(shift_book_chs(const.read_text(encoding="utf-8")), encoding="utf-8")

    rnd = ROOT / ".cursor" / "rules" / "random-attr-reward.mdc"
    rnd.write_text(shift_book_chs(rnd.read_text(encoding="utf-8")), encoding="utf-8")

    mmap = ROOT / "章节功能Map.md"
    mt = mmap.read_text(encoding="utf-8")
    mt = shift_map_book_col(mt)
    mt = mt.replace("| Ch4末 罗本后 |", "| Ch6末 罗本后 |")
    mt = mt.replace("| Ch30 亨利满级 |", "| Ch32 亨利满级 |")
    mmap.write_text(mt, encoding="utf-8")

    print("shifted book chapter numbers")


if __name__ == "__main__":
    main()

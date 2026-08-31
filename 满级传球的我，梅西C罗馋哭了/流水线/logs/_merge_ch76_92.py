# -*- coding: utf-8 -*-
"""并 76–92 拖沓章；改四球旧账。只动第七十六章起。"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "正文.txt"

SEP = "\n----------------------------------------\n\n"
HDR = re.compile(r"^(第.+?章[　 ].+)$", re.M)


def split_chapters(text: str):
    matches = list(HDR.finditer(text))
    out = []
    for i, m in enumerate(matches):
        start = m.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        block = text[start:end]
        title = m.group(1).strip()
        body = block[len(m.group(1)) :].lstrip("\n")
        body = re.sub(r"\n*----------------------------------------\n*$", "", body).rstrip() + "\n"
        out.append((title, body))
    return text[: matches[0].start()] if matches else text, out


def cut_between(s: str, start: str, end: str | None, keep_end=True) -> str:
    a = s.find(start)
    if a < 0:
        return s
    if end is None:
        return s[a:]
    b = s.find(end, a)
    if b < 0:
        return s[a:]
    return s[a:] if not keep_end else s[a:b] + (end if keep_end else "")


def main():
    raw = SRC.read_text(encoding="utf-8")
    prefix, chs = split_chapters(raw)

    def take(name: str) -> tuple[str, str]:
        for t, b in chs:
            if t.startswith(name):
                return t, b
        raise KeyError(name)

    t76, b76 = take("第七十六章")
    t77, b77 = take("第七十七章")
    t78, b78 = take("第七十八章")
    t79, b79 = take("第七十九章")
    _, b80 = take("第八十章")
    _, b81 = take("第八十一章")
    _, b82 = take("第八十二章")
    _, b83 = take("第八十三章")
    _, b84 = take("第八十四章")
    _, b85 = take("第八十五章")
    _, b86 = take("第八十六章")
    _, b87 = take("第八十七章")
    _, b88 = take("第八十八章")
    _, b89 = take("第八十九章")
    _, b90 = take("第九十章")
    _, b91 = take("第九十一章")
    _, b92 = take("第九十二章")

    # 78：禁分钟号；章末窗外
    b78 = b78.replace("机会是在七十三分钟出现的。", "机会是在下半场后段出现的。")
    b78 = b78.replace("窗外没有风，很安静。\n\n没多久，睡着了。\n", "没多久，睡着了。\n")

    # 79：利物浦已进第5、第6球；禁余世民
    b79 = b79.replace(
        "二十次助攻，进球四个，得分参与二十四",
        "二十次助攻，进球六个，得分参与二十六",
    )
    b79 = b79.replace("俱乐部商务经理余世民提前到了", "俱乐部商务经理提前到了")
    b79 = b79.replace("转身往余世民那边走了。", "转身往商务经理那边走了。")
    b79 = b79.replace("余世民正在看手机上的时间", "商务经理正在看手机上的时间")
    b79 = b79.replace("余世民在上面调出了样片", "商务经理在上面调出了样片")
    b79 = b79.replace("余世民在另一边说收工了", "商务经理在另一边说收工了")

    # 80：删节礼日伊沃比复读
    b80 = re.sub(
        r"伊沃比从他旁边超过去，嘴里念了一句：\n\n"
        r"\"节礼日那天就该休息，结果又被叫来加练，腿都要跑平了。\"\n\n"
        r"说完他自己加速跑远了，没等人接话，背影消失在队伍前端。\n\n",
        "",
        b80,
    )

    # 81：砍恢复日慢跑，从回宿舍刷论坛起
    i = b81.find("他把训练包搁到门边")
    b81_keep = b81[i:] if i >= 0 else b81

    # 83：砍进门脱袜洗澡，只留任务叮
    i = b83.find("叮。")
    j = b83.find("他把面板收掉，在沙发里靠着，看着正前方的墙。")
    if i >= 0 and j >= 0:
        b83_keep = (
            b83[i:j]
            + "他把面板收掉。\n\n"
            "任务已经在那里了。今晚落点还飘，这一记不是现在就能送出去的。\n\n"
            "他把灯按掉，侧过身躺下来。\n"
        )
    else:
        b83_keep = b83

    b80m = b80.rstrip() + "\n\n" + b81_keep.rstrip() + "\n\n" + b82.rstrip() + "\n\n" + b83_keep
    b81m = b84.rstrip() + "\n\n" + b85
    b82m = b86.rstrip() + "\n\n" + b87
    b84m = b89.rstrip() + "\n\n" + b90
    b85m = b91.rstrip() + "\n\n" + b92

    new_tail = [
        (t76, b76),
        (t77, b77),
        (t78, b78),
        (t79, b79),
        ("第八十章　战前", b80m),
        ("第八十一章　先破", b81m),
        ("第八十二章　错位", b82m),
        ("第八十三章　老辣", b88),
        ("第八十四章　回敬", b84m),
        ("第八十五章　新法布雷加斯", b85m),
    ]

    # 前缀 + 1–75 原章 + 新 76–85
    keep = []
    for t, b in chs:
        if t.startswith("第七十六章"):
            break
        keep.append((t, b))

    parts = [prefix.rstrip() + "\n"]
    for t, b in keep + new_tail:
        parts.append(t + "\n\n" + b.rstrip() + SEP)

    out = "".join(parts)
    # 文末不要多一个分隔线后的空白章
    out = re.sub(r"\n*----------------------------------------\n*$", "\n", out)
    SRC.write_text(out, encoding="utf-8")

    # 核对
    _, after = split_chapters(out)
    print("last10:")
    for t, b in after[-12:]:
        han = len(re.findall(r"[\u4e00-\u9fff]", t + b))
        print(f"  {han:5d}  {t}")
    assert any(t.startswith("第八十五章") for t, _ in after)
    assert not any("第九十二章" in t for t, _ in after)
    assert "进球四个" not in out[out.find("第七十六章") :]
    assert "余世民" not in out[out.find("第七十六章") :]
    print("ok")


if __name__ == "__main__":
    main()

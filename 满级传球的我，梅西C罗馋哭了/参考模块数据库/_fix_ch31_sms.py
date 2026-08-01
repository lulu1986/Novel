# -*- coding: utf-8 -*-
from pathlib import Path

p = Path(__file__).resolve().parent.parent / "正文.txt"
raw = p.read_text(encoding="utf-8")

start = raw.find("丽莎发来：")
if start < 0:
    print("no more 丽莎发来")
else:
    # find start of paragraph: go back to 手机亮了一下
    block_start = raw.rfind("手机亮了一下。", 0, start)
    # end after her完整的话 quote closes and blank line before 酒店房间里
    end_marker = "酒店房间里，他在地毯上压了两分钟大腿后侧"
    block_end = raw.find(end_marker, start)
    print("block_start", block_start, "block_end", block_end)
    old = raw[block_start:block_end]
    print("OLD LEN", len(old))
    print(old[:200])
    new = """手机在膝头上震了一下，屏幕亮得刺眼。

是丽莎。字一条条顶上来：

"补射那一下比助攻还干脆。鲁尼后头有没有再撞你？我有点心疼……集锦我导出来放摄像棚了，你回伦敦来拿好不好？"

他把屏幕上的反光蹭掉，才把整句敲出去：

"鲁尼瞪了我两眼，没再撞上，你别担心。三分稳住了。回伦敦我去棚里拿集锦——谢谢你。"

车厢颠了一截。过了几分钟屏幕又亮，她那头是一句完整的话：

"赢了也别得意。英媒明天多半又要吵，你们俩到底谁传得更核心——那些你先别看了。明天恢复课别迟到，好不好？我想当面把集锦给你。"

"""
    # preserve quote style from old
    if "“" in old:
        new = new.replace('"', "“").replace('"', "”")
        # fix botched replace - do properly
        new = """手机在膝头上震了一下，屏幕亮得刺眼。

是丽莎。字一条条顶上来：

“补射那一下比助攻还干脆。鲁尼后头有没有再撞你？我有点心疼……集锦我导出来放摄像棚了，你回伦敦来拿好不好？”

他把屏幕上的反光蹭掉，才把整句敲出去：

“鲁尼瞪了我两眼，没再撞上，你别担心。三分稳住了。回伦敦我去棚里拿集锦——谢谢你。”

车厢颠了一截。过了几分钟屏幕又亮，她那头是一句完整的话：

“赢了也别得意。英媒明天多半又要吵，你们俩到底谁传得更核心——那些你先别看了。明天恢复课别迟到，好不好？我想当面把集锦给你。”

"""
    raw2 = raw[:block_start] + new + raw[block_end:]
    p.write_text(raw2, encoding="utf-8")
    print("done; remaining", raw2.count("丽莎发来："), raw2.count("他回："), raw2.count("林越回："))

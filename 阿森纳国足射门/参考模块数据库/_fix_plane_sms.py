# -*- coding: utf-8 -*-
from pathlib import Path

p = Path(__file__).resolve().parent.parent / "正文.txt"
raw = p.read_text(encoding="utf-8")

old = """飞机起飞后，窗外的城市灯火慢慢缩小。林越靠在椅背上闭了会儿眼。手机亮了一下，是丽莎发来的消息：

\"红星那边喊得那么凶，你还能把那脚球传进去——我替你捏了一整晚的汗。\"

\"飞机上先闭眼歇着，落地了给我报个平安。明天训练我在摄像棚等你，助攻那脚我留了轨。\"

他想了想，回过去：

\"落地给你报平安。那脚球我也高兴，明天摄像棚见。\"
"""
# file uses normal ASCII quotes likely
marker = "是丽莎发来的消息："
i = raw.find(marker)
print("idx", i)
if i < 0:
    raise SystemExit(0)
# expand to full block
start = raw.rfind("飞机起飞后", 0, i)
end = raw.find("这一次助攻也记进了全赛季的数据。", i)
print(repr(raw[start:end][:120]))
new = """飞机起飞后，窗外的城市灯火慢慢缩小。林越靠在椅背上闭了会儿眼。座位扶手上的手机忽然震了一下，把睡意震散。

他侧过身挡着过道灯光，屏幕上是丽莎的字：

"红星那边喊得那么凶，你还能把那脚球传进去——我替你捏了一整晚的汗。"

"飞机上先闭眼歇着，落地了给我报个平安。明天训练我在摄像棚等你，助攻那脚我留了轨。"

机舱广播响了一声。他等广播停了，才把整句敲出去：

"落地给你报平安。那脚球我也高兴，明天摄像棚见。"

"""
# match quote style
chunk = raw[start:end]
if "“" in chunk:
    new = new.replace('"', "\u201c", 1)
    # better rebuild with curly
    new = """飞机起飞后，窗外的城市灯火慢慢缩小。林越靠在椅背上闭了会儿眼。座位扶手上的手机忽然震了一下，把睡意震散。

他侧过身挡着过道灯光，屏幕上是丽莎的字：

\u201c红星那边喊得那么凶，你还能把那脚球传进去——我替你捏了一整晚的汗。\u201d

\u201c飞机上先闭眼歇着，落地了给我报个平安。明天训练我在摄像棚等你，助攻那脚我留了轨。\u201d

机舱广播响了一声。他等广播停了，才把整句敲出去：

\u201c落地给你报平安。那脚球我也高兴，明天摄像棚见。\u201d

"""
raw2 = raw[:start] + new + raw[end:]
p.write_text(raw2, encoding="utf-8")
print("remaining 发来的消息", raw2.count("是丽莎发来的消息"))
print("remaining 回过去", raw2.count("回过去："))
print("remaining 丽莎发来：", raw2.count("丽莎发来："))
print("remaining 他回：", raw2.count("他回："))

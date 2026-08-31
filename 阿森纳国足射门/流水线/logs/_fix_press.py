# -*- coding: utf-8 -*-
from pathlib import Path
p = Path(__file__).resolve().parents[2] / "正文.txt"
t = p.read_text(encoding="utf-8")
a = (
    "林越把眼睛收回来，往中圈走，重新找开球的位置，脚踩在草皮上，往前走。\n\n"
    "温格朝场内喊：\n\n"
    '"压上去！"\n\n'
    "声音是那种忍不住的急，不长，就三个字，但带着力气，在场上的噪音里传出来，场上的人都听见了。"
)
b = (
    "林越把眼睛收回来，往中圈走，重新找开球的位置，脚踩在草皮上，往前走。\n\n"
    "温格冲中场喊：\n\n"
    '"别停在后场！把球倒出去再打！"\n\n'
    "声音急，不长，在场上的噪音里还是能听见。场上的人都听见了。"
)
print("found", t.count(a))
if t.count(a) == 1:
    p.write_text(t.replace(a, b, 1), encoding="utf-8")
    print("ok")
else:
    i = t.find("声音是那种忍不住的急")
    print(repr(t[i - 150 : i + 90]))

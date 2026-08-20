# -*- coding: utf-8 -*-
from pathlib import Path
p = Path(__file__).resolve().parents[2] / "正文.txt"
t = p.read_text(encoding="utf-8")
a = "林越骂了一句，揉了下肩膀，退回去。"
b = "林越嘴里骂道：\"这也不吹？\"揉了下肩膀，退回去。"
print(t.count(a))
p.write_text(t.replace(a, b, 1), encoding="utf-8")

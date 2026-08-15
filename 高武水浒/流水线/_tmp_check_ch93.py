# -*- coding: utf-8 -*-
from pathlib import Path
t = Path(r"C:\Users\xiaol\Desktop\小说\高武水浒\正文.txt").read_text(encoding="utf-8")
i = t.find("# 第九十三章")
ch = t[i:]
print("吴用", ch.count("吴用"))
print("刘唐是我杀的", "刘唐是我杀的" in ch)
print("高俅", "高俅" in ch)
print("我没打算坐", "我没打算坐" in ch)
print("踏影", [x for x in ch.splitlines() if "踏影" in x])
print("lines", ch.count("\n"))

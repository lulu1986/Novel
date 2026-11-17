# -*- coding: utf-8 -*-
import os, shutil
root = r"c:\Users\xiaol\Desktop\小说\末日重生"
src = os.path.join(root, "08_QA", "CHATGPT_HANDOFF.md")
text = open(src, encoding="utf-8").read()
han = sum(1 for c in text if "\u4e00" <= c <= "\u9fff")
hist = os.path.join(root, "08_QA", "history")
os.makedirs(hist, exist_ok=True)
dst = os.path.join(hist, "CHATGPT_HANDOFF_20261115_phase2.md")
shutil.copy2(src, dst)
# remove copyright extracts
for name in ("_extract_a.txt", "_extract_b.txt", "_extract_c.txt", "_extract_d.txt"):
    p = os.path.join(root, "99_TOOLS", "this_round", name)
    if os.path.isfile(p):
        os.remove(p)
print("chars", len(text))
print("han", han)
print("history", os.path.isfile(dst))

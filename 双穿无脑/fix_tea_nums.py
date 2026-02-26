import re

file_path = "章节规划.txt"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# The state now: new tea chapters are numbered 184-188 (wrong, should be 179-183)
# Old chapters that were shifted are also 184+ (correct numbering)
# The duplicates around 184-188 were detected.
# 
# Fix: rename the NEW tea chapters from 184->179, 185->180, 186->181, 187->182, 188->183
# The new tea chapters are identifiable by their content:
# 184 发现蜀茶, 185 失传极品, 186 警局抢茶, 187 茶叶博览会, 188 拍出天价
# 
# Strategy: We'll do precise string replacements on the specific lines.

fixes = [
    ("第184章  发现蜀茶", "第179章  发现蜀茶"),
    ("第185章  失传极品", "第180章  失传极品"),
    ("第186章  警局抢茶", "第181章  警局抢茶"),
    ("第187章  茶叶博览会", "第182章  茶叶博览会"),
    ("第188章  拍出天价", "第183章  拍出天价"),
]

for old, new in fixes:
    content = content.replace(old, new, 1)  # only replace first occurrence

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Fixed tea chapter numbering.")

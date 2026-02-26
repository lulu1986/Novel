import re

file_path = "章节规划.txt"

with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

# Remove lines that start with the duplicate chapters 190-193 (the old tea chapters)
duplicate_starts = [
    "第190章  极品蜀茶",
    "第191章  警局抢茶",
    "第192章  茶叶博览会",
    "第193章  拍出天价",
]

new_lines = []
for line in lines:
    stripped = line.strip()
    if any(stripped.startswith(s) for s in duplicate_starts):
        continue  # skip these 4 duplicate lines
    new_lines.append(line)

content = "".join(new_lines)

# Now renumber: chapters 194+ should decrease by 4
# Work from max down to 194 to avoid collision
all_nums = [int(m) for m in re.findall(r'第(\d{3,4})章', content)]
max_ch = max(all_nums) if all_nums else 999

for n in range(max_ch, 193, -1):
    old = f"第{n:03d}章"
    new = f"第{n-4:03d}章"
    content = content.replace(old, new)

# Also fix appendix references if any
with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Done. Removed duplicate tea chapters and renumbered 194+ down by 4.")

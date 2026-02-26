import re

file_path = "章节规划.txt"

with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

# We need to remove the duplicate tea chapters which are now at 190-194
# "第190章  发现蜀茶"
# "第191章  失传极品"
# "第192章  警局抢茶"
# "第193章  茶叶博览会"
# "第194章  拍出天价"

duplicate_starts = [
    "第190章  发现蜀茶",
    "第191章  失传极品",
    "第192章  警局抢茶",
    "第193章  茶叶博览会",
    "第194章  拍出天价",
]

new_lines = []
for line in lines:
    stripped = line.strip()
    if any(stripped.startswith(s) for s in duplicate_starts):
        continue
    new_lines.append(line)

content = "".join(new_lines)

# Now renumber: chapters 195+ should decrease by 5
all_nums = [int(m) for m in re.findall(r'第(\d{3,4})章', content)]
max_ch = max(all_nums) if all_nums else 999

for n in range(195, max_ch + 1):
    old = f"第{n:03d}章"
    new = f"第{n-5:03d}章"
    content = content.replace(old, new)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Removed duplicate tea chapters and fixed numbering.")

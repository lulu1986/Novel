import re

file_path = "章节规划.txt"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Step 1: Insert 5 new tea chapters after 第178章 (after 诸葛亮入川主事)
new_chapters = """第179章  发现蜀茶              ——⚡吴凡在益州跟随诸葛亮拜访茶农·获赠一批顶贡蜀茶·随手塞进绿框带回现代
第180章  失传极品【现】         ——⚡吴凡把茶叶拿给苏妍手下茶叶顾问鉴定·对方沉默半晌说：这东西理论上应该已经绝种了·吴凡：我还有十麻袋
第181章  警局抢茶【现】         ——⚡陈薇顺手拿了一整罐去警局请同事喝·香味飘满三楼走廊·连局长办公室都冒出人·整罐十分钟抢空·吴凡哭笑不得
第182章  茶叶博览会【现】       ——⚡苏妍建议参加国际茶叶博览会·吴凡懒得去·苏妍拿着茶样去了·评委品了三遍·当场夺魁·现场茶商炸锅
第183章  拍出天价【现】         ——⚡博览会结束拍卖环节·极品蜀茶拍出克价十四万的天价·当天狂入数十亿·余额暴跳·苏妍打电话声音都在抖
"""

# Insert after 第178章 line
insert_after = "第178章  诸葛亮入川主事        ——⚡诸葛亮入益州处理政务·庞统则随刘备继续率军·完美分工\n"
content = content.replace(insert_after, insert_after + new_chapters, 1)

# Step 2: Now renumber all chapters from 179 (old) onwards, shifting +5
# Old 179 becomes 184, old 180 becomes 185, ..., etc.
# We need to find all "第NNN章" patterns where NNN >= 179 (after the insertion point)
# and increment them by 5.
# We do this carefully by working from highest number down to avoid double-replacement.

# Find the maximum chapter number in the file
all_ch_nums = [int(m) for m in re.findall(r'第(\d{3,4})章', content)]
max_ch = max(all_ch_nums) if all_ch_nums else 999

# We need to renumber the OLD chapters 179+ which are now appearing as "第179章" etc.
# but we already inserted NEW 179-183, so old 179 is already shifted by the insert.
# Actually after our text insert above, the old "第179章" line still exists verbatim.
# We need to shift all chapter references from old 179 upward.
# Strategy: replace from highest to lowest to avoid collision.

# Collect all chapter numbers that need shifting (old 179 to max_ch)
# After insertion, the file still has old numbering for 179+
# We shift 179 -> 184, 180 -> 185, ... up to max_ch

for n in range(max_ch, 178, -1):
    old = f"第{n:03d}章"
    new = f"第{n+5:03d}章"
    content = content.replace(old, new)

# Fix four-digit chapters if any
for n in range(max_ch, 178, -1):
    if n >= 1000:
        old = f"第{n}章"
        new = f"第{n+5}章"
        content = content.replace(old, new)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Done. Tea chapters inserted and renumbering complete.")

import io, re

with io.open('章节规划.txt', 'r', encoding='utf-8-sig') as f:
    lines = f.readlines()

# Search for ten_year or recognition chapters in Vol6/7 area
for i, l in enumerate(lines[680:850], 681):
    if re.match(r'^第\d+章', l) and ('年后' in l or '认出' in l):
        print(f"L{i}: {l.strip()[:80]}")

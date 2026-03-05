import io, re

with io.open('章节规划.txt', 'r', encoding='utf-8-sig') as f:
    lines = f.readlines()

# Print lines 685-850 with line numbers, showing chapter headings only
count = 0
for i, l in enumerate(lines[684:849], 685):
    m = re.match(r'^第(\d+)章', l)
    if m:
        count += 1
        print(f"L{i} [#{count}] ch{m.group(1)}: {l[8:50].strip()}")
    elif '第七卷' in l or '本卷結束' in l or '本卷结束' in l:
        print(f"L{i} --- {l.strip()[:60]}")

print(f"\nTotal chapter entries: {count}")

import io
with io.open('章节规划.txt','r',encoding='utf-8-sig') as f:
    lines = f.readlines()

print(f"Total lines: {len(lines)}")
for i, l in enumerate(lines[680:860], 681):
    ls = l.rstrip()
    if any(x in ls for x in ['第七卷', '附录', '本卷结束', '═══', '───']):
        print(f"L{i}: {repr(ls[:80])}")

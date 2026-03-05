# -*- coding: utf-8 -*-
import io, re, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with io.open('章节规划.txt', encoding='utf-8-sig') as f:
    lines = f.readlines()

in_range = False
for i, line in enumerate(lines, 1):
    ch_match = re.search(r'第(\d+(?:\.\d+)?)章', line)
    if ch_match:
        try:
            num = float(ch_match.group(1))
        except:
            continue
        if num >= 80:
            in_range = True
        else:
            in_range = False
    if in_range and ch_match and '已写' not in line:
        print(f'{i}: {line.rstrip()[:110]}')

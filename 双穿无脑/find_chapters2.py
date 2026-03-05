import io, re

with io.open('章节规划.txt', 'r', encoding='utf-8-sig') as f:
    lines = f.readlines()

# Search for "二十年后被认出" and "你认错人了"  
for kw in ['二十年后', '认错人', '你认错']:
    for i, l in enumerate(lines):
        if kw in l:
            print(f"L{i+1}: {l.strip()[:80]}")

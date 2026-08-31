# -*- coding: utf-8 -*-
from pathlib import Path
import re
lines = Path(r'c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt').read_text(encoding='utf-8').splitlines()

print('=== short standalone quotes (len<=16) ===')
for i, l in enumerate(lines, 1):
    s = l.strip()
    m = re.fullmatch(r'"([^"]+)"', s)
    if not m:
        continue
    q = m.group(1)
    if len(q) <= 16:
        print(f'{i}: {s}')

print('\n=== inline 有人喊/回 short ===')
pat = re.compile(r'有人(?:喊|回|刷|写|补|贴|甩)[「"\']?([^」"\']{0,30})')
for i, l in enumerate(lines, 1):
    if '有人喊' in l or '有人回' in l or '有人刷' in l or '有人写' in l:
        if len(l) < 80 or '好不好' not in l:
            # show suspicious short forum
            if '"' in l and len(l) < 100:
                print(f'{i}: {l}')

print('\n=== telegram-ish narration one-liners ===')
keys = ['终场哨响。', '哨响。', '进了。', '一比零。', '二比零。', '三比零。', '零比零。', '漂亮。', '够了。', '行。', '知道了。', '心里已经定了。', '一分带走。']
for i, l in enumerate(lines, 1):
    s = l.strip()
    if s in keys or (s.startswith('"') and s.endswith('"') and s[1:-1] in ['行。', '好。', '知道了。', '漂亮。', '进了。', '够了。']):
        print(f'{i}: {s}')

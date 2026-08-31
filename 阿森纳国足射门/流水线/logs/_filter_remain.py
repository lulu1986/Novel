# -*- coding: utf-8 -*-
from pathlib import Path
import re
hits = Path(r'c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\流水线\logs\_telegram_hits_v2.txt').read_text(encoding='utf-8').splitlines()
short = []
for h in hits:
    parts = h.split('|', 2)
    if len(parts) < 3:
        continue
    ln, kind, s = parts
    if kind == 'NARR':
        short.append(h)
        continue
    m = re.fullmatch(r'"([^"]+)"', s.strip())
    q = m.group(1) if m else s
    if len(q) <= 16:
        short.append(f'{h}\tlen={len(q)}')
    elif len(q) <= 22 and (('！' in q) or ('？' in q)) and ('。' not in q) and (q.count('，') == 0):
        short.append(f'{h}\tlen={len(q)} shout')

out = Path(r'c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\流水线\logs\_telegram_remain.txt')
out.write_text('\n'.join(short), encoding='utf-8')
print('remain', len(short))
for x in short:
    print(x)

# -*- coding: utf-8 -*-
from pathlib import Path
import re

root = Path(r'c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了')
lines = (root / '正文.txt').read_text(encoding='utf-8').splitlines()

# 场上急喊/应声可短；系统可短
keep_kw = ('叮', '系统', '永动机', '一停', '技能', '一脚出球', '节拍短传')
field_kw = ('守住', '压上', '贴死', '倒！', '别停', '别黏', '顶住', '再挪', '护住', '出球', '传球', '球给他', '别散')

out = []
for i, l in enumerate(lines):
    s = l.strip()
    m = re.fullmatch(r'"([^"]+)"', s)
    if not m:
        continue
    q = m.group(1)
    if len(q) > 10:
        continue
    if any(k in q for k in keep_kw):
        continue
    # 纯场上急喊：短且带叹号、无句号因果
    if ('！' in q or '!' in q) and ('。' not in q) and len(q) <= 8:
        # still list if looks like praise telegram 传得漂亮 / 好球 already fixed
        if any(k in q for k in ('漂亮', '好球', '恭喜', '晚安', '加油')):
            out.append(f'{i+1}|PRAISE|{s}\tlen={len(q)}')
        continue
    out.append(f'{i+1}|SHORT|{s}\tlen={len(q)}')

path = root / '流水线' / 'logs' / '_telegram_dial_remain.txt'
path.write_text('\n'.join(out), encoding='utf-8')
print('hits', len(out))
for x in out:
    print(x)

# -*- coding: utf-8 -*-
from pathlib import Path
p = Path(r'c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt')
lines = p.read_text(encoding='utf-8').splitlines(keepends=True)
n = 0
for i, l in enumerate(lines):
    if '德比三脚场面助攻啊' in l:
        lines[i] = l.replace('德比三脚场面助攻啊', '德比三脚助攻啊')
        n += 1
    if '先等官方统计。不过这三脚场面是真的' in l:
        lines[i] = l.replace('先等官方统计。不过这三脚场面是真的', '先看完整场。不过这三脚是真的')
        n += 1
    if '半程官方助攻不是已经卡在十二了吗？媒体爱怎么记怎么记。' in l:
        nl = '\r\n' if l.endswith('\r\n') else ('\n' if l.endswith('\n') else '')
        lines[i] = '"曼城那场还停在十二，今晚这三脚一加上，联赛助攻直接到十五了。"' + nl
        n += 1
p.write_text(''.join(lines), encoding='utf-8')
t = p.read_text(encoding='utf-8')
print('patched', n)
print('bad', '卡在十二' in t, '场面助攻啊' in t)
print('good', '直接到十五了' in t, '从十二记变成了十五记' in t, '还是十五记' in t)

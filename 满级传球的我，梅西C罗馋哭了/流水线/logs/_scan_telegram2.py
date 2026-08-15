# -*- coding: utf-8 -*-
from pathlib import Path
import re
lines = Path(r'c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt').read_text(encoding='utf-8').splitlines()
out = []
ctx_words = ('虎扑', '弹幕', '楼下', '跟帖', '评论区', '贴吧', '直播楼', '论坛', '国内', '微博')
for i, l in enumerate(lines):
    s = l.strip()
    m = re.fullmatch(r'"([^"]+)"', s)
    if not m:
        if any(k in l for k in ('有人喊', '有人回', '有人刷', '有人写', '有人贴')):
            qs = re.findall(r'"([^"]{1,24})"', l)
            if qs or len(l) < 100:
                out.append(f'{i+1}|INLINE|{l}')
        if s in ('终场哨响。', '哨响。', '进了。', '一比零。', '二比零。', '三比零。', '零比零。'):
            out.append(f'{i+1}|NARR|{s}')
        continue
    q = m.group(1)
    if len(q) > 24:
        continue
    window = '\n'.join(lines[max(0, i - 6): i + 3])
    if any(w in window for w in ctx_words):
        out.append(f'{i+1}|FORUM|{s}')

Path(r'c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\流水线\logs\_telegram_hits.txt').write_text('\n'.join(out), encoding='utf-8')
print('hits', len(out))
for x in out:
    print(x)

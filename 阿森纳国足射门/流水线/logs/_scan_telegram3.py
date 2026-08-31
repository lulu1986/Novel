# -*- coding: utf-8 -*-
from pathlib import Path
import re
root = Path(r'c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了')
lines = (root / '正文.txt').read_text(encoding='utf-8').splitlines()
out = []
ctx_words = ('虎扑', '弹幕', '楼下', '跟帖', '评论区', '贴吧', '直播楼', '论坛', '国内', '微博', '直播间')
# 场上急喊可短，不进最终「待改」；只列论坛/弹幕/旁白电报
allow_short = set()
for i, l in enumerate(lines):
    s = l.strip()
    m = re.fullmatch(r'"([^"]+)"', s)
    if not m:
        if s in ('终场哨响。', '哨响。', '进了。', '一比零。', '二比零。', '三比零。', '零比零。', '2比2。', '1比0。', '3比1。'):
            out.append(f'{i+1}|NARR|{s}')
        continue
    q = m.group(1)
    # 字符数阈值（含标点）；半截门槛放宽到 30，并排除「已写满但短」的明显完整句
    if len(q) > 30:
        continue
    window = '\n'.join(lines[max(0, i - 8): i + 3])
    if any(w in window for w in ctx_words):
        out.append(f'{i+1}|FORUM|{s}')

out_path = root / '流水线' / 'logs' / '_telegram_hits_v2.txt'
out_path.write_text('\n'.join(out), encoding='utf-8')
print('hits', len(out))
for x in out:
    print(x)

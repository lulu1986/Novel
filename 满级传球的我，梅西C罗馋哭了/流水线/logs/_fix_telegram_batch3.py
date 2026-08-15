# -*- coding: utf-8 -*-
from pathlib import Path
import re
p = Path(r'c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt')
t = p.read_text(encoding='utf-8')

reps = [
(
'''"动图呢！要动图！"''',
'''"动图呢！要动图！谁有完整回放甩一个！"'''
),
(
'''"切尔西不要的，捡破烂骗热搜。"''',
'''"切尔西不要的，捡破烂骗热搜。助攻再多也洗不了态度。"'''
),
(
'''"这哪是踢球，分明是砍人。"''',
'''"这哪是踢球，分明是砍人。客场腿都要被蹬断了。"'''
),
(
'''拉卡泽特不停球，右脚推远角。

2比2。

詹俊吼出来：''',
'''拉卡泽特不停球，右脚推远角。

球滚进网窝，比分扳成二比二。

詹俊吼出来：'''
),
(
'''"传球手遇上高压就废，经典剧本。"''',
'''"传球手遇上高压就废，经典剧本。碰强队就原形毕露。"'''
),
(
'''"欧战跑满九十分钟，透支给你看？"''',
'''"欧战跑满九十分钟，透支给你看？体能跟得上才叫本事。"'''
),
(
'''"完了，曼城也要学红星盯死他。"''',
'''"完了，曼城也要学红星盯死他。发布会都放话了，客场直塞怕是难。"'''
),
(
'''"客场能从曼城手里拿到一分就够了。"''',
'''"客场能从曼城手里拿到一分就够了。别指望轻松带走三分。"'''
),
(
'''"嘴硬什么，上场夹住再说。"''',
'''"嘴硬什么，上场夹住再说。采访放狠话谁都会。"'''
),
(
'''"脚后跟磕传！终于不往死人堆里塞了！"''',
'''"脚后跟磕传！终于不往死人堆里塞了！费尔南迪尼奥差两步就断到了！"'''
),
(
'''"传球大师连射门都按传球算，绝了。"''',
'''"传球大师连射门都按传球算，绝了。进球也给你算成喂饼？"'''
),
(
'''"永久不征召，好大的官威。"''',
'''"永久不征召，好大的官威。通告写得比球还硬。"'''
),
(
'''"利物浦客场，谁不被掐？你行你上。"''',
'''"利物浦客场，谁不被掐？你行你上。高压里踢半场喘不上气。"'''
),
(
'''他鼻子有点发酸，却把话说明白了：

"我愿意。温格先生。"''',
'''他鼻子有点发酸，却把话说明白了：

"我愿意。温格先生，我跟你走。"'''
),
(
'''"谢谢你，丽莎。我会的。"''',
'''"谢谢你，丽莎。我会的，不会白白浪费这次机会。"'''
),
]

n=0
miss=[]
for o,ns in reps:
    if o in t:
        t=t.replace(o,ns,1)
        n+=1
    else:
        miss.append(o[:50])
p.write_text(t, encoding='utf-8')
print('ok', n)
for m in miss:
    print('MISS', m)

# full scan: standalone quote lines <=12 chars (not system/field)
lines = t.splitlines()
ctx = ('虎扑', '弹幕', '楼下', '跟帖', '评论区', '贴吧', '直播楼', '论坛', '国内', '微博', '直播间')
out=[]
for i,l in enumerate(lines):
    s=l.strip()
    m=re.fullmatch(r'"([^"]+)"', s)
    if not m:
        if s in ('终场哨响。','哨响。','进了。','一比零。','二比零。','三比零。','零比零。','2比2。','1比0。','3比1。','2比0。'):
            out.append(f'{i+1}|NARR|{s}')
        continue
    q=m.group(1)
    if len(q)>12:
        continue
    # skip system / card / ding
    if any(k in q for k in ('叮', '系统', '永动机', '一停', '技能')):
        continue
    window='\n'.join(lines[max(0,i-8):i+3])
    if any(w in window for w in ctx):
        out.append(f'{i+1}|FORUM|{s}\tlen={len(q)}')
    else:
        # non-forum short dialogue
        out.append(f'{i+1}|DIAL|{s}\tlen={len(q)}')

Path(r'c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\流水线\logs\_telegram_remain2.txt').write_text('\n'.join(out), encoding='utf-8')
print('remain2', len(out))
for x in out:
    print(x)

# -*- coding: utf-8 -*-
from pathlib import Path
p = Path(r'c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\Ch1-100_执行总表.csv')
t = p.read_text(encoding='utf-8')
t = t.replace('43,80,16/4/15,20/4/16', '43,80,13/4/15,17/4/16')
t = t.replace('43,80,13/4/12,17/4/13', '43,80,13/4/15,17/4/16')
t = t.replace('林越官方半程封顶｜', '林越官方按真账累加（基线德比后15）｜')
t = t.replace('林越官方半程封顶', '林越官方按真账累加')
t = t.replace('官方助攻半程封顶｜', '官方助攻按真账｜')
t = t.replace('林越官方半程封顶写场面｜', '林越官方按真账累加｜')
p.write_text(t, encoding='utf-8')
# report without special chars
for i, L in enumerate(t.splitlines(), 1):
    if L.startswith(('39,', '40,', '43,', '46,', '50,', '84,')):
        print(i, L[0:100])
print('fengding', t.count('半程封顶'))

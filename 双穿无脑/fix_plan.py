# -*- coding: utf-8 -*-
import io

path = 'c:/Users/xiaol/Desktop/小说/双穿无脑/章节规划.txt'
with io.open(path, 'r', encoding='utf-8-sig') as f:
    lines = f.readlines()

# Line 34: 100两 → 10两
lines[33] = lines[33].replace('玻璃杯换100两', '玻璃杯换10两黄金')
print('34:', lines[33].rstrip()[:80])

# Line 49: 甘宁各走各路 → 甘宁同赴建业（与ch021衔接）
lines[48] = '第018.1章 甘宁授技              ——甘宁觉得大哥身子骨太弱·当场手把手教骑马和擒拿·"大哥你行不行啊"·吴凡暗想：这东西在现代迟早用得上（骑马+擒拿技能线开启）·结拜次日甘宁提及恰好也要前往建业·两人相邀同行\n'
print('49:', lines[48].rstrip()[:80])

# Line 104: 林婉 → 苏妍
lines[103] = lines[103].replace('林婉的试探', '苏妍的试探').replace('林婉好奇', '苏妍好奇')
print('104:', lines[103].rstrip()[:80])

# Line 1124: 各走各路 → 相邀同赴建业
lines[1123] = lines[1123].replace('结拜次日各走各路', '结拜次日相邀同赴建业')
print('1124:', lines[1123].rstrip()[:80])

with io.open(path, 'w', encoding='utf-8-sig') as f:
    f.writelines(lines)
print('Done.')

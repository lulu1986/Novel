# -*- coding: utf-8 -*-
import io

path = 'c:/Users/xiaol/Desktop/小说/双穿无脑/章节规划.txt'
with io.open(path, 'r', encoding='utf-8-sig') as f:
    lines = f.readlines()

changed = 0
for i, line in enumerate(lines):
    if '094章' in line and '海上风暴' in line and '自热米饭' not in line:
        lines[i] = line.rstrip() + '·风暴后全船人冻透·吴凡从舱里拿出一箱自热米饭发给水手·加水冒烟五分钟热气腾腾·十几个锦帆老兵蹲在甲板上沉默吃完·甘宁："大哥·这辈子算是跟定你了"\n'
        print(f'Fixed line {i+1}: ch094')
        changed += 1
    if '100章' in line and '张飞来了' in line and '泡面' not in line:
        lines[i] = line.rstrip() + '·吴凡拿出一桶老坛酸菜泡面·张飞盯着面饼研究半天·"此乃何物？"·吃完一桶又抢了甘宁的·"这比肉还香！"·临走打包二十桶\n'
        print(f'Fixed line {i+1}: ch100')
        changed += 1

with io.open(path, 'w', encoding='utf-8-sig') as f:
    f.writelines(lines)
print(f'Done. {changed} lines changed.')

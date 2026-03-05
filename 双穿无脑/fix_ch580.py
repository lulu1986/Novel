# -*- coding: utf-8 -*-
import io

with io.open('章节规划.txt', 'r', encoding='utf-8-sig') as f:
    text = f.read()

# The quotes are ASCII double quotes "
old = u'第580章  \x22华老·我没辜负\x22     ——⚡⚡吴凡站在华佗当年的牢房里·沉默了很久·轻声说出这句话'
new = u'第580章  \x22华老·我没辜负\x22     ——⚡⚡吴凡站在华佗当年的牢房里·墙上刻痕还在·角落里有一只空酒瓶·沉默了很久·轻声说：\x22华老·我没辜负\x22'

if old in text:
    text = text.replace(old, new, 1)
    with io.open('章节规划.txt', 'w', encoding='utf-8-sig') as f:
        f.write(text)
    print('Ch580 fixed successfully')
else:
    print('ERROR: string not found')
    # find the line
    for i, line in enumerate(text.split('\n')):
        if '580' in line and '华老' in line:
            print(f'Line {i+1}: {repr(line[:100])}')

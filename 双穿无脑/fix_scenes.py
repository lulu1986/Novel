# -*- coding: utf-8 -*-
import io

with io.open('章节规划.txt', 'r', encoding='utf-8-sig') as f:
    text = f.read()

replacements = [
    # 1. Ch578: 独自一人 -> 与司马懿同行
    (
        '第578章  许都故地              ——⚡独自一人骑马到许都·城门口站了很久',
        '第578章  许都故地              ——⚡与司马懿并马入许都·两人在城门口站了很久·谁都没说话'
    ),
    # 2. Ch579: 吴凡独自进入 -> 司马懿站在门外
    (
        '第579章  那间牢房              ——⚡吴凡找到大狱旧址·已废弃杂草丛生·他推门走了进去',
        '第579章  那间牢房              ——⚡两人走到大狱旧址·杂草丛生·吴凡推门进去·司马懿站在门外·没有跟'
    ),
    # 3. Ch580: 增加双重回忆层次（空酒瓶呼应Ch406二锅头）
    (
        '第580章  \u201c华老·我没辜负\u201d     ——⚡⚡吴凡站在华佗当年的牢房里·沉默了很久·轻声说出这句话',
        '第580章  \u201c华老·我没辜负\u201d     ——⚡⚡吴凡站在华佗当年的牢房里·墙上刻痕还在·角落里有一只空酒瓶·沉默了很久·轻声说：\u201c华老·我没辜负\u201d'
    ),
    # 4. Ch586: 港口晨曦增加司马懿最后送别
    (
        '第586章  最后一个港口晨曦      ——⚡⚡吴凡站在交州港口·天刚亮·海风吹来·把一切记在心里·一辈子',
        '第586章  最后一个港口晨曦      ——⚡⚡吴凡站在交州港口·天刚亮·司马懿站在码头尽头·没有凑过来·只远远行了一礼·吴凡回头点了点头·海风吹来·把一切记在心里·一辈子'
    ),
    # 5. Ch634: 情报传来 -> 叙事场景（司马懿已是吴凡盟友 不需要情报）
    (
        '第634章  司马懿的酒            ——情报传来：司马懿书桌上摆着一个乐高城堡·和一瓶没喝完的二锅头',
        '第634章  司马懿的酒            ——⚡司马懿独坐书房·桌上乐高城堡还在·旁边那瓶二锅头永远只剩半瓶·他从来不喝完'
    ),
]

for i, (old, new) in enumerate(replacements, 1):
    if old not in text:
        print(f'ERROR: replacement {i} old string not found!')
        # try to find partial match
        key = old[:30]
        idx = text.find(key)
        if idx >= 0:
            print(f'  Partial match at pos {idx}: ...{text[idx:idx+120]}...')
    else:
        text = text.replace(old, new, 1)
        print(f'OK: replacement {i} done')

with io.open('章节规划.txt', 'w', encoding='utf-8-sig') as f:
    f.write(text)

print('\nAll done.')

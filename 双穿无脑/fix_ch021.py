# -*- coding: utf-8 -*-
import io

file_path = '章节规划.txt'

with io.open(file_path, 'r', encoding='utf-8-sig') as f:
    content = f.read()

old_str = """第020章  第一个班底            ——⚡吴大柱+傅彤+甘宁正式成团·三国第一班底集齐
第020.1章 野参补身              ——⚡在建业药市发现成片上等野山参·吴凡顿悟：三国没有污染·野参药力远超现代·当场买下大批·从此长期自用·身体素质开始肉眼可见地提升
第021章  去建业                ——甘宁驾船·余额接近100万·闲聊中展现甘宁性格"""

new_str = """第020章  第一个班底            ——⚡吴大柱+傅彤+甘宁正式成团·三国第一班底集齐
第020.1章 野参补身              ——⚡在建业药市发现成片上等野山参·吴凡顿悟：三国没有污染·野参药力远超现代·当场买下大批·从此长期自用·身体素质开始肉眼可见地提升
第021章  去建业                ——甘宁驾船·余额接近100万·闲聊中展现甘宁性格

★特别说明：在此期间吴凡从春季到秋季都在建业建立商业版图和倒卖物资。

第021.1章 那年江岸（建安十三年秋）——⚡傅彤回江夏接家眷老小·江岸边惊见十万难民南逃溃退·吴凡在船头看到一个中年人（刘备）跪在泥水里仰天痛哭求苍天活民·吴凡深受震撼·一颗种子埋下"""

if old_str in content:
    content = content.replace(old_str, new_str)
    with io.open(file_path, 'w', encoding='utf-8-sig') as f:
        f.write(content)
    print("Successfully updated 章节规划.txt")
else:
    print("Could not find the target string.")

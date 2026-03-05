# -*- coding: utf-8 -*-
import io

file_path = '章节规划.txt'

with io.open(file_path, 'r', encoding='utf-8-sig') as f:
    content = f.read()

# 1. Undo Ch21 insertion
old_str_1 = """第021章  去建业                ——甘宁驾船·余额接近100万·闲聊中展现甘宁性格

★特别说明：在此期间吴凡从春季到秋季都在建业建立商业版图和倒卖物资。

第021.1章 那年江岸（建安十三年秋）——⚡傅彤回江夏接家眷老小·江岸边惊见十万难民南逃溃退·吴凡在船头看到一个中年人（刘备）跪在泥水里仰天痛哭求苍天活民·吴凡深受震撼·一颗种子埋下"""

new_str_1 = """第021章  去建业                ——甘宁驾船·余额接近100万·闲聊中展现甘宁性格"""

if old_str_1 in content:
    content = content.replace(old_str_1, new_str_1)
    print("Successfully UNDID the previous 021.1 insertion.")
else:
    print("Could not find the 021.1 inserted string.")

# 2. Add to Ch35
old_str_2 = """第035章  周都督送礼            ——周瑜送礼实为试探·吴凡用打火机点精彩烛台回礼
第036章  ◆张昭刁难            ——⚡张昭质疑"来历不明"·步骘当众帮腔·张昭哑口无言"""

new_str_2 = """第035章  周都督送礼            ——周瑜送礼实为试探·吴凡用打火机点精彩烛台回礼

第035.1章 秋风起·那年江岸      ——⚡已是建安十三年秋·曹军兵出荆州·傅彤悲痛请辞欲回江夏接家眷老小·吴凡感念其忠义同行·江岸边惊见十万难民南逃溃退·吴凡在船头看到一个中年人（刘备）跪在泥水里仰天痛哭求苍天活民·吴凡深受震撼·一颗种子埋下

第036章  ◆张昭刁难            ——⚡张昭质疑"来历不明"·步骘当众帮腔·张昭哑口无言"""

if old_str_2 in content:
    content = content.replace(old_str_2, new_str_2)
    print("Successfully added chapter 35.1!")
else:
    print("Could not find chapter 35/36 lines.")

with io.open(file_path, 'w', encoding='utf-8-sig') as f:
    f.write(content)

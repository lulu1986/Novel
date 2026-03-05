# -*- coding: utf-8 -*-
import io

path = 'c:/Users/xiaol/Desktop/小说/双穿无脑/大纲.txt'
with io.open(path, 'r', encoding='utf-8-sig') as f:
    lines = f.readlines()

# Line 78: split 甘宁(水军) and 魏延(铁骑)
lines[77] = '甘宁打造了锦帆水军船队，保护海路商队；魏延有了印度战马和现代精钢，打造了三国精锐铁骑300骑，护陆路商队。\n'

# Line 126: 甘宁率300铁骑 → 魏延率300铁骑
lines[125] = '    魏延率300铁骑（全部"神钢"铠甲+现代战术训练）日夜兼程驰援。\n'

# Line 127: 甘宁的锦帆铁骑 → 魏延铁骑
lines[126] = '    魏延铁骑在荆州城外与吕蒙精锐正面碰撞：以300打5000。\n'

# Line 135: 甘宁铁骑从背后杀出 → 魏延铁骑从背后杀出
lines[134] = '    最终关键时刻：魏延铁骑从背后杀出，吕蒙军阵大乱，关羽突围。\n'

# Line 302: 加入茶叶来源
lines[301] = '依靠茶叶（吴凡攻取刘璋蜀地后发现蜀地茶叶品质绝佳，遂大量携带回现代贩售）、黄金、麻沸散，成了市里的首富。\n'

with io.open(path, 'w', encoding='utf-8-sig') as f:
    f.writelines(lines)
print('Done. Fixed lines 78, 126, 127, 135, 302')

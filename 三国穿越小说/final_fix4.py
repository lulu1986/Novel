# -*- coding: utf-8 -*-
"""
修改第10021和10023行的张辽/文远
"""

# 读取文件
with open('115 小说.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"文件总行数: {len(lines)}")

# 修改第10021行
line_idx_1 = 10020  # 第10021行的索引
print(f"\n第10021行原内容: {lines[line_idx_1].strip()}")

if '张辽、臧霸带部到营' in lines[line_idx_1]:
    lines[line_idx_1] = lines[line_idx_1].replace('张辽、臧霸', '侯成、臧霸')
    print(f"✓ 第10021行修改成功")
    print(f"  修改后: {lines[line_idx_1].strip()}")

# 修改第10023行
line_idx_2 = 10022  # 第10023行的索引
print(f"\n第10023行原内容: {lines[line_idx_2].strip()}")

if '张辽看着新发下来的军令木牌' in lines[line_idx_2]:
    lines[line_idx_2] = lines[line_idx_2].replace('张辽', '侯成')
    lines[line_idx_2] = lines[line_idx_2].replace('文远', '侯成')
    print(f"✓ 第10023行修改成功")
    print(f"  修改后: {lines[line_idx_2].strip()}")

# 写回文件
with open('115 小说.md', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print("\n文件已保存！")

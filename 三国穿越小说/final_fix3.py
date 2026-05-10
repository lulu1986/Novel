# -*- coding: utf-8 -*-
"""
修改第9653行："文远、宣高" → "侯成、宣高"
"""

# 读取文件
with open('115 小说.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"文件总行数: {len(lines)}")

# 修改第9653行
line_idx = 9652  # 第9653行的索引
print(f"\n第9653行原内容: {lines[line_idx].strip()}")

old_text = '文远、宣高先留城中整顿'
new_text = '侯成、宣高先留城中整顿'

if old_text in lines[line_idx]:
    lines[line_idx] = lines[line_idx].replace(old_text, new_text)
    print(f"✓ 修改成功")
    print(f"  修改后: {lines[line_idx].strip()}")
    
    # 写回文件
    with open('115 小说.md', 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print("\n文件已保存！")
else:
    print(f"✗ 未找到: {old_text}")

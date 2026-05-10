# -*- coding: utf-8 -*-
"""
修改最后1处："文远辛苦了。"
"""

# 读取文件
with open('115 小说.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"文件总行数: {len(lines)}")

# 查看第9631行的内容
line_idx = 9630  # 第9631行的索引
print(f"\n第9631行原内容: {repr(lines[line_idx])}")

# 修改
old_text = '文远辛苦了'
new_text = '侯将军辛苦了'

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

# -*- coding: utf-8 -*-
"""
修改最后3处张辽错误
"""

# 读取文件
with open('115 小说.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"文件总行数: {len(lines)}")

# 最后3处修改
replacements = [
    (9317, '张辽抱拳，却没有立刻退下', '臧霸抱拳，却没有立刻退下'),
    (9583, '正是张辽', '正是侯成'),
    (9631, '"文远辛苦了。"', '"侯将军辛苦了。"'),
]

# 执行替换
changes_made = []
for line_num, old_text, new_text in replacements:
    line_idx = line_num - 1
    if line_idx < len(lines):
        original_line = lines[line_idx]
        if old_text in original_line:
            lines[line_idx] = original_line.replace(old_text, new_text)
            changes_made.append(f"第{line_num}行: '{old_text}' → '{new_text}'")
            print(f"✓ 第{line_num}行: {old_text} → {new_text}")
            print(f"  修改后: {lines[line_idx].strip()}")
        else:
            print(f"✗ 第{line_num}行未找到: {old_text}")
            print(f"  实际内容: {original_line.strip()}")
    else:
        print(f"✗ 第{line_num}行超出文件范围")

# 写回文件
with open('115 小说.md', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print(f"\n{'='*60}")
print(f"完成！修改了 {len(changes_made)} 处")
print(f"{'='*60}")

# -*- coding: utf-8 -*-
"""
修复115小说.md
1. 删除重复插入的内容（第9235-9317行）
2. 修改所有张辽错误
"""

# 读取文件
with open('115 小说.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"原文件总行数: {len(lines)}")

# 步骤1：删除重复内容（行号9235-9317，索引9234-9316）
# 删除83行重复内容
print("\n步骤1：删除重复内容...")
del lines[9234:9317]  # 删除第9235到9317行（索引9234到9316，不包括9317）
print(f"删除后总行数: {len(lines)}")

# 步骤2：修改张辽错误
print("\n步骤2：搜索张辽和文远的位置...")
zhang_liao_lines = []
for idx, line in enumerate(lines):
    if '张辽' in line or '文远' in line or '张文远' in line:
        zhang_liao_lines.append((idx + 1, line.strip()))

print(f"找到 {len(zhang_liao_lines)} 处包含'张辽'或'文远'的行：")
for line_num, content in zhang_liao_lines:
    print(f"  第{line_num}行: {content[:80]}")

# 根据用户要求，需要修改的行应该在第236章（寿春开城章节）
# 让我们找到这一章的范围
print("\n查找第236章...")
for idx, line in enumerate(lines):
    if '第二百三十六章' in line:
        print(f"找到第236章，位于第{idx+1}行")
        # 显示附近的张辽/文远行
        print("\n第236章中的张辽/文远：")
        for line_num, content in zhang_liao_lines:
            if line_num > idx + 1:  # 在第236章之后
                print(f"  第{line_num}行: {content[:80]}")
        break

# 根据原始要求和章节内容，应该修改第236章中的张辽
# 现在需要找到正确的行号
print("\n"  + "="*60)
print("准备修改...")
print("="*60)

# 修改列表 - 需要找到第236章之后的张辽
chapter_236_line = None
for idx, line in enumerate(lines):
    if '第二百三十六章' in line:
        chapter_236_line = idx + 1
        break

if chapter_236_line:
    print(f"\n第236章起始行: {chapter_236_line}")
    
    # 找到第236章中需要修改的行
    replacements = []
    for line_num, content in zhang_liao_lines:
        if line_num >= chapter_236_line:
            # 确定需要修改的内容
            line_idx = line_num - 1
            line_content = lines[line_idx]
            
            if '张辽抱拳，却没有立刻退下' in line_content:
                replacements.append((line_idx, '张辽抱拳，却没有立刻退下', '臧霸抱拳，却没有立刻退下'))
            elif '领兵的是张辽与臧霸' in line_content:
                replacements.append((line_idx, '领兵的是张辽与臧霸', '领兵的是侯成与臧霸'))
            elif '张文远，可否一谈' in line_content:
                replacements.append((line_idx, '张文远，可否一谈', '侯将军，可否一谈'))
            elif '正是张辽' in line_content and '一身披玄甲' in line_content:
                replacements.append((line_idx, '正是张辽', '正是侯成'))
            elif '张辽没有立刻接话' in line_content:
                replacements.append((line_idx, '张辽没有立刻接话', '侯成没有立刻接话'))
            elif '文远，宣高' in line_content:
                replacements.append((line_idx, '文远，宣高', '侯将军，宣高'))
            elif '张辽终于开口' in line_content:
                replacements.append((line_idx, '张辽终于开口', '侯成终于开口'))
            elif '张辽缓缓摘下头盔' in line_content:
                replacements.append((line_idx, '张辽缓缓摘下头盔', '侯成缓缓摘下头盔'))
            elif '文远！' in line_content and '臧霸猛地回头' in line_content:
                replacements.append((line_idx, '文远！', '侯将军！'))
            elif '张辽看着他' in line_content and '声音嘶哑却坚定' in line_content:
                replacements.append((line_idx, '张辽看着他', '侯成看着他'))
            elif '陈宁翻身下马，亲自走到张辽面前' in line_content:
                replacements.append((line_idx, '陈宁翻身下马，亲自走到张辽面前', '陈宁翻身下马，亲自走到侯成面前'))
            elif '文远辛苦了' in line_content and '陈宁' in lines[line_idx-1] if line_idx > 0 else False:
                replacements.append((line_idx, '文远辛苦了', '侯将军辛苦了'))
            elif '张辽怔了怔' in line_content:
                replacements.append((line_idx, '张辽怔了怔', '侯成怔了怔'))
    
    # 执行替换
    changes_made = []
    for line_idx, old_text, new_text in replacements:
        original_line = lines[line_idx]
        if old_text in original_line:
            lines[line_idx] = original_line.replace(old_text, new_text)
            changes_made.append(f"第{line_idx+1}行: '{old_text}' → '{new_text}'")
            print(f"✓ 第{line_idx+1}行: {old_text} → {new_text}")
        else:
            print(f"✗ 第{line_idx+1}行未找到: {old_text}")
    
    # 写回文件
    with open('115 小说.md', 'w', encoding='utf-8') as f:
        f.writelines(lines)
    
    print(f"\n{'='*60}")
    print(f"完成！删除了83行重复内容，修改了 {len(changes_made)} 处张辽错误")
    print(f"{'='*60}")
    print("\n修改详情：")
    for change in changes_made:
        print(change)
else:
    print("错误：未找到第236章！")

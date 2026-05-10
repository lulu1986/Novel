# -*- coding: utf-8 -*-
"""
修改115小说.md - 只执行任务2：修改所有张辽错误
任务1已经完成
"""

# 读取文件
with open('115 小说.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# 修改列表 - 使用行索引（行号-1）
replacements = [
    (9317, "张辽抱拳，却没有立刻退下", "臧霸抱拳，却没有立刻退下"),
    (9569, "领兵的是张辽与臧霸", "领兵的是侯成与臧霸"),
    (9579, "张文远，可否一谈", "侯将军，可否一谈"),
    (9583, "正是张辽", "正是侯成"),
    (9589, "张辽没有立刻接话", "侯成没有立刻接话"),
    (9603, "文远，宣高", "侯将军，宣高"),
    (9607, "张辽终于开口", "侯成终于开口"),
    (9617, "张辽缓缓摘下头盔", "侯成缓缓摘下头盔"),
    (9621, "文远！", "侯将军！"),
    (9623, "张辽看着他", "侯成看着他"),
    (9629, "陈宁翻身下马，亲自走到张辽面前", "陈宁翻身下马，亲自走到侯成面前"),
    (9631, "文远辛苦了", "侯将军辛苦了"),
    (9633, "张辽怔了怔", "侯成怔了怔"),
]

# 执行替换
changes_made = []
for line_num, old_text, new_text in replacements:
    line_idx = line_num - 1  # 转换为索引
    if line_idx < len(lines):
        original_line = lines[line_idx]
        if old_text in original_line:
            lines[line_idx] = original_line.replace(old_text, new_text)
            changes_made.append(f"第{line_num}行: '{old_text}' → '{new_text}'")
            print(f"✓ 第{line_num}行修改成功: {old_text} → {new_text}")
        else:
            print(f"✗ 第{line_num}行未找到文本: '{old_text}'")
            print(f"  实际内容: {original_line.strip()[:80]}")
    else:
        print(f"✗ 第{line_num}行超出文件范围")

# 写回文件
with open('115 小说.md', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print(f"\n{'='*60}")
print(f"完成！共进行了 {len(changes_made)} 处修改")
print(f"{'='*60}")
print("\n修改详情：")
for change in changes_made:
    print(change)

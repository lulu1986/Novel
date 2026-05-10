# -*- coding: utf-8 -*-

file_path = r"c:\Users\xiaol\Desktop\小说\三国穿越小说\115 小说.md"

with open(file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
i = 0
found = False

while i < len(lines):
    line = lines[i]
    
    # 第三处：找到包含"臧霸猛地回头"的行
    if not found and '臧霸猛地回头' in line and '侯将军' in line:
        new_lines.append(line)
        i += 1
        # 跳过空行
        if i < len(lines) and lines[i].strip() == '':
            new_lines.append(lines[i])
            i += 1
        # 插入新内容
        new_lines.append('\n')
        new_lines.append('侯成转身，一把按住臧霸的肩膀。他的手掌很重，像铁钳一样。\n')
        new_lines.append('\n')
        new_lines.append('"子俊。"侯成看着臧霸的眼睛，声音嘶哑，"你跟我多少年了？"\n')
        new_lines.append('\n')
        new_lines.append('"十一年。"臧霸咬牙。\n')
        new_lines.append('\n')
        new_lines.append('"十一年，死了多少袍泽？"\n')
        new_lines.append('\n')
        new_lines.append('臧霸不语。\n')
        new_lines.append('\n')
        new_lines.append('"濮阳死了八百，小沛死了一千二，下邳死了三千余。"侯成一字一句，"每一个名字我都记得。我不想再记新的了。"\n')
        new_lines.append('\n')
        new_lines.append('臧霸眼眶通红："可主公……"\n')
        new_lines.append('\n')
        new_lines.append('"主公已经走了。"侯成打断他，"他没有让我们死守。他让我们活着。活着，才能见到他。死了，什么都没了。"\n')
        new_lines.append('\n')
        new_lines.append('他松开手，声音更加坚定：\n')
        new_lines.append('\n')
        print("✓ 第三处扩充完成（侯成与臧霸对话）")
        found = True
        continue
    
    new_lines.append(line)
    i += 1

if not found:
    print("✗ 未找到第三处标记")
else:
    print("\n扩充完成！")

# 写回文件
with open(file_path, 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

# 统计字数
content = ''.join(new_lines)
chapter_lines = content.split('\n')
chapter_start = None
chapter_end = None

for i, line in enumerate(chapter_lines):
    if '第二百三十六章' in line:
        chapter_start = i
    elif chapter_start is not None and '第二百三十七章' in line:
        chapter_end = i
        break

if chapter_start is not None:
    if chapter_end is None:
        chapter_end = len(chapter_lines)
    chapter_content = '\n'.join(chapter_lines[chapter_start:chapter_end])
    word_count = len(chapter_content.replace('\n', '').replace(' ', ''))
    print(f"第236章当前字数：{word_count}字")

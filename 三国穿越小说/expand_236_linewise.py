# -*- coding: utf-8 -*-

file_path = r"c:\Users\xiaol\Desktop\小说\三国穿越小说\115 小说.md"

with open(file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
i = 0

while i < len(lines):
    line = lines[i]
    
    # 第二处：找到"良久，侯成缓缓摘下头盔，露出满是血痕的额角。"
    if '良久，侯成缓缓摘下头盔，露出满是血痕的额角。' in line:
        new_lines.append(line)
        i += 1
        # 跳过空行
        if i < len(lines) and lines[i].strip() == '':
            new_lines.append(lines[i])
            i += 1
        # 插入新内容
        new_lines.append('\n')
        new_lines.append('他闭上眼，深深吸了一口气。那口气带着血腥味、泥土味、还有城头弥漫的绝望味道。他能感觉到身后那些士卒的目光，灼热的、期待的、不甘的、解脱的，各种复杂的情绪交织在一起，像千斤重担压在他肩上。\n')
        new_lines.append('\n')
        new_lines.append('他抬手摸了摸头盔边缘的那道深深的凹痕，那是五天前，一支流矢擦过留下的。再偏一寸，他就见不到今天的太阳了。\n')
        new_lines.append('\n')
        new_lines.append('头盔在手中沉甸甸的，像是要把他往下拽。\n')
        new_lines.append('\n')
        new_lines.append('但他必须说出那两个字。\n')
        new_lines.append('\n')
        new_lines.append('那两个字，比千军万马的冲锋更难。\n')
        new_lines.append('\n')
        new_lines.append('那两个字，会让他背上"降将"的名声，会让人说他不忠不义，会让他在史书上留下一笔污点。\n')
        new_lines.append('\n')
        new_lines.append('但他必须说。\n')
        new_lines.append('\n')
        new_lines.append('因为他身后站着的，不是忠义二字，而是两千条活生生的命。\n')
        new_lines.append('\n')
        print("✓ 第二处扩充完成（开城决策细节）")
        continue
    
    # 第三处：找到"臧霸猛地回头："侯将军！""
    if '臧霸猛地回头："侯将军！"' in line:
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
        continue
    
    new_lines.append(line)
    i += 1

# 写回文件
with open(file_path, 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("\n所有扩充完成！")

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

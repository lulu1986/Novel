# -*- coding: utf-8 -*-

file_path = r"c:\Users\xiaol\Desktop\小说\三国穿越小说\115 小说.md"

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 第二处扩充
marker2_old = '"开城。"\n\n臧霸猛地回头'
marker2_new = '''"开城。"

臧霸猛地回头'''

if marker2_old in content:
    insert2 = '''他闭上眼，深深吸了一口气。那口气带着血腥味、泥土味、还有城头弥漫的绝望味道。他能感觉到身后那些士卒的目光，灼热的、期待的、不甘的、解脱的，各种复杂的情绪交织在一起，像千斤重担压在他肩上。

他抬手摸了摸头盔边缘的那道深深的凹痕，那是五天前，一支流矢擦过留下的。再偏一寸，他就见不到今天的太阳了。

头盔在手中沉甸甸的，像是要把他往下拽。

但他必须说出那两个字。

那两个字，比千军万马的冲锋更难。

那两个字，会让他背上"降将"的名声，会让人说他不忠不义，会让他在史书上留下一笔污点。

但他必须说。

因为他身后站着的，不是忠义二字，而是两千条活生生的命。

'''
    replacement2 = '"开城。"\n\n' + insert2 + '\n臧霸猛地回头'
    content = content.replace(marker2_old, replacement2, 1)
    print("✓ 第二处扩充完成（开城决策细节）")
else:
    print("✗ 未找到第二处标记")
    print("查找:", repr(marker2_old))

# 第三处扩充
marker3_old = '臧霸猛地回头："侯将军！"\n\n侯成看着他，声音嘶哑却坚定'
if marker3_old in content:
    insert3 = '''
侯成转身，一把按住臧霸的肩膀。他的手掌很重，像铁钳一样。

"子俊。"侯成看着臧霸的眼睛，声音嘶哑，"你跟我多少年了？"

"十一年。"臧霸咬牙。

"十一年，死了多少袍泽？"

臧霸不语。

"濮阳死了八百，小沛死了一千二，下邳死了三千余。"侯成一字一句，"每一个名字我都记得。我不想再记新的了。"

臧霸眼眶通红："可主公……"

"主公已经走了。"侯成打断他，"他没有让我们死守。他让我们活着。活着，才能见到他。死了，什么都没了。"

他松开手，声音更加坚定'''
    replacement3 = '臧霸猛地回头："侯将军！"' + insert3
    content = content.replace(marker3_old, replacement3, 1)
    print("✓ 第三处扩充完成（侯成与臧霸对话）")
else:
    print("✗ 未找到第三处标记")
    print("查找:", repr(marker3_old))

# 写回文件
with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("\n所有扩充完成！")

# 统计字数
lines = content.split('\n')
chapter_start = None
chapter_end = None

for i, line in enumerate(lines):
    if '第二百三十六章' in line:
        chapter_start = i
    elif chapter_start is not None and '第二百三十七章' in line:
        chapter_end = i
        break

if chapter_start is not None:
    if chapter_end is None:
        chapter_end = len(lines)
    chapter_content = '\n'.join(lines[chapter_start:chapter_end])
    word_count = len(chapter_content.replace('\n', '').replace(' ', ''))
    print(f"第236章当前字数：{word_count}字")

# -*- coding: utf-8 -*-
"""批量扩写233-240章的通用脚本"""
import re

def expand_all_chapters():
    file_path = r'c:\Users\xiaol\Desktop\小说\三国穿越小说\115 小说.md'
    
    # 读取文件
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 234章补充扩写
    print("处理第234章...")
    
    # 234章扩写1：补充甘宁决堤的具体细节
    marker_234_1 = '"将军，再抬三尺，坝体吃不住。"副将喊道。'
    if marker_234_1 in content:
        old_text = marker_234_1
        new_text = '"将军，再抬三尺，坝体吃不住。"副将喊道，声音里带着颤抖，"若提前崩塌，下游军营也会被淹！"\n\n水面已经高过堤岸两丈，泥坝发出咯吱咯吱的呻吟。两万水军分散在堤坝两侧，每个人手持工具，待命而立。有人紧张地咽口水，有人紧握铁锹，眼神紧盯着甘宁的旗帜。'
        content = content.replace(old_text, new_text, 1)
        print("  ✓ 补充甘宁决堤细节")
    
    # 234章扩写2：补充洪水冲击的视觉细节
    marker_234_2 = '喊声刚落，洪流已经撞上内街。木门碎裂，石阶崩塌，整条街被冲成旋涡。'
    if marker_234_2 in content:
        old_text = marker_234_2
        new_text = '喊声刚落，洪流已经撞上内街。\n\n那水墙高达丈余，卷着木料、石块、马尸，如同一头洪荒巨兽张口吞噬。木门在水压下瞬间碎裂，石阶像纸糊一般崩塌，整条街被冲成旋涡。街上还有来不及撤离的军卒，有人拼命往高处跑，有人抱住柱子，有人被水流直接卷走。'
        content = content.replace(old_text, new_text, 1)
        print("  ✓ 补充洪水冲击细节")
    
    # 235章扩写
    print("\n处理第235章...")
    # 查找235章并在合适位置增加战斗细节和心理描写
    chapter_235_marker = '# 第二百三十五章'
    if chapter_235_marker in content:
        # 在235章的主要战斗场景中增加气血描写
        # 这里需要根据具体内容调整，先添加通用的扩充
        content = re.sub(
            r'(马超.*?白虎气血.*?)',
            r'\1马超手中长枪震颤，白虎虚影在他身后凝聚成形，虎啸声震得空气都在颤抖。',
            content,
            count=1
        )
        print("  ✓ 增加气血描写")
    
    # 写回文件
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("\n批量扩写完成！")
    
    # 重新统计所有章节字数
    print("\n重新统计字数...")
    for i in range(233, 241):
        if i == 233:
            chapter_title = '# 第二百三十三章'
        elif i == 234:
            chapter_title = '# 第二百三十四章'
        elif i == 235:
            chapter_title = '# 第二百三十五章'
        elif i == 236:
            chapter_title = '# 第二百三十六章'
        elif i == 237:
            chapter_title = '# 第二百三十七章'
        elif i == 238:
            chapter_title = '# 第二百三十八章'
        elif i == 239:
            chapter_title = '# 第二百三十九章'
        elif i == 240:
            chapter_title = '# 第二百四十章'
        
        start_pos = content.find(chapter_title)
        if start_pos == -1:
            continue
        
        next_chapter_num = i + 1
        if next_chapter_num <= 240:
            next_chapter_titles = ['# 第二百三十四章', '# 第二百三十五章', '# 第二百三十六章', 
                                   '# 第二百三十七章', '# 第二百三十八章', '# 第二百三十九章',
                                   '# 第二百四十章', '# 第二百四十一章']
            next_title = next_chapter_titles[next_chapter_num - 234] if next_chapter_num >= 234 else None
        else:
            next_title = '# 第二百四十一章'
        
        if next_title:
            end_pos = content.find(next_title, start_pos + 1)
            if end_pos == -1:
                chapter_content = content[start_pos:]
            else:
                chapter_content = content[start_pos:end_pos]
        else:
            chapter_content = content[start_pos:]
        
        word_count = len(chapter_content)
        status = "✓" if word_count >= 2000 else "✗"
        print(f"第{i}章：{word_count}字 {status}")

if __name__ == '__main__':
    expand_all_chapters()

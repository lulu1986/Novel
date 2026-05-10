# -*- coding: utf-8 -*-
"""检查233-240章字数的脚本"""

def count_chapters():
    file_path = r'c:\Users\xiaol\Desktop\小说\三国穿越小说\115 小说.md'
    
    # 读取文件
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 定义章节范围
    chapters = []
    for i in range(233, 241):
        chapter_title = f'# 第二百{["", "一", "二", "三", "四", "五", "六", "七", "八", "九"][i//10%10]}{["", "十", "二十", "三十", "四十", "五十", "六十", "七十", "八十", "九十"][i%100//10]}{["", "一", "二", "三", "四", "五", "六", "七", "八", "九"][i%10]}章'
        
        # 处理特殊数字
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
        
        chapters.append((i, chapter_title))
    
    print("=" * 60)
    print("第233-240章字数统计")
    print("=" * 60)
    
    results = []
    
    for i, chapter_title in chapters:
        start_pos = content.find(chapter_title)
        if start_pos == -1:
            print(f"第{i}章：未找到")
            continue
        
        # 找到下一章的位置
        next_chapter_num = i + 1
        if next_chapter_num == 234:
            next_chapter_title = '# 第二百三十四章'
        elif next_chapter_num == 235:
            next_chapter_title = '# 第二百三十五章'
        elif next_chapter_num == 236:
            next_chapter_title = '# 第二百三十六章'
        elif next_chapter_num == 237:
            next_chapter_title = '# 第二百三十七章'
        elif next_chapter_num == 238:
            next_chapter_title = '# 第二百三十八章'
        elif next_chapter_num == 239:
            next_chapter_title = '# 第二百三十九章'
        elif next_chapter_num == 240:
            next_chapter_title = '# 第二百四十章'
        elif next_chapter_num == 241:
            next_chapter_title = '# 第二百四十一章'
        else:
            next_chapter_title = None
        
        if next_chapter_title:
            end_pos = content.find(next_chapter_title, start_pos + 1)
            if end_pos == -1:
                # 如果是最后一章，读到文件结尾
                chapter_content = content[start_pos:]
            else:
                chapter_content = content[start_pos:end_pos]
        else:
            chapter_content = content[start_pos:]
        
        word_count = len(chapter_content)
        status = "✓ 达标" if word_count >= 2000 else "✗ 不足2000字"
        
        print(f"第{i}章：{word_count}字 {status}")
        results.append((i, word_count, word_count >= 2000))
    
    print("=" * 60)
    print(f"\n总结：")
    total_chapters = len(results)
    qualified_chapters = sum(1 for _, _, qualified in results if qualified)
    unqualified_chapters = total_chapters - qualified_chapters
    
    print(f"共检查 {total_chapters} 章")
    print(f"达标章节：{qualified_chapters} 章")
    print(f"需扩写章节：{unqualified_chapters} 章")
    
    if unqualified_chapters > 0:
        print(f"\n需要扩写的章节：")
        for chapter_num, word_count, qualified in results:
            if not qualified:
                print(f"  - 第{chapter_num}章（当前{word_count}字，需补充{2000-word_count}字）")

if __name__ == '__main__':
    count_chapters()

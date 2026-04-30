# -*- coding: utf-8 -*-
"""
小说章节分析脚本
功能：读取小说文件，每5章生成一个概述
"""

import re

def extract_chapters(file_path, max_chapters=100):
    """提取章节内容"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 使用正则表达式查找所有章节
    chapter_pattern = r'第(\d+)章\s+([^\n]+)'
    chapters = []
    
    matches = list(re.finditer(chapter_pattern, content))
    
    for i, match in enumerate(matches):
        chapter_num = int(match.group(1))
        if chapter_num > max_chapters:
            break
            
        chapter_title = match.group(2)
        start_pos = match.start()
        
        # 找到下一章的位置，如果没有下一章，就到文件末尾
        if i + 1 < len(matches):
            end_pos = matches[i + 1].start()
        else:
            end_pos = len(content)
        
        chapter_content = content[start_pos:end_pos].strip()
        
        chapters.append({
            'number': chapter_num,
            'title': chapter_title,
            'content': chapter_content
        })
    
    return chapters

def group_chapters(chapters, group_size=5):
    """将章节分组"""
    groups = []
    for i in range(0, len(chapters), group_size):
        group = chapters[i:i + group_size]
        groups.append(group)
    return groups

def generate_summary_template(chapter_group):
    """生成章节概述模板"""
    start_chapter = chapter_group[0]['number']
    end_chapter = chapter_group[-1]['number']
    
    summary = f"\n{'='*60}\n"
    summary += f"第{start_chapter}-{end_chapter}章概述\n"
    summary += f"{'='*60}\n\n"
    
    summary += "【章节列表】\n"
    for ch in chapter_group:
        summary += f"  第{ch['number']}章：{ch['title']}\n"
    
    summary += f"\n【内容概述】（约300字）\n"
    summary += "[此处需要填写概述内容]\n\n"
    
    summary += "【关键情节】\n"
    summary += "- \n\n"
    
    summary += "【人物发展】\n"
    summary += "- \n\n"
    
    summary += "【重要设定】\n"
    summary += "- \n\n"
    
    return summary

def main():
    file_path = r"c:\Users\xiaol\Desktop\小说\民国抗战\模仿小说\人在民国，从警察开始只手遮天.txt"
    output_path = r"c:\Users\xiaol\Desktop\小说\民国抗战\小说章节概述.md"
    
    print("正在提取章节...")
    chapters = extract_chapters(file_path, max_chapters=100)
    print(f"成功提取 {len(chapters)} 章")
    
    print("正在分组章节...")
    groups = group_chapters(chapters, group_size=5)
    print(f"共分为 {len(groups)} 组")
    
    print("正在生成概述模板...")
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("# 《人在民国，从警察开始只手遮天》章节概述\n\n")
        f.write(f"分析章节：1-100章\n")
        f.write(f"生成日期：2026-04-28\n\n")
        
        for i, group in enumerate(groups, 1):
            summary = generate_summary_template(group)
            f.write(summary)
    
    print(f"概述模板已生成：{output_path}")
    print("\n章节内容已提取，可用于进一步分析")
    
    return chapters, groups

if __name__ == "__main__":
    chapters, groups = main()

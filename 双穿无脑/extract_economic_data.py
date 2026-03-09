#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
提取小说中每一章的经济数据
"""

import re
import os

# 所有正文文件
FILES = [
    "正文1-20章.txt",
    "正文21-40章.txt", 
    "正文41-60章.txt",
    "正文61-80章.txt",
    "正文81-100章.txt",
    "正文101-120章.txt",
    "正文121-160章.txt",
    "正文161-180章.txt"
]

# 经济关键词
KEYWORDS = {
    '三国收入': [
        r'黄金.*?(\d+).*?两',
        r'白银.*?(\d+).*?两',
        r'铜钱.*?(\d+).*?贯',
        r'(\d+).*?两.*?黄金',
        r'(\d+).*?两.*?白银',
        r'(\d+).*?贯.*?铜钱',
        r'赏.*?(\d+).*?两',
        r'得.*?(\d+).*?两',
        r'收入.*?(\d+).*?两',
        r'金.*?(\d+).*?两',
        r'银.*?(\d+).*?两',
    ],
    '现代收入': [
        r'(\d+).*?万.*?人民币',
        r'(\d+).*?元.*?人民币',
        r'人民币.*?(\d+)',
        r'(\d+).*?美元',
        r'美元.*?(\d+)',
        r'余额.*?(\d+)',
        r'赚.*?(\d+).*?万',
        r'收入.*?(\d+).*?万',
    ],
    '价格': [
        r'价格.*?(\d+)',
        r'(\d+).*?两.*?一',
        r'卖.*?(\d+)',
        r'买.*?(\d+)',
        r'值.*?(\d+)',
        r'花.*?(\d+)',
        r'成本.*?(\d+)',
    ],
    '现代到三国': [
        r'(带|拿|购买|买).*?(牛奶|巧克力|手电筒|电池|打火机|火柴|药品|抗生素|布料|玻璃|镜子|指南针|望远镜|工具|刀具|调料|香料|糖|盐|茶叶)',
        r'传送.*?(牛奶|巧克力|手电筒|电池|打火机|火柴|药品|抗生素|布料|玻璃|镜子|指南针|望远镜|工具|刀具|调料|香料|糖|盐|茶叶)',
        r'绿框.*?(牛奶|巧克力|手电筒|电池|打火机|火柴|药品|抗生素|布料|玻璃|镜子|指南针|望远镜|工具|刀具|调料|香料|糖|盐|茶叶)',
    ],
    '三国到现代': [
        r'(带回|拿回|变现).*?(古董|字画|玉器|金器|银器|铜器|瓷器|书籍|药材)',
        r'(古董|字画|玉器|金器|银器|铜器|瓷器|书籍|药材).*?(带回|拿回|变现)',
        r'卖.*?(古董|字画|玉器|金器|银器|铜器|瓷器|书籍|药材)',
    ]
}

def read_file(filepath):
    """读取文件，尝试多种编码"""
    encodings = ['utf-8', 'gbk', 'gb2312', 'utf-8-sig']
    for encoding in encodings:
        try:
            with open(filepath, 'r', encoding=encoding) as f:
                return f.read()
        except UnicodeDecodeError:
            continue
    return None

def chinese_to_arabic(chinese_num):
    """将中文数字转换为阿拉伯数字"""
    chinese_map = {
        '零': 0, '一': 1, '二': 2, '三': 3, '四': 4,
        '五': 5, '六': 6, '七': 7, '八': 8, '九': 9,
        '十': 10, '百': 100, '千': 1000
    }
    
    if chinese_num in chinese_map:
        return str(chinese_map[chinese_num])
    
    # 处理"十一"到"十九"
    if chinese_num.startswith('十') and len(chinese_num) == 2:
        return str(10 + chinese_map.get(chinese_num[1], 0))
    
    # 处理"二十"、"三十"等
    if len(chinese_num) == 2 and chinese_num[1] == '十':
        return str(chinese_map.get(chinese_num[0], 0) * 10)
    
    # 处理"二十一"、"三十五"等
    if len(chinese_num) == 3 and chinese_num[1] == '十':
        tens = chinese_map.get(chinese_num[0], 0) * 10
        ones = chinese_map.get(chinese_num[2], 0)
        return str(tens + ones)
    
    # 处理"一百"、"两百"等
    if '百' in chinese_num:
        if chinese_num == '一百':
            return '100'
        # 更复杂的百位数字可以在这里扩展
    
    return chinese_num

def split_chapters(content):
    """分割章节"""
    # 匹配 "第X章" 或 "第X.Y章" (阿拉伯数字) 或 "第一章" (中文数字)
    chapter_pattern = r'第([一二三四五六七八九十百千\d]+(?:\.\d+)?)章\s*(.*?)(?=\n|$)'
    matches = list(re.finditer(chapter_pattern, content))
    
    chapters = []
    for i, match in enumerate(matches):
        chapter_num_raw = match.group(1)
        chapter_title = match.group(2).strip()
        start_pos = match.start()
        
        # 转换中文数字为阿拉伯数字
        if re.match(r'^\d+(\.\d+)?$', chapter_num_raw):
            chapter_num = chapter_num_raw
        else:
            chapter_num = chinese_to_arabic(chapter_num_raw)
        
        # 确定章节内容的结束位置
        if i + 1 < len(matches):
            end_pos = matches[i + 1].start()
        else:
            end_pos = len(content)
        
        chapter_content = content[start_pos:end_pos]
        chapters.append({
            'num': chapter_num,
            'title': chapter_title,
            'content': chapter_content
        })
    
    return chapters

def extract_economic_data(chapter_content):
    """提取经济数据"""
    data = {
        '三国收入': [],
        '现代收入': [],
        '物品价格': [],
        '现代→三国': [],
        '三国→现代': []
    }
    
    # 提取三国收入
    for pattern in KEYWORDS['三国收入']:
        matches = re.finditer(pattern, chapter_content)
        for match in matches:
            # 获取匹配前后的上下文
            start = max(0, match.start() - 50)
            end = min(len(chapter_content), match.end() + 50)
            context = chapter_content[start:end].replace('\n', ' ')
            data['三国收入'].append(context.strip())
    
    # 提取现代收入
    for pattern in KEYWORDS['现代收入']:
        matches = re.finditer(pattern, chapter_content)
        for match in matches:
            start = max(0, match.start() - 50)
            end = min(len(chapter_content), match.end() + 50)
            context = chapter_content[start:end].replace('\n', ' ')
            data['现代收入'].append(context.strip())
    
    # 提取价格信息
    for pattern in KEYWORDS['价格']:
        matches = re.finditer(pattern, chapter_content)
        for match in matches:
            start = max(0, match.start() - 50)
            end = min(len(chapter_content), match.end() + 50)
            context = chapter_content[start:end].replace('\n', ' ')
            data['物品价格'].append(context.strip())
    
    # 提取现代→三国传送的物品
    for pattern in KEYWORDS['现代到三国']:
        matches = re.finditer(pattern, chapter_content)
        for match in matches:
            start = max(0, match.start() - 50)
            end = min(len(chapter_content), match.end() + 50)
            context = chapter_content[start:end].replace('\n', ' ')
            data['现代→三国'].append(context.strip())
    
    # 提取三国→现代带回的物品
    for pattern in KEYWORDS['三国到现代']:
        matches = re.finditer(pattern, chapter_content)
        for match in matches:
            start = max(0, match.start() - 50)
            end = min(len(chapter_content), match.end() + 50)
            context = chapter_content[start:end].replace('\n', ' ')
            data['三国→现代'].append(context.strip())
    
    # 去重
    for key in data:
        data[key] = list(set(data[key]))
    
    return data

def format_chapter_data(chapter_num, chapter_title, data):
    """格式化输出章节数据"""
    output = f"\n## 第{chapter_num}章 {chapter_title}\n"
    
    # 三国收入
    if data['三国收入']:
        output += "- **三国收入**：\n"
        for item in data['三国收入'][:5]:  # 最多显示5条
            output += f"  - {item}\n"
    else:
        output += "- **三国收入**：无\n"
    
    # 现代收入
    if data['现代收入']:
        output += "- **现代收入**：\n"
        for item in data['现代收入'][:5]:
            output += f"  - {item}\n"
    else:
        output += "- **现代收入**：无\n"
    
    # 物品价格
    if data['物品价格']:
        output += "- **物品价格**：\n"
        for item in data['物品价格'][:5]:
            output += f"  - {item}\n"
    else:
        output += "- **物品价格**：无\n"
    
    # 现代→三国
    if data['现代→三国']:
        output += "- **现代→三国**：\n"
        for item in data['现代→三国'][:5]:
            output += f"  - {item}\n"
    else:
        output += "- **现代→三国**：无\n"
    
    # 三国→现代
    if data['三国→现代']:
        output += "- **三国→现代**：\n"
        for item in data['三国→现代'][:5]:
            output += f"  - {item}\n"
    else:
        output += "- **三国→现代**：无\n"
    
    return output

def main():
    """主函数"""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    output = "# 小说经济数据完整提取报告\n\n"
    output += "提取时间：2026年3月9日\n"
    output += "覆盖范围：第1章至第180章\n\n"
    
    total_chapters = 0
    chapters_with_data = 0
    
    for filename in FILES:
        filepath = os.path.join(base_dir, filename)
        print(f"正在处理: {filename}")
        
        content = read_file(filepath)
        if not content:
            print(f"  错误: 无法读取文件 {filename}")
            continue
        
        chapters = split_chapters(content)
        print(f"  找到 {len(chapters)} 个章节")
        
        for chapter in chapters:
            total_chapters += 1
            data = extract_economic_data(chapter['content'])
            
            # 检查是否有数据
            has_data = any(data[key] for key in data)
            if has_data:
                chapters_with_data += 1
            
            output += format_chapter_data(chapter['num'], chapter['title'], data)
    
    output += f"\n\n---\n## 统计摘要\n"
    output += f"- 总章节数：{total_chapters}\n"
    output += f"- 含经济数据章节：{chapters_with_data}\n"
    output += f"- 无数据章节：{total_chapters - chapters_with_data}\n"
    
    # 保存结果
    output_file = os.path.join(base_dir, "经济数据报告.md")
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(output)
    
    print(f"\n完成！报告已保存至: {output_file}")
    print(f"总章节数: {total_chapters}")
    print(f"含经济数据章节: {chapters_with_data}")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
分析经济数据报告，生成关键统计摘要
"""

import re
import os

def read_file(filepath):
    """读取文件"""
    encodings = ['utf-8', 'gbk', 'gb2312', 'utf-8-sig']
    for encoding in encodings:
        try:
            with open(filepath, 'r', encoding=encoding) as f:
                return f.read()
        except UnicodeDecodeError:
            continue
    return None

def extract_key_numbers(content):
    """提取关键数字信息"""
    results = {
        '现代余额节点': [],
        '大额收入': [],
        '三国黄金': [],
        '三国白银': [],
        '物价数据': []
    }
    
    # 提取余额节点（百万、千万、亿级）
    balance_pattern = r'余额[：为](?:.*?)(\d{1,3}(?:,\d{3})*(?:\.\d{2})?)元|(\d+)万.*?余额|余额.*?(\d+)万'
    for match in re.finditer(balance_pattern, content):
        context_start = max(0, match.start() - 100)
        context_end = min(len(content), match.end() + 100)
        context = content[context_start:context_end].replace('\n', ' ')
        results['现代余额节点'].append(context.strip())
    
    # 提取大额收入（500万以上）
    income_pattern = r'收入.*?(\d+(?:,\d{3})*).*?万.*?元|转入.*?(\d+(?:,\d{3})*).*?元'
    for match in re.finditer(income_pattern, content):
        # 尝试提取数字
        num_str = match.group(1) or match.group(2)
        if num_str:
            num_str = num_str.replace(',', '')
            try:
                num = float(num_str)
                if num > 1000000:  # 超过一百万
                    context_start = max(0, match.start() - 80)
                    context_end = min(len(content), match.end() + 80)
                    context = content[context_start:context_end].replace('\n', ' ')
                    results['大额收入'].append(context.strip())
            except:
                pass
    
    # 提取三国黄金数据
    gold_pattern = r'(?:黄金|金子).*?(\d+).*?两|(\d+).*?两.*?(?:黄金|金子)'
    for match in re.finditer(gold_pattern, content):
        context_start = max(0, match.start() - 60)
        context_end = min(len(content), match.end() + 60)
        context = content[context_start:context_end].replace('\n', ' ')
        results['三国黄金'].append(context.strip())
    
    # 提取三国白银数据
    silver_pattern = r'(?:白银|银子).*?(\d+).*?两|(\d+).*?两.*?(?:白银|银子)'
    for match in re.finditer(silver_pattern, content):
        context_start = max(0, match.start() - 60)
        context_end = min(len(content), match.end() + 60)
        context = content[context_start:context_end].replace('\n', ' ')
        results['三国白银'].append(context.strip())
    
    return results

def parse_chapter_summary(report_path):
    """解析章节摘要"""
    content = read_file(report_path)
    if not content:
        return None
    
    # 提取每章的标题和是否有数据
    chapter_pattern = r'## (第[\d\.]+章[^\n]+)\n(.*?)(?=\n## |$)'
    chapters = []
    
    for match in re.finditer(chapter_pattern, content, re.DOTALL):
        chapter_title = match.group(1)
        chapter_content = match.group(2)
        
        # 检查是否所有类别都是"无"
        has_data = not all([
            '无\n' in line or '无$' in line 
            for line in chapter_content.split('\n') 
            if line.startswith('- **')
        ])
        
        # 统计数据条目数
        data_items = len([line for line in chapter_content.split('\n') if line.strip().startswith('- ') and '无' not in line])
        
        chapters.append({
            'title': chapter_title,
            'has_data': has_data,
            'data_count': data_items
        })
    
    return chapters

def main():
    """主函数"""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    report_path = os.path.join(base_dir, "经济数据报告.md")
    
    print("正在分析经济数据报告...")
    
    content = read_file(report_path)
    if not content:
        print("错误: 无法读取报告文件")
        return
    
    # 提取关键数字
    key_numbers = extract_key_numbers(content)
    
    # 解析章节摘要
    chapters = parse_chapter_summary(report_path)
    
    # 生成摘要报告
    summary = "# 小说经济数据统计分析\n\n"
    summary += "## 一、总体统计\n\n"
    
    if chapters:
        total = len(chapters)
        with_data = sum(1 for c in chapters if c['has_data'])
        summary += f"- **总章节数**: {total}\n"
        summary += f"- **含经济数据章节**: {with_data}\n"
        summary += f"- **无数据章节**: {total - with_data}\n"
        summary += f"- **数据覆盖率**: {with_data/total*100:.1f}%\n\n"
    
    # 关键章节列表
    summary += "## 二、重点经济数据章节\n\n"
    if chapters:
        important_chapters = sorted(
            [c for c in chapters if c['data_count'] >= 3],
            key=lambda x: x['data_count'],
            reverse=True
        )[:20]
        
        summary += "以下是数据条目最多的前20章：\n\n"
        for i, chapter in enumerate(important_chapters, 1):
            summary += f"{i}. {chapter['title']} - {chapter['data_count']}条数据\n"
    
    summary += "\n## 三、关键经济节点\n\n"
    
    # 现代余额节点
    if key_numbers['现代余额节点']:
        summary += "### 3.1 现代资产增长节点\n\n"
        unique_balances = list(set(key_numbers['现代余额节点']))[:10]
        for item in unique_balances:
            # 清理文本
            clean_item = ' '.join(item.split())
            if len(clean_item) > 150:
                clean_item = clean_item[:150] + "..."
            summary += f"- {clean_item}\n"
        summary += "\n"
    
    # 大额收入
    if key_numbers['大额收入']:
        summary += "### 3.2 大额收入记录\n\n"
        unique_income = list(set(key_numbers['大额收入']))[:10]
        for item in unique_income:
            clean_item = ' '.join(item.split())
            if len(clean_item) > 150:
                clean_item = clean_item[:150] + "..."
            summary += f"- {clean_item}\n"
        summary += "\n"
    
    # 三国黄金
    if key_numbers['三国黄金']:
        summary += "### 3.3 三国黄金交易\n\n"
        unique_gold = list(set(key_numbers['三国黄金']))[:10]
        for item in unique_gold:
            clean_item = ' '.join(item.split())
            if len(clean_item) > 150:
                clean_item = clean_item[:150] + "..."
            summary += f"- {clean_item}\n"
        summary += "\n"
    
    summary += "## 四、经济体系特点\n\n"
    summary += "### 4.1 双向经济循环\n"
    summary += "- 现代→三国：调料（白糖、精盐）、玻璃制品、烈酒、现代药品\n"
    summary += "- 三国→现代：古董、玉器、金银、药材\n\n"
    
    summary += "### 4.2 主要盈利模式\n"
    summary += "1. **古董变现**：从三国带回古董在现代拍卖\n"
    summary += "2. **降维打击**：现代廉价商品在三国高价出售\n"
    summary += "3. **药材倒卖**：三国名贵药材在现代市场交易\n"
    summary += "4. **军方合作**：向现代军方供应特殊药品\n\n"
    
    summary += "### 4.3 财富增长里程碑\n"
    summary += "- 第4章：首次变现，2783元\n"
    summary += "- 第5-6章：35万元（玉佩交易）\n"
    summary += "- 第22章：突破100万元\n"
    summary += "- 第32章：突破1000万元\n"
    summary += "- 第66章：接近8000万元\n"
    summary += "- 第74章：突破1亿元\n\n"
    
    summary += "---\n\n"
    summary += "*本报告基于自动化分析生成，可能存在遗漏或不准确之处*\n"
    
    # 保存摘要
    output_path = os.path.join(base_dir, "经济数据统计摘要.md")
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(summary)
    
    print(f"分析完成！摘要已保存至: {output_path}")
    
    # 显示简要统计
    if chapters:
        print(f"\n总章节数: {len(chapters)}")
        print(f"含数据章节: {sum(1 for c in chapters if c['has_data'])}")
        print(f"数据条目总数: {sum(c['data_count'] for c in chapters)}")

if __name__ == "__main__":
    main()

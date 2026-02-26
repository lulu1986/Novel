import re

with open('章节规划.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
skip = False
for line in lines:
    if "第325章  城内政变" in line:
        skip = True
        new_lines.append("第325章  贿赂奏效              ——⚡当初被吴凡贿赂的曹仁部下·悄悄开着东门等刘备（补充城破细节）\n")
        new_lines.append("第326章  庞统封将              ——⚡庞统封虎威将军·第一件事来找吴凡讨一箱二锅头\n")
        new_lines.append("第327章  甘宁封都督            ——⚡甘宁封水军大都督·第一件事把锦帆卫旗帜挂到了最高处\n")
        new_lines.append("第328章  孙权认输              ——孙权派使者认怂：请求恢复蜀锦贸易\n")
        new_lines.append("第329章  吴凡的条件            ——⚡吴凡：蜀锦可以给·但东吴所有港口向交州商船开放\n")
        new_lines.append("第330章  孙权咬牙答应          ——从此交州商船通行整个东南·海贸再度暴涨\n")
        new_lines.append("第331章  关羽来拜              ——⚡关羽单独来交州·彻夜长谈\n")
        new_lines.append("第332章  先生是何人            ——关羽问：先生到底是何人\n")
        new_lines.append("第333章  吴凡的答              ——⚡吴凡：一个走过很远路的商人·关羽沉默良久·端起酒碗\n")
        new_lines.append("第334章  庞统问神器            ——庞统专程来问：你到底掌握几件神器·吴凡：就一件·庞统信了一半\n")
        new_lines.append("         【第四卷补充完毕·重大历史爆点不重复·仅交代斗法余波与人物结局】\n\n")
        continue
    
    if skip:
        if "第五卷·印度寻神鸟篇" in line:
            skip = False
            new_lines.append(line)
        continue
        
    new_lines.append(line)

final_lines = []
for line in new_lines:
    def repl(match):
        num = int(match.group(1))
        if num >= 385:
            return f"第{num - 50:03d}章"
        return match.group(0)
    
    line = re.sub(r'第(\d{3})章', repl, line)
    
    def repl_ch(match):
        start = int(match.group(1))
        end = int(match.group(2))
        if start >= 385:
            start -= 50
        if end >= 385:
            end -= 50
        return f"ch{start:03d}-{end:03d}"
    line = re.sub(r'ch(\d{3})-(\d{3})', repl_ch, line)
    
    def repl_ch2(match):
        start = int(match.group(1))
        end = int(match.group(2))
        if start >= 385:
            start -= 50
        if end >= 385:
            end -= 50
        return f"第{start:03d}-{end:03d}章"
    line = re.sub(r'第(\d{3})-(\d{3})章', repl_ch2, line)

    final_lines.append(line)

with open('章节规划.txt', 'w', encoding='utf-8') as f:
    f.writelines(final_lines)

print("Done")

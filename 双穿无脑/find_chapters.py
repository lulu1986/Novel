import io, re

with io.open('章节规划.txt', 'r', encoding='utf-8-sig') as f:
    lines = f.readlines()

# Find chapter numbers for specific story beats in Vol6+7
keywords = [
    '诺贝尔名单', '吴凡要求全程署名', '匿名贡献者',
    '菜市场买菜', '菜市场',
    '唯一一次采访', '一个旧铜瓶',
    '二十年后', '你认错人了',
    '后悔过吗', '值了',
    '空间时代开幕', '虫洞货运站',
]

for kw in keywords:
    for i, l in enumerate(lines):
        if kw in l:
            # Find most recent chapter heading before this line
            for j in range(i, max(0, i-5), -1):
                m = re.match(r'^第(\d+)章', lines[j])
                if m:
                    print(f"Ch{m.group(1)}: '{kw}' — {l.strip()[:60]}")
                    break
            break

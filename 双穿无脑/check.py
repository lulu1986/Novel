import re
content = open('正文41-60章.txt', encoding='utf-8').read()
print('Total lines:', content.count('\n'))
print('Total chars:', len(content))
print('--- Last 300 chars ---')
print(content[-300:])
print('--- Chapter locations ---')
for tag in ['第047章', '第048章', '第049章', '第050章']:
    idx = content.find(tag)
    print(f'{tag} at index: {idx}')
    if idx >= 0:
        snippet = content[idx:idx+60].replace('\n','↵')
        print(f'  snippet: {snippet}')
        cjk = len(re.findall('[\u4e00-\u9fff]', content[idx:idx+4000]))
        print(f'  CJK in next 4000 chars: {cjk}')

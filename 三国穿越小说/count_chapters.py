import re

with open(r'c:\Users\xiaol\Desktop\小说\三国穿越小说\115 小说.md', encoding='utf-8') as f:
    content = f.read()

chapters = re.split(r'(?=^# 第)', content, flags=re.MULTILINE)

results = []
for ch in chapters:
    if not ch.strip():
        continue
    title_match = re.match(r'# (.+)', ch)
    title = title_match.group(1) if title_match else '(unknown)'
    body = ch[ch.index('\n')+1:] if '\n' in ch else ''
    char_count = len(body.replace('\n', '').replace(' ', '').replace('\r', '').replace('-', '').replace('#', '').replace('*', '').replace('…', '…'))
    status = 'OK' if char_count >= 2000 else '<<<不足2000'
    results.append((title, char_count, status))

print('共 %d 章\n' % len(results))
for title, count, status in results:
    print('%s  %5d字  %s' % (status, count, title))

under = [(t, c) for t, c, s in results if c < 2000]
print('\n不足2000字的章节共 %d 个' % len(under))

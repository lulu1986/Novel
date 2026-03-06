import codecs
import re

with codecs.open('tmp_git.txt', 'r', 'utf-16') as f:
    text = f.read()

parts = re.split(r'(第\d+章.*(?:\r?\n|$))', text)
chapters = {}
current_chap = None
content = ''

for i, part in enumerate(parts):
    if i == 0:
        continue
    match = re.match(r'第(\d+)章.*', part)
    if match:
        if current_chap is not None:
            chapters[current_chap] += content
        current_chap = int(match.group(1))
        chapters[current_chap] = part
        content = ''
    else:
        content += part

if current_chap is not None:
    chapters[current_chap] += content

print('Original keys:', sorted(chapters.keys()))

with codecs.open('run_fix.py', 'r', 'utf-8') as f:
    run_fix = f.read()

try:
    c128 = run_fix.split('ch128_text = \"\"\"')[1].split('\"\"\"')[0].strip()
    chapters[128] = c128 + '\n\n'
    print('Replaced Ch 128 from run_fix.py, len:', len(c128))
except Exception as e:
    print('Failed to get 128 from run_fix.py', e)

try:
    c129 = run_fix.split('ch129_text = \"\"\"')[1].split('\"\"\"')[0].strip()
    chapters[129] = c129 + '\n\n'
    print('Replaced Ch 129 from run_fix.py, len:', len(c129))
except Exception as e:
    print('Failed c129', e)

sorted_text = ''
for i in range(121, 161):
    if i in chapters:
        sorted_text += chapters[i].strip() + '\n\n\n'

with codecs.open(r'c:\Users\xiaol\Desktop\小说\双穿无脑\正文121-160章.txt', 'w', 'utf-8') as f:
    f.write(sorted_text)

print('Saved proper sorted file to 正文121-160章.txt!')
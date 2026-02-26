import re

def count_cjk(text):
    return len(re.findall(r'[\u4e00-\u9fff]', text))

with open('正文41-60章.txt', 'r', encoding='utf-8') as f:
    content = f.read()

ch48_idx = content.find('    第048章')
ch49_idx = content.find('    第049章')
ch50_idx = content.find('    第050章')
ch51_idx = content.find('    第051章')

if ch51_idx == -1:
    ch51_idx = len(content)

ch48_text = content[ch48_idx:ch49_idx]
ch49_text = content[ch49_idx:ch50_idx]
ch50_text = content[ch50_idx:ch51_idx]

print(f"Ch48 CJK count: {count_cjk(ch48_text)}")
print(f"Ch49 CJK count: {count_cjk(ch49_text)}")
print(f"Ch50 CJK count: {count_cjk(ch50_text)}")

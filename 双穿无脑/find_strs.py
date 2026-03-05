# -*- coding: utf-8 -*-
import io, re, json

results = []
files_to_check = ['正文1-20章.txt', '正文21-40章.txt', '正文41-60章.txt', '正文61-80章.txt']

for file in files_to_check:
    filepath = 'c:/Users/xiaol/Desktop/小说/双穿无脑/' + file
    with io.open(filepath, 'r', encoding='utf-8-sig') as f:
        text = f.read()
    
    for m in re.finditer(r'“[^”]{0,40}(?:失踪|去哪).{0,40}？”', text):
        results.append({'file': file, 'match': m.group(0)})

print(json.dumps(results, ensure_ascii=False, indent=2))

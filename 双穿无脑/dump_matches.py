# -*- coding: utf-8 -*-
import io, json, re

results = []
for file in ['正文1-20章.txt', '正文21-40章.txt', '正文41-60章.txt', '正文61-80章.txt']:
    with io.open(file, 'r', encoding='utf-8-sig') as f:
        text = f.read()
    
    # Just look for '出差' anywhere
    for m in re.finditer(r'.{0,20}出差.{0,20}', text):
        results.append({
            'file': file,
            'match': m.group(0),
            'start': m.start()
        })

with io.open('dump_matches.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

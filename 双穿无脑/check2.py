# -*- coding: utf-8 -*-
import io, re, json

path61 = 'c:/Users/xiaol/Desktop/小说/双穿无脑/正文61-80章.txt'
with io.open(path61, 'r', encoding='utf-8-sig') as f:
    t = f.read()

results = []
for m in re.finditer(r'.{0,5}陈老司令.{0,30}', t):
    results.append({'type': '陈老司令', 'match': m.group(0)})
for m in re.finditer(r'.{0,5}首长.{0,10}', t):
    results.append({'type': '首长', 'match': m.group(0)})
for m in re.finditer(r'.{0,5}内卫.{0,10}', t):
    results.append({'type': '内卫', 'match': m.group(0)})
for m in re.finditer(r'.{0,5}军方.{0,15}', t):
    results.append({'type': '军方', 'match': m.group(0)})

with io.open('remain_check.json', 'w', encoding='utf-8') as fo:
    json.dump(results, fo, ensure_ascii=False, indent=2)

# -*- coding: utf-8 -*-
import io, re

path61 = 'c:/Users/xiaol/Desktop/小说/双穿无脑/正文61-80章.txt'
with io.open(path61, 'r', encoding='utf-8-sig') as f:
    t = f.read()

# Find all remaining 陈老司令
for m in re.finditer(r'.{0,5}陈老司令.{0,30}', t):
    print(repr(m.group(0)))

print('---')

# Find all remaining 首长
for m in re.finditer(r'.{0,5}首长.{0,30}', t):
    print(repr(m.group(0)))

print('---')

# Find all remaining 内卫
for m in re.finditer(r'.{0,5}内卫.{0,30}', t):
    print(repr(m.group(0)))

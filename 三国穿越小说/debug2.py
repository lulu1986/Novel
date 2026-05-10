# -*- coding: utf-8 -*-

file_path = r"c:\Users\xiaol\Desktop\小说\三国穿越小说\115 小说.md"

with open(file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if '臧霸猛地回头' in line:
        print(f"第{i+1}行: {repr(line)}")
        if i > 0:
            print(f"前一行: {repr(lines[i-1])}")
        if i < len(lines) - 1:
            print(f"后一行: {repr(lines[i+1])}")

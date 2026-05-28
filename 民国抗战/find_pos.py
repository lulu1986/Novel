# -*- coding: utf-8 -*-

file_path = r'c:\Users\xiaol\Desktop\小说\民国抗战\1到40章.txt'

# 读取文件
with open(file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# 查找"挺好"这一行，它在第39章快结束的地方
for i, line in enumerate(lines[12400:12500], start=12400):
    if '挺好' in line or '上海' in line:
        print(f'第{i+1}行: {line.strip()}')

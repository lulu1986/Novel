# -*- coding: utf-8 -*-

file_path = r'c:\Users\xiaol\Desktop\小说\民国抗战\1到40章.txt'

# 读取文件
with open(file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f'文件总行数: {len(lines)}')

# 查找第39章的位置
for i, line in enumerate(lines):
    if '第039章' in line or '第39章' in line:
        print(f'第39章在第{i+1}行: {line.strip()}')
    if '第040章' in line or '第40章' in line:
        print(f'第40章在第{i+1}行: {line.strip()}')
    if '第041章' in line or '第41章' in line:
        print(f'第41章在第{i+1}行: {line.strip()}')
        
# 查找关键文本位置（用于定位插入点）
for i, line in enumerate(lines):
    if '韩铁已经蹲在轮边' in line:
        print(f'装甲车检查段在第{i+1}行')
        break

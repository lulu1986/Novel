# -*- coding: utf-8 -*-

file_path = r'c:\Users\xiaol\Desktop\小说\民国抗战\1到40章.txt'

# 读取文件
with open(file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# 查找第39章的结束位置（找"本章完"和"第一卷进度：39/71章"）
for i, line in enumerate(lines):
    if '第一卷进度：39/71章' in line:
        print(f'第39章结束标记在第{i+1}行')
        # 在这之前插入内容
        # 往前找20行，看看有什么
        for j in range(max(0, i-20), i):
            print(f'第{j+1}行: {lines[j].strip()}')
        break

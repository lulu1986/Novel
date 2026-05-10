# -*- coding: utf-8 -*-

file_path = r"c:\Users\xiaol\Desktop\小说\三国穿越小说\115 小说.md"

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 查找"开城"周围的内容
idx1 = content.find('"开城。"')
if idx1 >= 0:
    print("找到'开城'在位置:", idx1)
    print("前后100个字符:")
    print(repr(content[idx1-50:idx1+150]))
    print()

# 查找"臧霸猛地回头"周围的内容
idx2 = content.find('臧霸猛地回头')
if idx2 >= 0:
    print("找到'臧霸猛地回头'在位置:", idx2)
    print("前后100个字符:")
    print(repr(content[idx2-50:idx2+150]))
    print()

# 查找"侯成看着他"周围的内容
idx3 = content.find('侯成看着他，声音嘶哑却坚定')
if idx3 >= 0:
    print("找到'侯成看着他'在位置:", idx3)
    print("前后100个字符:")
    print(repr(content[idx3-50:idx3+100]))

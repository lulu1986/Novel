import re

def search():
    with open(r'c:\Users\xiaol\Desktop\小说\双穿无脑\正文101-120章.txt', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        for i, line in enumerate(lines):
            # Print specifically line 255
            if i + 1 == 255:
                print(f"Line 255: {line.strip()}")
            if '苏颜' in line:
                print(f"Found 苏颜 at line {i+1}: {line.strip()}")
            if '陈薇' in line:
                print(f"Found 陈薇 at line {i+1}: {line.strip()}")
search()
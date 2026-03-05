import re

file_path = "c:\\Users\\xiaol\\Desktop\\小说\\双穿无脑\\正文101-120章.txt"
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

for i in range(105, 116):
    exp_file = f"c:\\Users\\xiaol\\Desktop\\小说\\双穿无脑\\expanded_ch{i}.txt"
    with open(exp_file, 'r', encoding='utf-8') as f_exp:
        new_text = f_exp.read()
    
    # We want to replace everything from "### 第{i}章" to the next "### 第{i+1}章" (or EOF)
    pattern = rf"(### 第{i}章.*?\n)(?=### 第{i+1}章|$)"
    
    # Check if the text matches
    match = re.search(pattern, content, re.DOTALL)
    if match:
        content = content[:match.start()] + new_text + "\n\n" + content[match.end():]
        print(f"Replaced chapter {i}")
    else:
        print(f"Could not find chapter {i}")

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Merge done!")

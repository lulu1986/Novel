import io

file_path = '正文21-40章.txt'

with io.open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

old_str = "第036章 ★重返建业【三】"
new_str = "第036章 ◆张昭刁难【三】"

if old_str in content:
    content = content.replace(old_str, new_str)
    with io.open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Corrected title for Chapter 36.")
else:
    print("Not found.")

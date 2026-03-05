import sys

file_path = "c:\\Users\\xiaol\\Desktop\\小说\\双穿无脑\\正文61-80章.txt"
new_content_path = "c:\\Users\\xiaol\\Desktop\\小说\\双穿无脑\\new_ch69_end.txt"

with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

with open(new_content_path, "r", encoding="utf-8") as f:
    new_content = f.read()

# Lines 1 to 918 (index 0 to 917).
kept_lines = lines[:918]

with open(file_path, "w", encoding="utf-8") as f:
    for line in kept_lines:
        f.write(line)
    if not kept_lines[-1].endswith("\n"):
        f.write("\n")
    f.write(new_content)
    f.write("\n")

print("File successfully replaced.")
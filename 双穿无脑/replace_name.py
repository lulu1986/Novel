import os

file_path = "章节规划.txt"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace the names
content = content.replace("苏瑾", "林婉")
content = content.replace("苏家", "林家")
content = content.replace("苏小姐", "林小姐")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Replacement complete.")

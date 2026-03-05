import io
import re

file_path = '正文21-40章.txt'

with io.open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace("第055.1章 庄园邀约与烈马", "第038.1章 庄园邀约与烈马")
content = content.replace("第055.2章 献酒与深谈", "第038.2章 献酒与深谈")
content = content.replace("第055.3章 三天后的来电", "第038.3章 三天后的来电")
content = content.replace("第055.4章 筹备与新计划", "第038.4章 筹备与新计划")

with io.open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Renamed errant 55.x to 38.x successfully.")

import re

with open("正文21-40章.txt", "r", encoding="utf-8-sig") as f:
    text = f.read()

pattern = re.compile(r'(周瑜笑了笑.*?留在建业？)', re.DOTALL)
match = pattern.search(text)
if match:
    print("Found! First 100 chars:\n", match.group(1)[:100])
else:
    print("Not found.")

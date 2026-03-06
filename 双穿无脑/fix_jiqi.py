import os
import random
import re

files_to_fix = [
    r'c:\Users\xiaol\Desktop\小说\双穿无脑\正文101-120章.txt',
    r'c:\Users\xiaol\Desktop\小说\双穿无脑\正文121-160章.txt'
]

choices = [
    ('极为', 20),
    ('十分', 20),
    ('非常', 15),
    ('异常', 10),
    ('极度', 10),
    ('', 25)
]

population = []
for val, weight in choices:
    population.extend([val] * weight)

def replace_jiqi(match):
    return random.choice(population)

for filepath in files_to_fix:
    if not os.path.exists(filepath):
        continue
        
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    original = content.count('极其')
    if original > 0:
        random.seed()
        new_content = re.sub('极其', replace_jiqi, content)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print("Fixed " + filepath + " replaced " + str(original))

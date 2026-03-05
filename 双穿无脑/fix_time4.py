# -*- coding: utf-8 -*-
import io, re

files_to_check = ['正文1-20章.txt', '正文21-40章.txt', '正文41-60章.txt', '正文61-80章.txt']

patterns = [
    (r'消失了好几天', '闭关了好一会儿'),
    (r'这几天.?你去哪\w*了？', '刚才你去哪了？'),
    (r'你这两天跑哪去了', '刚才去哪了'),
    (r'消失了一天', '离开了一会儿'),
    (r'你这段时间跑哪去了', '刚才去哪了'),
    (r'一消失就是几天', '突然就闷不吭声'),
    (r'你是不是失踪了', '刚才没找到你'),
    (r'出差.*?回来了', '实验做完了回来了'),
    (r'消失了好一段时间', '一直在闭门实验'),
]

for file in files_to_check:
    filepath = 'c:/Users/xiaol/Desktop/小说/双穿无脑/' + file
    try:
        with io.open(filepath, 'r', encoding='utf-8-sig') as f:
            text = f.read()
        
        original_text = text
        for p, r in patterns:
            text = re.sub(p, r, text)
            
        if text != original_text:
            with io.open(filepath, 'w', encoding='utf-8-sig') as f_out:
                f_out.write(text)
            print("Fixed minor time mismatch strings in " + file)
            
    except Exception as e:
        print(f"Error reading {file}: {e}")

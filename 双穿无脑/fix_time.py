import io
import re

files_to_check = ['正文1-20章.txt', '正文21-40章.txt', '正文41-60章.txt', '正文61-80章.txt']

for file in files_to_check:
    filepath = 'c:/Users/xiaol/Desktop/小说/双穿无脑/' + file
    with io.open(filepath, 'r', encoding='utf-8-sig') as f:
        text = f.read()
    
    modified = False

    # Fix 1: Ch 21-40 强子出差 (Zhao Qiang business trip)
    old_zhang = r'“强子，我这几天要秘密出差一趟，去一个极其偏远且没有信号的地方，可能完全联系不上我。我不在的这段时间，公司的安保工作你必须给我死死地盯紧了。尤其是研发中心的核心实验室和生产车间的核心流水线，安保级别提升到最高，实行二十四小时无死角监控，任何人都不得随意进出。”'
    new_zhang = '“强子，我最近要专注进行高密级的闭门实验，不能被打扰。公司的安保工作你必须给我死死地盯紧了。尤其是研发中心的核心实验室和生产车间，安保级别提升到最高，实行二十四小时无死角监控，任何人都不得随意进出。”'
    m = re.search(old_zhang, text)
    if m:
        text = text.replace(m.group(0), new_zhang)
        modified = True
        print('Fixed: ' + file + ' - Zhao Qiang Dialog')

    # Fix 2: Another similar mention where he comes back and says sorry for disappearing
    patterns = [
        (r'消失了好几天', '闭关了好一会儿'),
        (r'消失了几天', '忙活了一阵'),
        (r'没见你人影', '在忙核心机密'),
        (r'出差.*?回来了', '实验做完了'),
        (r'怎么去出差', '怎么在闭门实验'),
        (r'消失了好一段时间', '闭关了一阵'),
    ]

    for p, r_text in patterns:
        if re.search(p, text):
            text = re.sub(p, r_text, text)
            modified = True
            print('Fixed text pattern in ' + file)

    if modified:
        with io.open(filepath, 'w', encoding='utf-8-sig') as f:
            f.write(text)

print("Done")

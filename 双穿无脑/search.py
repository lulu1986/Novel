import os, glob

folder = r'c:\Users\xiaol\Desktop\小说\双穿无脑'
for filepath in glob.glob(os.path.join(folder, '正文*.txt')):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            for i, line in enumerate(lines):
                if '王老板' in line or '保利' in line or '拍卖' in line:
                    print(f'{os.path.basename(filepath)}:{i+1}: {line.strip()[:100]}')
    except Exception as e:
        pass

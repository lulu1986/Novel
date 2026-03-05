# -*- coding: utf-8 -*-
import io, re

files_to_check = ['正文21-40章.txt']

for file in files_to_check:
    filepath = 'c:/Users/xiaol/Desktop/小说/双穿无脑/' + file
    try:
        with io.open(filepath, 'r', encoding='utf-8-sig') as f:
            text = f.read()

        # Print chunk to visually see exact chars.
        idx = text.find('强子')
        if idx != -1:
            print(f"Found '强子' at {idx}")
            chunk = text[idx:idx+150]
            print(repr(chunk))
            
            # Use basic string replacement with wildcard
            old_str = chunk[0:136] 
            # This corresponds to "强子，我这几天要秘密出差一趟，去一个极其偏远且没有信号的地方，可能完全联系不上我。我不在的这段时间，公司的安保工作你必须给我死死地盯紧了。尤其是研发中心的核心实验室和生产车间的核心流水线，安保级别提升到最高，实行二十四小"
            new_str = '强子，我最近要专注进行高密级的闭门实验，不能被打扰。公司的安保工作你必须给我死死地盯紧了。尤其是研发中心的核心实验室和生产车间，安保级别提升到最高，实行二十四小'
            
            # Using regex to match taking spaces/newlines into account just in case
            regex_str = r'强子，我这几天要秘密出差一趟.*?实行二十四小'
            text = re.sub(regex_str, new_str, text, flags=re.DOTALL)
            
            with io.open(filepath, 'w', encoding='utf-8-sig') as f_out:
                f_out.write(text)
            print("Successfully replaced with regex!")

    except Exception as e:
        print(f"Error reading {file}: {e}")

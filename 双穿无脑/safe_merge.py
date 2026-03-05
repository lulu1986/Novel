import sys
import io

def safe_merge():
    file_path = r"c:\Users\xiaol\Desktop\小说\双穿无脑\正文101-120章.txt"
    try:
        with io.open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
    except Exception as e:
        print("Cannot read file")
        return
        
    for i in range(105, 116):
        exp_file = rf"c:\Users\xiaol\Desktop\小说\双穿无脑\expanded_ch{i}.txt"
        try:
            with io.open(exp_file, "r", encoding="utf-8") as f_exp:
                new_text = f_exp.read()
        except:
            print(f"Could not read expanded file for ch {i}")
            continue
            
        import re
        # Precise safe replacement using index slicing rather than matching full text to end of file
        # Find chapter i title
        match_start = re.search(rf"### 第{i}章.*?\n", content)
        if match_start:
            start_idx = match_start.start()
            
            # Find next chapter title
            if i < 115:
                match_end = re.search(rf"### 第{i+1}章", content[start_idx+1:])
                if match_end:
                    end_idx = start_idx + 1 + match_end.start()
                else:
                    end_idx = len(content)
            else:
                # Chapter 115 goes to the end
                end_idx = len(content)
                
            # Replace
            content = content[:start_idx] + new_text + "\n\n" + content[end_idx:]
            print(f"Successfully safely merged Chapter {i}")
        else:
             print(f"Could not find marker for chapter {i}")
             
    with io.open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Done!")

safe_merge()

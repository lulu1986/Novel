import codecs

file_path = r"c:\Users\xiaol\Desktop\小说\双穿无脑\正文121-160章.txt"
with codecs.open(r"c:\Users\xiaol\Desktop\小说\双穿无脑\write_ch128_129_v2.py", 'r', 'utf-8') as f:
    text = f.read()

# Extract the newly written chapters from the string variable ch128_text
ch128 = text.split('ch128_text = """')[1].split('"""')[0].strip()

with codecs.open(file_path, 'r', 'utf-8') as f:
    orig = f.read()

idx_128_old = orig.find('第128章 海船升级')
idx_134 = orig.find('第134章 林婉')

if idx_128_old != -1 and idx_134 != -1:
    new_content = orig[:idx_128_old] + ch128 + "\n\n\n" + orig[idx_134:]
    with codecs.open(file_path, 'w', 'utf-8') as f:
        f.write(new_content)
    print("Successfully replaced old Ch128 with new Ch128 & Ch129.")
else:
    print(f"Could not find boundaries: 128_old={idx_128_old}, 134={idx_134}")

    # Remove the old Ch129 and Ch130 which are at the very beginning of the file to clean up
    idx_129_start = new_content.find('第129章 ★百亿节点')
    idx_132_start = new_content.find('第132章 千里眼')
    
    if idx_129_start == 1 or idx_129_start == 0:
        new_content2 = new_content[idx_132_start:]
        with codecs.open(file_path, 'w', 'utf-8') as f:
            f.write(new_content2)
        print("Cleaned up old 129, 130 at the beginning.")


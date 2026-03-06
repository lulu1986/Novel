import codecs, re

try:
    text = codecs.open(r'c:\Users\xiaol\Desktop\小说\双穿无脑\正文121-160章.txt', 'r', 'utf-8').read()

    c1 = text.find('第124章 ')
    c2 = text.find('第125章 ')
    c3 = text.find('第126章 ')
    c4 = text.find('第127章 ')
    c5 = text.find('第128章 ')

    def count_cjk(s): return len(re.findall(r'[\u4e00-\u9fff]', s))

    results = []
    results.append("Ch124: " + str(count_cjk(text[c1:c2])))
    results.append("Ch125: " + str(count_cjk(text[c2:c3])))
    results.append("Ch126: " + str(count_cjk(text[c3:c4])))
    results.append("Ch127: " + str(count_cjk(text[c4:c5])))

    with open("result.txt", "w") as f:
        f.write("\n".join(results))
    print("Done")
except Exception as e:
    print(e)

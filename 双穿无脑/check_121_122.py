import codecs

filename = r'c:\Users\xiaol\Desktop\小说\双穿无脑\正文121-160章.txt'
with codecs.open(filename, 'r', 'utf-8') as f:
    text = f.read()

ch121_start = text.find('第121章 终极药物死局！曹操的降维依赖！')
ch122_start = text.find('第122、123章 狂暴的降维军火商！神钢出世逼疯三国！')
ch124_start = text.find('第124章 情报网成型')

print("Ch121 count:", len(text[ch121_start:ch122_start]))
print("Ch122 count:", len(text[ch122_start:ch124_start]))
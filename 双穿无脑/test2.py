import codecs
with codecs.open('run_fix.py', 'r', 'utf-8') as f:
    text = f.read()

c128 = text.split('ch128_text = """')[1].split('"""')[0].strip()
print('c128 starts with:', c128[:100])
print('c128 len:', len(c128))
print('c128 contains 129?!', 'ตฺ129ีย' in c128)

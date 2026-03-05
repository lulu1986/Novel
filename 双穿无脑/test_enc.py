# -*- coding: utf-8 -*-
import io

with io.open('zezhang.txt', 'w', encoding='utf-8') as f:
    f.write(u'\u7b2c075\u7ae0  \u65b0\u836f\u63a8\u4ecb\u4f1a\u3010\u73b0\u3011')

with io.open('zezhang.txt', 'r', encoding='utf-8') as f:
    c = f.read()
print(repr(c))

# -*- coding: utf-8 -*-
"""Add 仙人/仙界 self-identification at 3 new scenes in 正文1-20章.txt"""

path = r'c:\Users\xiaol\Desktop\小说\双穿无脑\正文1-20章.txt'
NL = '\r\n'
Q = {
    'L': '\u201c',
    'R': '\u201d',
}

with open(path, encoding='utf-8-sig', newline='') as f:
    lines = f.readlines()

print(f'Total lines before: {len(lines)}')

def find(keyword):
    for i, l in enumerate(lines):
        if keyword in l:
            return i
    raise RuntimeError(f'Not found: {repr(keyword)}')

# Locate the three scenes
idx_A = find('\u6211\u59d3\u5434\uff0c\u540d\u51e1\u3002\u6682\u4f4f\u6c5f\u8fb9')   # 我姓吴，名凡。暂住江边
idx_B = find('\u6211\u672c\u662f\u8def\u8fc7\uff0c\u4e0d\u60f3\u591a\u9020\u6740\u5b7d')  # 我本是路过，不想多造杀孽
idx_C = find('\u7518\u5b81\u63e1\u7d27\u5ce8\u7709\u523a')                               # 甘宁握紧峨眉刺

print(f'A idx={idx_A} L{idx_A+1}: {lines[idx_A].rstrip()[:55]}')
print(f'B idx={idx_B} L{idx_B+1}: {lines[idx_B].rstrip()[:55]}')
print(f'C idx={idx_C} L{idx_C+1}: {lines[idx_C].rstrip()[:55]}')
print(f'C insert after idx={idx_C+4} L{idx_C+5}: {lines[idx_C+4].rstrip()[:55]}')

# ── C: after "吴凡淡淡一笑" insert 仙界 declaration before "我是谁并不重要" ──
# "吴凡淡淡一笑" is 4 lines after the 甘宁握紧峨眉刺 anchor
idx_C_insert = idx_C + 4
c1 = (Q['L'] + '\u4ed99\u754c\u4e2d\u4eba\uff0c\u6e38\u5386\u51e1\u95f4\u3002' + Q['R']
      + '\u4ed96\u5e73\u9759\u5730\u5410\u51fa\u8fd9\u51e0\u4e2a\u5b57\uff0c\u8bed\u6c14\u5982\u540c\u5728\u9648\u8ff0\u4e00\u4ef6\u5bfb\u5e38\u4e8b\u5b9e\u3002' + NL)
c2 = ('\u7518\u5b81\u773c\u795e\u5fae\u5fae\u4e00\u7f29\uff0c\u5374\u4e0d\u7f6e\u53ef\u5426\uff0c\u6ca1\u6709\u8bf4\u8bdd\u3002' + NL)
lines[idx_C_insert+1:idx_C_insert+1] = [c1, c2]
print(f'\nC done: inserted 2 lines after L{idx_C_insert+1}')

# ── B: after "我本是路过，不想多造杀孽" insert bandit question + 仙界 response ──
b1 = ('\u5200\u75a4\u5927\u6c49\u786c\u6491\u4e86\u53e3\u6c14\uff0c\u58f0\u97f3\u53d1\u8679\u5730\u8ff8\u51fa\u4e00\u53e5\uff1a'
      + Q['L'] + '\u60a8\u2026\u2026\u60a8\u662f\u54ea\u8def\u9ad8\u4eba\uff1f' + Q['R'] + NL)
b2 = ('\u5434\u51e1\u6de1\u6de1\u626b\u4e86\u90a3\u5200\u75a4\u5927\u6c49\u4e00\u773c\uff0c\u8bed\u6c14\u968f\u610f\u5374\u81ea\u5e26\u4e00\u80a1\u4ee4\u4eba\u997c\u606f\u7684\u538b\u8feb\u611f\uff1a'
      + Q['L'] + '\u4ed99\u754c\u6765\u7684\u3002\u4e0b\u51e1\u5386\u52ab\uff0c\u8def\u8fc7\u6b64\u5904\u3002' + Q['R'] + NL)
lines[idx_B+1:idx_B+1] = [b1, b2]
print(f'B done: inserted 2 lines after L{idx_B+1}')

# ── A: after "我姓吴，名凡。暂住江边悦来客栈" insert crowd question + 仙界 reply ──
a1 = ('\u968f\u4ece\u8fd8\u60f3\u518d\u95ee\uff0c\u5374\u542c\u8eab\u65c1\u4eba\u7fa4\u4e2d\u6709\u4eba\u8f7b\u8f7b\u95ee\u9053\uff1a'
      + Q['L'] + '\u6069\u516c\u2026\u2026\u60a8\u662f\u4ece\u54ea\u91cc\u6765\u7684\uff1f' + Q['R'] + NL)
a2 = ('\u5434\u51e1\u662f\u6b65\u672a\u505c\uff0c\u53ea\u662f\u80cc\u5bf9\u4eba\u7fa4\uff0c\u6de1\u6de1\u56de\u4e86\u4e09\u4e2a\u5b57\uff1a' + NL)
a3 = (Q['L'] + '\u4ed99\u754c\u6765\u7684\u3002' + Q['R'] + NL)
a4 = ('\u8fd9\u4e09\u4e2a\u5b57\uff0c\u843d\u5165\u4eba\u7fa4\uff0c\u56db\u5468\u4e00\u65f6\u9d89\u96c5\u3002' + NL)
lines[idx_A+1:idx_A+1] = [a1, a2, a3, a4]
print(f'A done: inserted 4 lines after L{idx_A+1}')

with open(path, 'w', encoding='utf-8-sig', newline='') as f:
    f.writelines(lines)

print(f'\nFinal lines: {len(lines)}')
print('File written.')

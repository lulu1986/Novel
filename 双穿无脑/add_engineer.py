# -*- coding: utf-8 -*-
# Adds 机械工程师 identity throughout 正文1-20章.txt
# Edits applied bottom-to-top to avoid index shifting

path = r'c:\Users\xiaol\Desktop\小说\双穿无脑\正文1-20章.txt'

with open(path, encoding='utf-8-sig', newline='') as f:
    lines = f.readlines()

print(f"Loaded {len(lines)} lines")

# Sanity checks
assert '\u4f20\u5a92\u516c\u53f8' in lines[12], f"L13 check failed: {lines[12][:40]}"
assert '\u51b6\u70bc\u6280\u672f\u6781\u5176\u843d\u540e' in lines[1276], f"L1277 check failed: {lines[1276][:40]}"
assert '\u5927\u5b66\u6bd5\u4e1a\u53c2\u52a0\u5de5\u4f5c\u4ee5\u6765' in lines[1601], f"L1602 check failed: {lines[1601][:40]}"
assert 'PPT' in lines[1602], f"L1603 check failed: {lines[1602][:40]}"
assert '\u5c06\u661f' in lines[2246], f"L2247 check failed: {lines[2246][:40]}"
print("All checks passed.")

# ── Edit 1 (highest index first): Insert engineering inner-thought after L2247 (index 2246) ──
engineering_thought = (
    '\u3000\u3000\u5434\u51e1\u8bf4\u8fd9\u8bdd\uff0c\u5e76\u975e\u7a7a\u53e3'
    '\u767d\u7259\u3002\u673a\u68b0\u5de5\u7a0b\u5e08\u51fa\u8eab\u7684\u4ed6'
    '\uff0c\u6df1\u77e5\u5f29\u673a\u7684\u6760\u6746\u7ed3\u6784\u53ef\u4ee5'
    '\u6539\u826f\uff0c\u5f13\u81c2\u6750\u6599\u53ef\u4ee5\u4f18\u5316\uff0c'
    '\u751a\u81f3\u6295\u77f3\u8f66\u7684\u629b\u5c04\u89d2\u5ea6\u4e0e\u627f'
    '\u91cd\u7ed3\u6784\uff0c\u4ed6\u90fd\u80fd\u4e00\u4e00\u63a8\u7b97\u51fa'
    '\u6700\u4f18\u89e3\u3002\u53ea\u8981\u914d\u5408\u5f53\u5730\u7684\u94c1'
    '\u5320\u4e0e\u6750\u6599\uff0c\u5c11\u5219\u4e09\u4e94\u6708\uff0c\u4ed6'
    '\u6709\u628a\u628a\u8fd9\u652f\u6c34\u519b\u7684\u6218\u529b\u63d0\u5347'
    '\u5e7e\u500d\u7684\u628a\u63e1\u3002\r\n'
)
lines.insert(2247, engineering_thought)
print(f"  [Edit 1] Inserted engineering thought after L2247 -> now L2248")

# ── Edit 2: Modify L1603 (index 1602) — PPT → 图纸, task description → engineering ──
old_1602 = lines[1602]
lines[1602] = (
    lines[1602]
    .replace(
        '\u54ea\u4e2a\u0050\u0050\u0054\u6ca1\u505a\u5b8c\u201d',
        '\u54ea\u5f20\u56fe\u7eb8\u6ca1\u753b\u5b8c\u201d'
    )
    .replace(
        '\u4efb\u52a1\u8fdb\u5ea6\u5982\u4f55\u4e86\u201d',
        '\u8bbe\u5907\u6539\u9020\u65b9\u6848\u505a\u51fa\u6765\u6ca1\u6709\u201d'
    )
)
changed = lines[1602] != old_1602
print(f"  [Edit 2] L1603 PPT->图纸 changed={changed}: {lines[1602].strip()[:60]}")

# ── Edit 3: Modify L1602 (index 1601) — add 机械工程专业 background ──
old_1601 = lines[1601]
lines[1601] = lines[1601].replace(
    '\u81ea\u4ece\u5927\u5b66\u6bd5\u4e1a\u53c2\u52a0\u5de5\u4f5c\u4ee5\u6765',
    '\u81ea\u4ece\u673a\u68b0\u5de5\u7a0b\u4e13\u4e1a\u6bd5\u4e1a\u3001\u8fdb'
    '\u5165\u90a3\u5bb6\u673a\u68b0\u8bbe\u5907\u516c\u53f8\u5de5\u4f5c\u4ee5\u6765'
)
changed = lines[1601] != old_1601
print(f"  [Edit 3] L1602 work background changed={changed}: {lines[1601].strip()[:60]}")

# ── Edit 4: Insert engineering analysis after L1277 (index 1276) ──
eng_analysis = (
    '\u3000\u3000\u4f5c\u4e3a\u673a\u68b0\u5de5\u7a0b\u5e08\u51fa\u8eab\uff0c'
    '\u5434\u51e1\u4e00\u773c\u4fbf\u770b\u51fa\u4e86\u95ee\u9898\u6240\u5728'
    '\u2014\u2014\u8fd9\u91cc\u6839\u672c\u6ca1\u6709\u9ad8\u7089\uff0c\u5168'
    '\u9760\u4eba\u529b\u9f13\u98ce\u7ad6\u7089\uff0c\u7089\u6e29\u8fdc\u8fbe'
    '\u4e0d\u5230\u70bc\u94a2\u6240\u9700\u7684\u6e29\u5ea6\uff0c\u66f4\u522b'
    '\u63d0\u6e17\u70bc\u6dac\u706b\u8fd9\u7c7b\u5de5\u827a\u4e86\u3002\u82e5'
    '\u6709\u73b0\u4ee3\u9ad8\u7089\u70bc\u94a2\u6280\u672f\uff0c\u8fd9\u91cc'
    '\u7684\u5175\u5668\u5a01\u529b\u52fe\u808d\u4e0a\u4e00\u4e2a\u6570\u91cf'
    '\u7ea7\u8f7b\u800c\u6613\u4e3e\u3002\r\n'
)
lines.insert(1277, eng_analysis)
print(f"  [Edit 4] Inserted metallurgy analysis after L1277")

# ── Edit 5 (lowest index): Modify L13 (index 12) — 传媒公司 → 机械工程背景 ──
old_12 = lines[12]
lines[12] = lines[12].replace(
    '\u6bd5\u4e1a\u4e24\u5e74\uff0c\u5728\u8fd9\u4e2a\u7834\u4f20\u5a92\u516c\u53f8',
    '\u673a\u68b0\u5de5\u7a0b\u4e13\u4e1a\u6bd5\u4e1a\u4e24\u5e74\uff0c\u5728'
    '\u8fd9\u5bb6\u7834\u673a\u68b0\u8bbe\u5907\u516c\u53f8'
)
changed = lines[12] != old_12
print(f"  [Edit 5] L13 profession changed={changed}: {lines[12].strip()[:60]}")

with open(path, 'w', encoding='utf-8-sig', newline='') as f:
    f.writelines(lines)

print(f"\nDone. Total lines: {len(lines)}")

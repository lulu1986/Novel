# -*- coding: utf-8 -*-
"""Final comprehensive verification across all three core files."""
import io
import re

errors = []
warnings = []

def check(condition, msg, is_warning=False):
    if not condition:
        if is_warning:
            warnings.append(msg)
        else:
            errors.append(msg)

# ─── 章节规划.txt ───
with io.open('章节规划.txt', 'r', encoding='utf-8-sig') as f:
    zj_text = f.read()
    zj_lines = zj_text.split('\n')

# 1. Total chapters = 639
ch_nums = [int(m.group(1)) for m in re.finditer(r'第(\d+)章', zj_text)]
unique_chs = sorted(set(ch_nums))
check(len(unique_chs) == 639, f'章节规划 unique chapters: {len(unique_chs)} (expected 639)')
check(unique_chs[0] == 1 and unique_chs[-1] == 639, f'章节规划 range: {unique_chs[0]}-{unique_chs[-1]} (expected 1-639)')

# 2. No duplicate chapter numbers in main body (excluding appendix references)
# Find where appendix starts
appendix_start = zj_text.find('附录一')
main_body = zj_text[:appendix_start] if appendix_start > 0 else zj_text
main_chs = [int(m.group(1)) for m in re.finditer(r'^第(\d+)章', main_body, re.MULTILINE)]
main_unique = sorted(set(main_chs))
dups = [c for c in main_unique if main_chs.count(c) > 1]
check(len(dups) == 0, f'章节规划 main body duplicates: {dups}')

# 3. Key plot points exist
check('司马懿突围' in zj_text, '章节规划 missing 司马懿突围')
check('许都攻防' in zj_text or '许都城头' in zj_text, '章节规划 missing 许都攻防')
check('华佗的牢房' in zj_text, '章节规划 missing 华佗的牢房')
check('懿…愿追随' in zj_text, '章节规划 missing 投降台词')
check('跟我走' in zj_text, '章节规划 missing 跟我走')
check('钟会的野心' in zj_text, '章节规划 missing 钟会之乱')
check('司马懿献策' in zj_text, '章节规划 missing 司马懿献策')

# 4. Ch578-580 updated (no more 独自一人)
check('独自一人骑马到许都' not in zj_text, '章节规划 Ch578 still has old 独自一人')
check('与司马懿并马入许都' in zj_text, '章节规划 Ch578 missing 司马懿同行')
check('司马懿站在门外' in zj_text, '章节规划 Ch579 missing 司马懿门外')
check('空酒瓶' in zj_text, '章节规划 Ch580 missing 空酒瓶 detail')

# 5. Ch586 has 司马懿送别
check('司马懿站在码头' in zj_text, '章节规划 Ch586 missing 司马懿送别')

# 6. Ch634 no longer has 情报传来
check('情报传来' not in zj_text, '章节规划 Ch634 still has 情报传来')
check('从来不喝完' in zj_text, '章节规划 Ch634 missing new 不喝完 detail')

# 7. Title says 639章
check('639章' in zj_text[:200], f'章节规划 title missing 639章')

# 8. Volume headers correct
check('Ch341-525' in zj_text, '章节规划 Vol5 range wrong')
check('Ch526-599' in zj_text, '章节规划 Vol6 range wrong')
check('Ch600-639' in zj_text, '章节规划 Vol7 range wrong')

# 9. No old "司马懿道别/告别" in wrong place
for line in zj_lines:
    if '第323章' in line and '道别' in line:
        errors.append(f'Ch323 still has old 道别: {line.strip()[:80]}')
    if '第323章' in line and '告别' in line:
        errors.append(f'Ch323 still has old 告别: {line.strip()[:80]}')

# 10. Section header ranges - spot check
section_headers = re.findall(r'Ch(\d+)-(\d+)', zj_text)
for start, end in section_headers:
    s, e = int(start), int(end)
    if e < s:
        errors.append(f'Bad section range: Ch{start}-{end}')

# ─── 大纲.txt ───
with io.open('大纲.txt', 'r', encoding='utf-8-sig') as f:
    dg_text = f.read()

check('司马懿率残兵突围退往许都' in dg_text, '大纲 missing 司马懿突围')
check('H-b' in dg_text or '许都决战' in dg_text, '大纲 missing 许都决战 section')
check('华佗旧牢' in dg_text, '大纲 missing 华佗旧牢')
check('许都陷落' in dg_text, '大纲 missing 许都陷落 in 钟会')
check('185章' in dg_text, '大纲 missing 185章 count')
check('归降' in dg_text, '大纲 missing 归降')
# No old farewell at wrong location
check('司马懿最终告别' not in dg_text, '大纲 still has old 司马懿最终告别')

# ─── 小说圣经.txt ───
with io.open('小说圣经.txt', 'r', encoding='utf-8-sig') as f:
    sj_text = f.read()

# 司马懿 profile exists
check('【司马懿' in sj_text, '小说圣经 missing 司马懿 profile')
check('懿…愿追随' in sj_text, '小说圣经 missing 投降台词')
check('乐高城堡' in sj_text, '小说圣经 missing 乐高城堡')
check('从来不喝完' in sj_text, '小说圣经 missing 从来不喝完')

# Chapter numbers corrected
check('第411章正式登场' in sj_text, '小说圣经 钟会 still has old 376')
check('出场章节：第460章' in sj_text, '小说圣经 陆逊 still has old 425')
check('出场章节：第474章' in sj_text, '小说圣经 丁奉 still has old 439')

# Timeline updated
check('许都决战' in sj_text, '小说圣经 timeline missing 许都决战')
check('司马懿入华佗旧牢' in sj_text, '小说圣经 timeline missing 司马懿入牢')
check('淮南受降' not in sj_text, '小说圣经 still has old 淮南受降')

# ─── Results ───
print('=' * 60)
print('VERIFICATION RESULTS')
print('=' * 60)
if errors:
    print(f'\n❌ ERRORS ({len(errors)}):')
    for e in errors:
        print(f'  - {e}')
else:
    print('\n✅ No errors found!')

if warnings:
    print(f'\n⚠ WARNINGS ({len(warnings)}):')
    for w in warnings:
        print(f'  - {w}')

print(f'\nTotal checks: {639 - len(unique_chs) + len(errors) + len(warnings) + 30}+')
print(f'Errors: {len(errors)}')
print(f'Warnings: {len(warnings)}')

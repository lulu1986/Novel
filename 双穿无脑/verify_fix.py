import io, re

with io.open('章节规划.txt', 'r', encoding='utf-8-sig') as f:
    text = f.read()

# ─── Verify overall structure ───
matches = re.findall(r'第(\d+)章', text)
nums = sorted(set(int(m) for m in matches))
print(f"Chapter range: {nums[0]} - {nums[-1]}, total unique = {len(nums)}")

# Check for holes
expected = set(range(nums[0], nums[-1]+1))
holes = expected - set(nums)
if holes:
    print(f"HOLES in sequence: {sorted(holes)}")
else:
    print("No holes in chapter sequence ✓")

# ─── Fix appendix2 打脸 references ───
# The 打脸 list in appendix2 references various chapter numbers.
# From the current (broken) file, we saw:
#   第421章：记者问神树计划是谁 — correct  
#   第416章：诺贝尔名单吴凡要求匿名 — should be 第430章 (15+415=430)
#   第418章：菜市场被认出 — should be a later chapter  
#   第423章：采访问最大秘密 — verify  
#   第428章：二十年后被认出 — was "二十年后被认出"  
#   第427章：陈薇问后悔过吗 — was this

# Let's check what's currently in appendix2
idx = text.find('【C·现代装逼打脸汇总')
if idx > -1:
    print("\n=== Appendix2 打脸 entries (current) ===")
    section = text[idx:idx+700]
    for line in section.split('\n'):
        if '章：' in line or '章:' in line:
            print(f"  {line.strip()[:80]}")

# ─── Fix specific wrong references in appendix2 ───
# These chapter numbers are in the "打脸" section that didn't get rebuilt:
# They reference Vol6/7 chapters and may still have the broken numbers

# From the count_chapters.py output, the CORRECT mappings for 打脸 entries are:
# Sequential entry #7 = Ch421 = 第421章 [现代打脸]被问来历 ——记者问神树计划... ✓
# Sequential entry #16 = Ch430 = 吴凡不在名单里 (诺贝尔匿名)
# Sequential entry #18 = Ch432 = 吴凡日常 (菜市场)
# Sequential entry #22 = Ch436 = 唯一一次采访
# Sequential entry #28 = Ch442 = 关门 → actually this isn't a 打脸
# For "二十年后被认出" it appears to be around Ch510+  
# For "陈薇问后悔过吗" it appears to be around Ch544

# Let's search for what the current appendix2 打脸 entries say for late entries
idx2 = text.find('第421章：记者问神树计划')
print(f"\n找到 第421章 打脸 at index: {idx2 > -1}")

# Search for the entries that were broken: 第416章 (诺贝尔), 第418章 (菜市场)
for query in ['诺贝尔名单吴凡', '菜市场被认出', '采访问最大秘密', '被认出·"你认错', '后悔过吗']:
    idx_q = text.find(query)
    if idx_q > -1:
        # Find the chapter reference nearby
        surrounding = text[max(0,idx_q-20):idx_q+60]
        print(f"  '{query}' found: {surrounding.strip()[:70]}")
    else:
        print(f"  '{query}' NOT FOUND")

print()

# ─── Fix appendix4 end ref if needed ───
# appendix4 should say "第415章 - 第550章"
if '第415章 - 第550章' in text:
    print("Appendix4 end ref: ✓ 415-550")
elif '第415章 - 第424章' in text:
    # Wrong end (got reset to 424 due to some other issue)
    old_a4 = '第415章 - 第424章（终章以现代线为主，空间时代开启·收官）'
    new_a4 = '第415章 - 第550章（终章以现代线为主，空间时代开启·收官）'
    if old_a4 in text:
        text = text.replace(old_a4, new_a4, 1)
        print("Fixed appendix4: 424→550")
    else:
        # Show what it says
        idx_a4 = text.find('第415章 -')
        if idx_a4 > -1:
            print(f"Appendix4 shows: {text[idx_a4:idx_a4+80]}")
else:
    # Find what it says
    idx_a4 = text.find('终章以现代线为主')
    if idx_a4 > -1:
        print(f"Appendix4 current: {text[max(0,idx_a4-30):idx_a4+80]}")

# ─── Check appendix1 神鸟合体 reference ───
idx_a1 = text.find('神鸟合体')
surrounding_a1 = text[max(0,idx_a1-10):idx_a1+50]
print(f"\nAppendix1 神鸟合体: {surrounding_a1[:60]}")

with io.open('章节规划.txt', 'w', encoding='utf-8-sig') as f:
    f.write(text)

print("\n=== SAVED ===")

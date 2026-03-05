import io, re

filepath = r'c:\Users\xiaol\Desktop\小说\双穿无脑\章节规划.txt'
with io.open(filepath, 'r', encoding='utf-8-sig') as f:
    text = f.read()

# ─────────────────────────────────────────────────────────────────
# STEP A: Remove duplicate Vol6 chapters 415-428 from the start of Vol6
# These duplicate what Vol5 Ch404-414 already covers.
# Ch429 "扩大 ——1立方分米·维持10秒" is the first unique Vol6 chapter.
# ─────────────────────────────────────────────────────────────────

old_block = '''第415章  回到现代              ——⚡回来·别墅·陈薇在等·"你去哪了"·"处理一些事"
第416章  三件残件正式合体      ——独自一人·仪式感满满·三件残件与铜瓶合在一起

第417章  ⚡终极绿框激活        ——⚡绿框扩至仓库大小·时空通道稳定·12小时冷却彻底消失
第418章  能力测试              ——随时开·稳定·甚至可以扩大通道让多人通过
第419章  他决定不说全           ——吴凡决定：只把"绿光现象数据"提供给国家·不暴露全部

第420章  联系周教授            ——拨通周教授电话：我有东西给你看
第421章  保密见面              ——⚡周教授带团队秘密接待·第一次看到绿框时全场无声

第422章  量子物理团队震惊       ——"这违反了所有已知物理定律"
第423章  逆向工程起点          ——铜瓶材料检测+神鸟数据+古蜀文字数学结构·全部提供给团队
第424章  古蜀文字的秘密        ——⚡古蜀文字中隐藏的数学结构与量子物理方程高度吻合

第425章  推演空间折叠方程       ——数学结构对应·推演出不完整的空间折叠方程
第426章  国家项目              ——⚡国家最高级别保密项目立项："神树计划"
第427章  吴凡参与              ——吴凡拒绝官职·但答应做顾问

第428章  第一个小虫洞          ——⚡实验室成功制造0.1立方厘米稳定虫洞·持续3秒
第429章  扩大                  ——1立方分米·维持10秒'''

new_block = '''第415章  扩大                  ——1立方分米·维持10秒'''

if old_block in text:
    text = text.replace(old_block, new_block, 1)
    print("STEPA done: removed 14 duplicate chapters (old 415-428), Ch429 is now Ch415")
else:
    print("STEPA FAILED: block not found — checking lines around Vol6 start...")
    idx = text.find('第415章  回到现代')
    print(repr(text[idx:idx+500]))

# ─────────────────────────────────────────────────────────────────
# STEP B: Renumber old Ch430-564 → new Ch416-550 (shift = -14)
# Process in DESCENDING order to avoid double-hits
# ─────────────────────────────────────────────────────────────────
matches = re.findall(r'第(\d+)章', text)
nums = sorted(set([int(m) for m in matches]))
current_max = max(nums)
print(f"Current chapter range after STEPA: {min(nums)} - {current_max}")

for old_num in range(current_max, 429, -1):  # descending from max down to 430
    new_num = old_num - 14
    old_str = f'第{old_num}章'
    new_str = f'第{new_num}章'
    if old_str in text:
        text = text.replace(old_str, new_str)

print(f"STEPB done: renumbered old Ch430-{current_max} by -14")

# Verify
matches2 = re.findall(r'第(\d+)章', text)
nums2 = sorted(set([int(m) for m in matches2]))
print(f"New chapter range: {min(nums2)} - {max(nums2)}")

# ─────────────────────────────────────────────────────────────────
# STEP C: Update volume headers
# Vol6: was "第415-524章" → "第415-510章"  (524-14=510)
# Vol7: was "第525-564章" → "第511-550章"  (525-14=511, 564-14=550)
# ─────────────────────────────────────────────────────────────────

old_v6h = '第六卷·空间时代·功成身退（第415-524章）· 约22万字'
new_v6h = '第六卷·空间时代·功成身退（第415-510章）· 约22万字'
if old_v6h in text:
    text = text.replace(old_v6h, new_v6h, 1)
    print("STEPC1 done: Vol6 header → 415-510")
else:
    print(f"STEPC1 WARN: vol6 header not found")

old_v7h = '第七卷·收官篇（第525-564章）· 约8万字'
new_v7h = '第七卷·收官篇（第511-550章）· 约8万字'
if old_v7h in text:
    text = text.replace(old_v7h, new_v7h, 1)
    print("STEPC2 done: Vol7 header → 511-550")
else:
    v7_pattern = re.search(r'第七卷·收官篇（第\d+-\d+章）', text)
    if v7_pattern:
        print(f"STEPC2 WARN: vol7 header is now: {v7_pattern.group(0)}")
    else:
        print("STEPC2 WARN: vol7 header not found at all")

# ─────────────────────────────────────────────────────────────────
# STEP D: Fix appendix references
# ─────────────────────────────────────────────────────────────────

if '第406章' in text:
    print("STEPD1: appendix1 神鸟合体 ref Ch406 — not in shifted range, untouched ✓")

old_a4 = '第409章 第410章 第415章 - 第564章（终章以现代线为主，空间时代开启·收官）'
new_a4 = '第409章 第410章 第415章 - 第550章（终章以现代线为主，空间时代开启·收官）'
if old_a4 in text:
    text = text.replace(old_a4, new_a4, 1)
    print("STEPD2 done: appendix4 end ref 564→550")
else:
    print("STEPD2 WARN: appendix4 pattern not found")
    if '第550章' in text:
        print("  564 was already shifted to 550 by step B — OK")

check_entries = [
    ('第435章：', '第421章：'),
    ('第444章：', '第430章：'),
    ('第446章：', '第432章：'),
    ('第451章：', '第437章：'),
    ('第540章：', '第526章：'),
    ('第553章：', '第539章：'),
]
print("\nSTEPD3 - appendix2 打脸 entry check:")
for (old_ref, expected_new) in check_entries:
    if expected_new in text:
        print(f"  OK: {old_ref} → {expected_new}")
    else:
        print(f"  WARN: {expected_new} not found (old was {old_ref})")

with io.open(filepath, 'w', encoding='utf-8-sig') as f:
    f.write(text)

print("\n=== SAVED ===")

# ─────────────────────────────────────────────────────────────────
# STEP A: Remove duplicate Vol6 chapters 415-427 from the start of Vol6
# These duplicate what Vol5 Ch404-414 already covers.
# Keep from Ch428 onwards (which becomes the new Ch415)
# ─────────────────────────────────────────────────────────────────
old_vol6_dup = '''第415章  回到现代              ——⚡回来·别墅·陈薇在等·"你去哪了"·"处理一些事"
第416章  三件残件正式合体      ——独自一人·仪式感满满·三件残件与铜瓶合在一起

第417章  ⚡终极绿框激活        ——⚡绿框扩至仓库大小·时空通道稳定·12小时冷却彻底消失
第418章  能力测试              ——随时开·稳定·甚至可以扩大通道让多人通过
第419章  他决定不说全           ——吴凡决定：只把"绿光现象数据"提供给国家·不暴露全部

第420章  联系周教授            ——拨通周教授电话：我有东西给你看
第421章  保密见面              ——⚡周教授带团队秘密接待·第一次看到绿框时全场无声

第422章  量子物理团队震惊       ——"这违反了所有已知物理定律"
第423章  逆向工程起点          ——铜瓶材料检测+神鸟数据+古蜀文字数学结构·全部提供给团队
第424章  古蜀文字的秘密        ——⚡古蜀文字中隐藏的数学结构与量子物理方程高度吻合

第425章  推演空间折叠方程       ——数学结构对应·推演出不完整的空间折叠方程
第426章  国家项目              ——⚡国家最高级别保密项目立项："神树计划"
第427章  吴凡参与              ——吴凡拒绝官职·但答应做顾问

第428章  第一个小虫洞'''

new_vol6_start = '''第415章  第一个小虫洞'''

assert old_vol6_dup in text, "STEPA anchor not found"
text = text.replace(old_vol6_dup, new_vol6_start, 1)
print("STEPA done: removed duplicate Vol6 Ch415-427")

# ─────────────────────────────────────────────────────────────────
# STEP B: Renumber Ch428-564 → Ch415-551 (shift = -13)
# These are all the remaining Vol6+Vol7 chapters
# Process in reverse to avoid double hits
# ─────────────────────────────────────────────────────────────────
# First, verify what the current last chapter is
import re
matches = re.findall(r'第(\d+)章', text)
nums = [int(m) for m in matches]
print(f"Chapter range in file: {min(nums)} - {max(nums)}")

def renumber_range(txt, start, end, shift):
    for old_num in range(end, start - 1, -1):
        new_num = old_num + shift
        old_str = f'第{old_num}章'
        new_str = f'第{new_num}章'
        txt = txt.replace(old_str, new_str)
    return txt

# Find the actual max chapter number
max_ch = max(nums)
text = renumber_range(text, 429, max_ch, -13)
print(f"STEPB done: renumbered Ch429-{max_ch} by -13")

# ─────────────────────────────────────────────────────────────────
# STEP C: Update Vol6 header range (415-524 → 415-511)
# and Vol7 header range (525-564 → 512-551)
# (need to check actual new last chapter first)
# ─────────────────────────────────────────────────────────────────
matches2 = re.findall(r'第(\d+)章', text)
nums2 = sorted(set([int(m) for m in matches2]))
print(f"New chapter range: {min(nums2)} - {max(nums2)}")

# Find the Vol7 start
vol7_match = re.search(r'第七卷·收官篇（第(\d+)-(\d+)章）', text)
if vol7_match:
    print(f"Vol7 header: {vol7_match.group(0)}")

# Fix Vol6 end number and Vol7 range in headers
# Vol6 was 415-524, now 415 to (524-13)=511
old_v6h = '第六卷·空间时代·功成身退（第415-524章）· 约22万字'
new_v6h = '第六卷·空间时代·功成身退（第415-511章）· 约22万字'
text = text.replace(old_v6h, new_v6h, 1)
print("STEPC1 done: vol6 header updated")

# Vol7 was 525-564, now (525-13)-(564-13) = 512-551
old_v7h = '第七卷·收官篇（第525-564章）· 约8万字'
new_v7h = '第七卷·收官篇（第512-551章）· 约8万字'
if old_v7h in text:
    text = text.replace(old_v7h, new_v7h, 1)
    print("STEPC2 done: vol7 header updated")
else:
    # check what it looks like now
    v7 = re.search(r'第七卷[^（]*（[^）]+）', text)
    if v7: print(f"STEPC2 WARN current vol7 header: {v7.group(0)}")

# ─────────────────────────────────────────────────────────────────
# STEP D: Fix appendix references that got double-shifted
# appendix 1: 神鸟合体 chapter
# appendix 2: 打脸汇总  
# appendix 3: characters
# appendix 4: modern line range
# ─────────────────────────────────────────────────────────────────

# appendix1 - 神鸟合体 was at Ch406 (set in previous script), 
# but renumber step shifted it: 406 was not in range 429+, so it stays at 406. 
# Wait - 406 < 429 so it was NOT renumbered. Check:
if '第406章' in text:
    print("STEPD1: 神鸟合体 ref still at 406 - correct")

# appendix4 - was set to 第415章 - 第564章, now should be 415-551
old_a4 = '第409章 第410章 第415章 - 第564章（终章以现代线为主，空间时代开启·收官）'
new_a4 = '第409章 第410章 第415章 - 第551章（终章以现代线为主，空间时代开启·收官）'
if old_a4 in text:
    text = text.replace(old_a4, new_a4, 1)
    print("STEPD2 done: appendix4 updated")
else:
    print("STEPD2 WARN - appendix4 pattern not found")

# appendix2 打脸 - check current state of the ones that were correct
a2_checks = ['第435章：', '第444章：', '第446章：', '第451章：', '第540章：', '第553章：']
for c in a2_checks:
    if c in text:
        print(f"App2 OK: {c}")
    else:
        # find what it got shifted to
        num = int(c[1:4])
        for delta in range(-20, 5):
            probe = f'第{num+delta}章：'
            if probe in text:
                print(f"App2 SHIFTED: {c} → {probe}")
                break

with io.open(filepath, 'w', encoding='utf-8-sig') as f:
    f.write(text)

print("\n=== ALL DONE ===")

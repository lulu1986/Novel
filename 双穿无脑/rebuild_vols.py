import io, re

with io.open('章节规划.txt', 'r', encoding='utf-8-sig') as f:
    content = f.read()

lines = content.split('\n')

# The Vol6 content starts at line 685 (index 684) and Vol7 ends at line 849 (index 848)
# Total chapter entries in this block = 136
# They should be numbered 415 to 550 sequentially

# Strategy: rebuild the block with correct sequential numbering
# Lines 0-683: keep as is (everything before Vol6)
# Lines 684-848: rebuild with sequential chapter numbers  
# Lines 849+: keep as is (appendix sections)

before = lines[:684]  # lines 1-684 (0-indexed: 0-683)
after = lines[849:]   # lines 850+ (appendix)

# The middle section: lines 685-849 (0-indexed: 684-848)
middle_lines = lines[684:849]

# Rebuild: assign sequential chapter numbers to each chapter heading
new_middle = []
chapter_counter = 415  # Start from 415

vol7_started = False

for line in middle_lines:
    # Check if this is a chapter heading line
    m = re.match(r'^(第)\d+(章)(.*)', line)
    if m:
        # Assign next sequential number
        new_line = f'第{chapter_counter}章{m.group(3)}'
        new_middle.append(new_line)
        chapter_counter += 1
    else:
        # Check if this is the Vol7 header separator - should start at Ch511
        if '第七卷' in line and not vol7_started:
            # At this point, chapter_counter should be 511 (96 Vol6 chapters = 415+96=511)
            # Verify:
            print(f"Reached Vol7 header. Next chapter will be: {chapter_counter}")
            vol7_started = True
        new_middle.append(line)

print(f"Final chapter counter after Vol7: {chapter_counter}")
print(f"Expected final: 551 (last is 550)")

# Rebuild content
new_content = '\n'.join(before + new_middle + after)

# Fix Vol7 header if the chapter range changed
# The header says "第511-550章" - check what the actual last chapter is
last_ch = chapter_counter - 1
print(f"Actual last chapter: {last_ch}")

# Also update the appendix2 打脸 references for the chapters that were in Vol6/7
# These references use chapter numbers that were broken by the global replace
# The relevant打脸 entries in Ch421+ that need to reference the correct new numbers:
# #7 = entry at position 421 (Ch421 in new numbering = 7th chapter in Vol6, i.e., 415+6=421)
# These entries appear in appendix2's 打脸 汇总

# The 打脸 汇总 in appendix2 refers to chapter numbers in Vol6
# After reconstruction they should be correct since we're just renumbering
# Let's check the appendix2 entries
# From appendix2 we saw:
#   第421章：记者问神树计划是谁 —— in new numbering, 第421章 = 7th chapter of Vol6
#   第416章：诺贝尔名单吴凡要求匿名 —— this was overwritten; let's verify in new content

with io.open('章节规划.txt', 'w', encoding='utf-8-sig') as f:
    f.write(new_content)

print("\n=== SAVED ===")
print(f"Vol6: Ch415-{415+95} = 96 chapters")
print(f"Vol7: Ch511-{last_ch} = {last_ch-510} chapters")
print(f"Total: {last_ch-414} chapters in Vol6+7")

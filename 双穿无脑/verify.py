import io, re

# Check 章节规划
with io.open(r'c:\Users\xiaol\Desktop\小说\双穿无脑\章节规划.txt','r',encoding='utf-8-sig') as f:
    t = f.read()
matches = re.findall(r'^第(\d+)章', t, re.MULTILINE)
nums = sorted(set(int(m) for m in matches))
print(f'章节规划: {len(nums)} unique chapters, range {nums[0]}-{nums[-1]}')
gaps = set(range(1, nums[-1]+1)) - set(nums)
if gaps:
    print(f'  Gaps: {sorted(gaps)[:15]}...')
else:
    print('  No gaps')

# Check removals
checks = [
    ('634章 removed', '634章' not in t),
    ('三方势力 removed', '三方势力' not in t),
    ('司马懿品茶·上 removed', '司马懿品茶·上' not in t),
    ('附录五·052-326', '052-326章' in t),
    ('第555章 in 附录一', '第555章' in t),
    ('邓艾 in 附录三', '邓艾' in t and '第343章' in t),
    ('钟会 in 附录三', '钟会' in t and '第344章' in t),
    ('陆逊 in 附录三', '陆逊' in t and '第425章' in t),
    ('丁奉 in 附录三', '丁奉' in t and '第439章' in t),
    ('卷四标题340', '第181-340章' in t),
    ('604章 title', '604章' in t),
]
for label, ok in checks:
    print(f'  {label}: {"✓" if ok else "FAIL!"}')

# Check 大纲
with io.open(r'c:\Users\xiaol\Desktop\小说\双穿无脑\大纲.txt','r',encoding='utf-8-sig') as f:
    d = f.read()
for w in ['邓艾', '钟会', '伐吴', '三件残件', '陆逊']:
    print(f'  大纲·{w}: {"found ✓" if w in d else "MISSING!"}')

# Check 小说圣经
with io.open(r'c:\Users\xiaol\Desktop\小说\双穿无脑\小说圣经.txt','r',encoding='utf-8-sig') as f:
    s = f.read()
for w in ['邓艾', '钟会', '陆逊', '丁奉', '庞统', '三件']:
    print(f'  圣经·{w}: {"found ✓" if w in s else "MISSING!"}')

print('\n=== VERIFICATION COMPLETE ===')

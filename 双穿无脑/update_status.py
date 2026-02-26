import re

with open('写作状态.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# Update word counts
content = re.sub(r'第四十八章\s+\d+\s+已扩充', '第四十八章 2833  重写', content)
content = re.sub(r'第四十九章\s+\d+\s+已扩充', '第四十九章 1150  新写', content)
content = re.sub(r'第五十章\s+\d+\s+新写', '第五十章   1602  新写', content)

# Add events if not present
events = '''第48章：【现】苏妍拿化验报告试探吴凡药材来源，吴凡巧妙敲打。吴凡盘算卖三国古董升级绿框，决定找地下黑市。
第49章：【三】孙尚香夜探吴凡府邸，暗中偷窥，震惊于吴凡凭空取物（拿可乐），彻底误认其为神仙。
第50章：【三】孙尚香清晨登门拜师求学仙法，吴凡以“斋戒三日”忽悠，孙尚香留下玉佩作为拜师礼。'''

if '第48章：【现】苏妍拿化验报告' not in content:
    content = content.replace('第28章：【三】吴凡街头救下被恶霸欺辱的步练师，甘宁出手，吴凡收下步练师的画。', '第28章：【三】吴凡街头救下被恶霸欺辱的步练师，甘宁出手，吴凡收下步练师的画。\n' + events)

with open('写作状态.txt', 'w', encoding='utf-8') as f:
    f.write(content)
print('Updated 写作状态.txt')

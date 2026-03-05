# -*- coding: utf-8 -*-
import io

with io.open('小说圣经.txt', 'r', encoding='utf-8-sig') as f:
    text = f.read()

# 1. Add 司马懿 character profile before 邓艾
sima_profile = """
【司马懿（第一卷起·贯穿全书）】
出场章节：第052章（情报中首次出现），第164章（茶局·首次正面见面）
身份：曹魏太尉 → 许都最后守将 → 归降后成为吴凡幕僚
性格：深沉多谋，隐忍力极强，全书最出色的对手。十年斗法不曾真正落败，
  直到洛阳城破率残兵突围退往许都。许都围城两月仍不降——
  被关进华佗旧牢后亲眼见到绿框取物，才知吴凡来自一千八百年后。
  归降后以幕僚身份参与军议，首战献策灭吴三路合围。
口头特征：极少说废话。关键台词——"此生…无缘再争锋了"、"懿…愿追随"
标志物：乐高城堡（吴凡所赠·拼了三天·一直放在书桌上）、二锅头（从来不喝完）
结局：吴凡离开三国后独坐书房，乐高城堡还在，二锅头永远只剩半瓶。
  一千八百年后·司马懿家族墓出土：精钢铠甲·烈酒空瓶·积木城堡残件。

---
"""

old_deng = '【邓艾（第五卷登场）】'
assert old_deng in text, 'ERROR: 邓艾 not found'
text = text.replace(old_deng, sima_profile.lstrip('\n') + '\n' + old_deng, 1)
print('1. Added 司马懿 profile')

# 2. Fix 钟会 chapter number: 第376章 -> 第411章
old_zhong = '第344章（密信提及），第376章正式登场'
new_zhong = '第344章（密信提及），第411章正式登场'
assert old_zhong in text, 'ERROR: 钟会 chapter not found'
text = text.replace(old_zhong, new_zhong, 1)
print('2. Fixed 钟会 376->411')

# 3. Fix 陆逊 chapter number: 第425章 -> 第460章
old_lu = '出场章节：第425章'
new_lu = '出场章节：第460章'
assert old_lu in text, 'ERROR: 陆逊 chapter not found'
text = text.replace(old_lu, new_lu, 1)
print('3. Fixed 陆逊 425->460')

# 4. Fix 丁奉 chapter number: 第439章 -> 第474章
old_ding = '出场章节：第439章'
new_ding = '出场章节：第474章'
assert old_ding in text, 'ERROR: 丁奉 chapter not found'
text = text.replace(old_ding, new_ding, 1)
print('4. Fixed 丁奉 439->474')

with io.open('小说圣经.txt', 'w', encoding='utf-8-sig') as f:
    f.write(text)

print('\nAll 4 changes done successfully.')

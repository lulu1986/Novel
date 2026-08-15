# -*- coding: utf-8 -*-
from pathlib import Path

p = Path(r"C:\Users\xiaol\Desktop\小说\高武水浒\正文.txt")
t = p.read_text(encoding="utf-8")

old_loot = '''【拾取目标：晁盖（梁山泊主·托塔天王）】

【另得】

— 武力精华 +1.0

— 气运碎片 ×1

— 拳脚沉劲残识折算：《中品拳脚》经验 +25

【可择一项（仅可吸纳 1 本；未选消散）】

— 《梁山聚义要略》（中品·阅历轨）：立寨聚义、分账压场、拢人心

— 《托塔沉劲》（中品·武技轨·封存）：沉肩坠肘之力；需《中品拳脚》圆满且武力≥90.0 解封

【注：此后每尸仅择一项技能。武力加点、气运碎片不占技能名额。】

萧烈心里一沉。

托塔沉劲是真力气，可他眼下更缺的，是怎么把一群好汉拢在一处、把厅上的事压住。

他选定《梁山聚义要略》。

《托塔沉劲》金光一黯，消散无踪。

一股沉甸甸的见识涌进识海：寨里如何分银粮、如何压场、如何让不服的人一时说不出话——不是刀法，是把人拢住的法子。

他掌心离开胸口，若无其事地帮着把布角再掖紧一分。'''

new_loot = '''【拾取目标：晁盖（梁山泊主·托塔天王）】

【另得】

— 武力精华 +1.0

— 气运碎片 ×1

【可择一项（仅可吸纳 1 本；未选消散）】

— 《托塔沉劲》（异能·镇压）：可镇法术、妖风、邪障；入账即用，无熟练度、不必练级

— 《梁山聚义要略》（中品·阅历轨）：立寨聚义、分账压场、拢人心

【注：此后每尸仅择一项技能。武力加点、气运碎片不占技能名额。《托塔沉劲》不占武技练级槽。】

萧烈心里一动。

他晓得这绰号怎么来的——传说晁盖独自去青石坞，托起一座宝塔，镇压同村邪风，这才叫人唤作托塔天王。神话色彩浓，可胆气是真的。

眼下梁山厅上的规矩，他日后再学也不迟。

法术妖风这种东西，往后迟早要碰。

他选定《托塔沉劲》。

《梁山聚义要略》金光一黯，消散无踪。

一股沉甸甸的镇压之意沉进识海，不是刀法拳路，也没有进度条——像把一座塔按进心里，遇见妖风邪障时，能借这股意思把场面压住。

他掌心离开胸口，若无其事地帮着把布角再掖紧一分。'''

if old_loot not in t:
    raise SystemExit('loot block not found')
t = t.replace(old_loot, new_loot, 1)

# Panel replacements for ch93-96: remove 聚义要略阅历, fix fist, add 托塔沉劲
# ch93/94 fist was 95 -> should be 70 (no +25)
# ch95/96 fist was 100 -> should be 75 (70+5 from校尉)

old_panel_extra = '''【阅历轨】

《梁山聚义要略》（中品）

【储备】

《气运碎片》×2（气运栏未开）'''

new_panel_extra = '''【异能】

《托塔沉劲》（镇压·即用）：可镇法术、妖风、邪障；无熟练度

【储备】

《气运碎片》×2（气运栏未开）'''

n = t.count(old_panel_extra)
if n != 4:
    raise SystemExit(f'panel extra count {n}, expected 4')
t = t.replace(old_panel_extra, new_panel_extra)

# fist values
# Only in ch93-96 region - careful not to break earlier
# Replace 精通：95/200 that appear after ch93 - there should be 2 (93,94)
# and 精通：100/200 for 95,96 - but wait, was 100 only from 95+5. ch95 loot also +5 fist.

# Count occurrences of 精通：95/200 and 100/200 in file after chapter 93
idx = t.find('# 第九十三章')
head, body = t[:idx], t[idx:]
c95 = body.count('【中品拳脚】精通：95/200')
c100 = body.count('【中品拳脚】精通：100/200')
print('fist95', c95, 'fist100', c100)
body = body.replace('【中品拳脚】精通：95/200', '【中品拳脚】精通：70/200')
body = body.replace('【中品拳脚】精通：100/200', '【中品拳脚】精通：75/200')
t = head + body

p.write_text(t, encoding='utf-8')
print('正文 ok')

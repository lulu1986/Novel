# -*- coding: utf-8 -*-
import io

with io.open('章节规划.txt', 'r', encoding='utf-8') as f:
    c = f.read()

changes = []

# 1. Ch016/018/018.1 - Gan Ning decides to be sworn brother as equals, leaves after oath
old = (u'第016章  白糖的威力            ——白糖喂甘宁·\u201c神仙的糖\u201d·甘宁彻底拜服\n'
       u'第017章  同学聚会【现】         ——⚡十年同学聚会·前班花问\u201c你做什么工作的\u201d·吴凡掏出金卡·全场哑火\n'
       u'第018章  结拜                  ——⚡正式结拜·甘宁跪天跪地·\u201c大哥在上，受小弟一拜\u201d\n'
       u'第018.1章 甘宁授技              ——甘宁觉得大哥身子骨太弱·开始手把手教骑马和擒拿·\u201c大哥你行不行啊\u201d·吴凡暗想：这东西在现代迟早用得上（骑马+擒拿技能线开启）')
new = (u'第016章  白糖的威力            ——白糖喂甘宁·\u201c神仙的糖\u201d·甘宁从没见过这种人·当场拍板：\u201c你是我见过最奇的人·我要跟你结拜\u201d\n'
       u'第017章  同学聚会【现】         ——⚡十年同学聚会·前班花问\u201c你做什么工作的\u201d·吴凡掏出金卡·全场哑火\n'
       u'第018章  结拜                  ——⚡正式结拜·甘宁跪天跪地·\u201c大哥在上，受小弟一拜\u201d·结拜毕甘宁直言：\u201c我锦帆的兄弟不养闲人·但大哥有事开口·甘宁赴汤蹈火\u201d\n'
       u'第018.1章 甘宁授技              ——甘宁觉得大哥身子骨太弱·当场手把手教骑马和擒拿·\u201c大哥你行不行啊\u201d·吴凡暗想：这东西在现代迟早用得上（骑马+擒拿技能线开启）·结拜次日甘宁带着锦帆兄弟自去·两人各走各路')
if old in c:
    c = c.replace(old, new)
    changes.append('OK ch016-018')
else:
    changes.append('FAIL ch016-018')

# 2. Ch021 - escort to Jianye, mentions Zhou Yu recruiting him
old2 = u'第021章  去建业                ——甘宁驾船·余额接近100万·闲聊中展现甘宁性格'
new2 = u'第021章  去建业                ——甘宁恰好也要去建业·顺路护送·路上提到周都督有意招募锦帆卫·\u201c我也想看看周公瑾是何等人物\u201d·余额接近100万·两兄弟闲聊展现各自性格'
if old2 in c:
    c = c.replace(old2, new2)
    changes.append('OK ch021')
else:
    changes.append('FAIL ch021')

# 3. Ch025 - no bodyguard, Gan Ning just passes by
old3 = u'第025章  盘下铺子              ——选址·租铺面·改造厨房·甘宁当保镖'
new3 = u'第025章  盘下铺子              ——选址·租铺面·改造厨房·吴大柱跑腿·偶遇甘宁路过·甘宁顺手帮忙镇场子赶走几个混混·留下一句\u201c有事喊我\u201d·又走了'
if old3 in c:
    c = c.replace(old3, new3)
    changes.append('OK ch025')
else:
    changes.append('FAIL ch025')

# 4. Ch026 - Zhou Yu reveals Gan Ning is already under his command
old4 = u'第026章  \u25c6周瑜                ——周瑜\u201c路过\u201d进门·坐下观察·眼神在吴凡身上扫了很久'
new4 = u'第026章  \u25c6周瑜                ——周瑜\u201c路过\u201d进门·坐下观察·眼神在吴凡身上扫了很久·临走随口一句：\u201c甘兴霸说他大哥在建业开酒楼·今日一见·果然不凡\u201d·吴凡这才知道甘宁已正式入了周瑜水军'
if old4 in c:
    c = c.replace(old4, new4)
    changes.append('OK ch026')
else:
    changes.append('FAIL ch026')

# 5. Ch058 - each goes to battle separately
old5 = u'第058章  战船出发              ——吴凡随军·甘宁护卫·找后勤位置躲'
new5 = u'第058章  战船出发              ——吴凡随军出征·出发前甘宁来找：\u201c大哥·我在前线·你在后方别乱跑\u201d·两兄弟没多话·各自上阵·甘宁随周瑜主力出战·吴凡找到后勤位置猫着'
if old5 in c:
    c = c.replace(old5, new5)
    changes.append('OK ch058')
else:
    changes.append('FAIL ch058')

# 6. Ch060 - see Jinfan banner from afar, reassured
old6 = u'第060章  \u26a1赤壁                ——\u26a1赤壁大火从远处看·震撼·甘宁在前线·吴凡在后方平静地吃花生'
new6 = u'第060章  \u26a1赤壁                ——\u26a1赤壁大火从远处看·震撼·吴凡在后方平静地嗑花生·远远看到锦帆战旗从火阵里杀出来冲在最前·知道是甘宁·安心继续嗑'
if old6 in c:
    c = c.replace(old6, new6)
    changes.append('OK ch060')
else:
    changes.append('FAIL ch060')

# 7. Ch065-067 - the big dramatic departure arc with new ch065.1
old7 = (u'第065章  离开建业              ——收拾酒馆·步练师跟着走·孙尚香拦在门口\n'
        u'第066章  孙尚香上船            ——\u26a1孙尚香死活要跟·上船第一件事把甘宁推入江中\n'
        u'第067章  向南                  ——船队南下·甘宁掌舵·孙尚香与步练师大眼瞪小眼')
new7 = (u'第065章  离开建业              ——收拾酒馆·步练师跟着走·孙尚香拦在门口·吴凡给甘宁留了一封信：\u201c兄弟我要南下了·你自己决定\u201d\n'
        u'第065.1章 甘宁的决定           ——\u26a1甘宁拿着信去找周瑜辞行·周瑜沉默良久：\u201c你真要走\u201d·甘宁：\u201c大哥去天涯·我在天涯\u201d·周瑜最终放行·\u201c锦帆卫建制保留·去交州算戍边·记着\u201d·甘宁出了大帐·长出一口气\n'
        u'第066章  孙尚香上船            ——\u26a1孙尚香死活要跟堵在码头·甘宁早已带着锦帆三十余弟兄等在船边·孙尚香一上船第一件事就把甘宁推入江中·甘宁笑着爬回来：\u201c这妹子有劲\u201d\n'
        u'第067章  向南                  ——船队南下·甘宁掌舵·孙尚香与步练师大眼瞪小眼·吴凡坐在船头·没说谢·甘宁也没说来了·兄弟之间不用这些')
if old7 in c:
    c = c.replace(old7, new7)
    changes.append('OK ch065-067')
else:
    changes.append('FAIL ch065-067')

with io.open('章节规划.txt', 'w', encoding='utf-8') as f:
    f.write(c)

for ch in changes:
    print(ch)
print('Done.')

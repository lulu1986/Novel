# -*- coding: utf-8 -*-
import io

path = 'c:/Users/xiaol/Desktop/小说/双穿无脑/正文61-80章.txt'
with io.open(path, 'r', encoding='utf-8-sig') as f:
    lines = f.readlines()

# Map: 1-based line number -> new full line content (keep the leading spaces + \n)
replacements = {
    1933: '      "各位老板，各位商界前辈。"\n',
    2112: '      "保安，把这个在这儿大发神经、丢人现眼的东西，给我轰出去！"陈老爷子冷哼一声，连看都没看刘福通一眼。\n',
    2116: '      "陈会长！您听我解释！我……"\n',
    2140: '      "好好好！好一个千年血玉参！"陈老爷子深吸了一口气，原本有些急促的呼吸，在闻到这股药香后，竟顺畅了许多。\n',
    2144: '      "小伙子，我也不跟你转弯抹角。"陈老爷子沉声道，"这样的稀世神物，流落到民间不仅是暴殄天物，更会引起不必要的血雨腥风。你的这些极品药材，我们商会联合几家顶级医疗机构，全包了！"\n',
    2148: '      陈老爷子出面，直接把这东西列为独家战略供应品，谁还敢去强买强卖？那就是纯粹找死了。\n',
    2158: '      "哪怕你有一座山头，老头子我也吞得下！"陈老爷子霸气挥手，"价格，绝对比任何一家资本开的都高！而且，以后在江南地界，只要你不违法乱纪，谁敢在这条药材供应链上动手脚，就是和整个红河商会作对！"\n',
}

changed = []
for lnum, new_line in replacements.items():
    idx = lnum - 1
    old_preview = lines[idx].rstrip()[:50]
    lines[idx] = new_line
    changed.append(f'Line {lnum}: {old_preview}')

for c in changed:
    print('FIXED:', c)

with io.open(path, 'w', encoding='utf-8-sig') as f:
    f.writelines(lines)
print('Done.')

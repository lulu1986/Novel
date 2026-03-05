# -*- coding: utf-8 -*-
import re

def update_status():
    with open('写作状态.txt', 'r', encoding='utf-8-sig') as f:
        text = f.read()

    new_line = "  第79章：【三】大军出海夜航，吴凡开启现代探照灯化身海神震慑全军。遭遇史诗级死亡风暴，吴凡利用现代气压计、风向仪和海图物理破局，硬吃切变角带船队杀出风暴眼。大难不死后，抵达满是极品无主野生香料的海外未垦群岛。\n"
    
    text = re.sub(
        r'(  第78章：.*?最后与甘宁正式出海\n。)',
        r'\1\n' + new_line,
        text,
        flags=re.DOTALL
    )

    new_hook = "【末尾衔接句】\n吴凡嘴角勾起一发不可收拾的狂笑，手指前方那片散发着黄金般芬芳的处子之地：“弟兄们，大难不死必有后福，咱们发大财的地方，到了！”"
    
    text = re.sub(
        r'【末尾衔接句】.*?【下一章规划（草拟参考）】',
        new_hook + '\n\n【下一章规划（草拟参考）】',
        text,
        flags=re.DOTALL
    )

    new_next_plan = "【下一章规划（草拟参考）】\n第080章 狂暴洗劫与收网 ——登陆香料群岛·发现当地处于极度落后的原始部落状态·降维打击收编部落·使用随身携带的现代锯树神器疯狂收割极品香料·满载而归，东吴商路大网正式铺开。"
    
    text = re.sub(
        r'【下一章规划（草拟参考）】.*',
        new_next_plan,
        text,
        flags=re.DOTALL
    )

    with open('写作状态.txt', 'w', encoding='utf-8-sig') as f:
        f.write(text)
    
    print("写作状态.txt updated for Ch 79.")

if __name__ == "__main__":
    update_status()
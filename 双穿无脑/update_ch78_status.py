# -*- coding: utf-8 -*-
import re

def update_status():
    with open('写作状态.txt', 'r', encoding='utf-8-sig') as f:
        text = f.read()

    new_line = "  第78章：【现/三】药材神效超现代野生三倍，回现代变现时老专家瞥见铜瓶照片惊呼与三星堆出土绝密文物同源，埋下超级伏笔。余额暴涨至4.5亿。吴凡大量采购探照灯、高倍望远镜、海图等发电机航海设备。返回三国对印度海船进行降维暴改，最终与甘宁正式出海。\n"
    
    text = re.sub(
        r'(  第77章：.*?第一批极品血玉参等名贵神药幼苗。)',
        r'\1\n' + new_line,
        text,
        flags=re.DOTALL
    )

    new_hook = "【末尾衔接句】\n苍茫大海深不可测，而满载着降维科技装备的吴凡，也将在这场前无古人的大航海风暴中，让全世界的异国蛮夷真正感受什么叫来自东方位面之神的碾压级恐怖！"
    
    text = re.sub(
        r'【末尾衔接句】.*?【下一章规划（草拟参考）】',
        new_hook + '\n\n【下一章规划（草拟参考）】',
        text,
        flags=re.DOTALL
    )

    new_next_plan = "【下一章规划（草拟参考）】\n第079章 海上风暴与科学 ——遭遇深海风暴·吴凡用现代气象知识与设备预判转向·⚡化险为夷·甘宁拜服：\"主公连海神都能算计！\""
    
    text = re.sub(
        r'【下一章规划（草拟参考）】.*',
        new_next_plan,
        text,
        flags=re.DOTALL
    )

    with open('写作状态.txt', 'w', encoding='utf-8-sig') as f:
        f.write(text)
    
    print("写作状态.txt updated for Ch 78.")

if __name__ == "__main__":
    update_status()
# -*- coding: utf-8 -*-
import re

def update_status():
    with open('写作状态.txt', 'r', encoding='utf-8-sig') as f:
        text = f.read()

    new_line = "  第80章：【三/现】登陆香料群岛，用探照灯和高压水枪降维收服土著。掏出数十台现代链锯疯狂洗劫极品野生香料，彻底压爆船只吃水线。满载三十万斤顶级香料返回交州，震慑太守士燮，东吴商业垄断大网正式铺开。回归现代后，陈薇打来电话，国家军方背书的“万界神医药业集团”全通审核！本卷强势收官。\n"
    
    text = re.sub(
        r'(  第79章：.*?抵达满是极品无主野生香料的海外未垦群岛。\n)',
        r'\1\n' + new_line,
        text,
        flags=re.DOTALL
    )

    new_hook = "【末尾衔接句】\n然而，吴凡并不知道的是，随着他明面上的超级集团注册成立，那些原本潜伏在欧美以及日本背后的几只极其庞大且贪婪的千年医药寡头财阀，也瞬间将犹如毒蛇般的目光，死死地盯紧了这块突然冒出来的东方肥肉！"
    
    text = re.sub(
        r'【末尾衔接句】.*?【下一章规划（草拟参考）】',
        new_hook + '\n\n【下一章规划（草拟参考）】',
        text,
        flags=re.DOTALL
    )

    new_next_plan = "【下一章规划（草拟参考）】\n第081章 跨国财阀的凝视与反击(开新卷) ——欧美医药寡头暗中使绊子·企图切断吴凡的新集团供应链·吴凡冷笑：“敢卡我的脖子？那就给你们上一课降维打击。”"
    
    text = re.sub(
        r'【下一章规划（草拟参考）】.*',
        new_next_plan,
        text,
        flags=re.DOTALL
    )

    with open('写作状态.txt', 'w', encoding='utf-8-sig') as f:
        f.write(text)
    
    print("写作状态.txt updated for Ch 80.")

if __name__ == "__main__":
    update_status()
import re

with open('写作状态.txt', 'r', encoding='utf-8-sig') as f:
    text = f.read()

# adding Ch 77 summary
new_summary = """  第76章：【现/三】成功与现代军方签订血玉参须的独家且高价收购协议，获免死金牌。吴凡带基建物资返回交州时，得知海港迎来了第一批海外印度香料商人。
  第77章：【三】吴凡用现代廉价玻璃弹珠痛宰印度商人换取一船极品香料和半箱黄金。以极低价格买下十万亩无污染荒土，利用大白馒头招募过万流民，动用现代电锯快速开荒，最终种下第一批极品血玉参等名贵神药幼苗。"""

text = re.sub(r'  第76章：.*?海外印度香料商人。', new_summary, text, flags=re.DOTALL)

# update end hook
new_hook = "【末尾衔接句】\n吴凡看着脚下那片承载着未来科技与古代灵气的沃土，心中比谁都清楚，当这批沾染了三国天地灵气的神药在这片土地长成，并重返现代都市的那一刻，整个世界的医药格局都将迎来一场史无前例的降维大地震！"
text = re.sub(r'【末尾衔接句】.*?【下一章规划（草拟参考）】', new_hook + '\n\n【下一章规划（草拟参考）】', text, flags=re.DOTALL)

# update next chapter
new_next = "【下一章规划（草拟参考）】\n第078章 董奉的药种 ——通过绿框将董奉精选的药种运至交州·甘宁带人开荒·\"这些草药，未来价值连城\""
text = re.sub(r'【下一章规划（草拟参考）】.*', new_next, text, flags=re.DOTALL)

with open('写作状态.txt', 'w', encoding='utf-8-sig') as f:
    f.write(text)

print("Update 写作状态.txt completed.")

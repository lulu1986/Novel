# -*- coding: utf-8 -*-
import io

def count_chinese_chars(text):
    import re
    return len(re.findall(r'[\u4e00-\u9fff]', text))

with io.open("new_ch88.txt", "r", encoding="utf-8-sig") as f:
    text = f.read()

word_count = count_chinese_chars(text)
print(f"Chinese Word Count: {word_count}")

# Append to main file
with io.open("正文81-100章.txt", "a", encoding="utf-8-sig") as f:
    f.write("\n\n" + text)

# Update status
status_file = "写作状态.txt"
with io.open(status_file, "r", encoding="utf-8-sig") as f:
    status = f.read()

import re
# Update Last Progress
status = re.sub(r'已写到：第八十七章（.*?）', r'已写到：第八十八章（降维震慑！百越蛮族的末日）', status)

# Add word count
new_word_count_line = f"  第88章    {word_count}  已写"
status = re.sub(r'(第87章.*?\n)', r'\1' + new_word_count_line + '\n', status)

# Add event summary
new_event = "  第88章：【三】士燮残党勾结数万百越生番夜袭交州大本营。吴凡携带现代工业级大马力挖掘机凭空降临，用极度狂暴的机械动力和四千瓦探照灯将还处于旧时代冷兵器的古人吓破了胆。数万生番下跪投降，沦为建设现代钢铁雄城的首批廉价劳动力。"
status = re.sub(r'(第87章：【现】.*?准备回三国建立钢铁雄城。)', r'\1\n' + new_event, status, flags=re.DOTALL)

# Update Next Chapter Plan
new_chapter_plan = r"""【末尾衔接句】
      吴凡将极其冰冷的目光投向南方黑暗的丛林，“建城。给我建一座永远不可能被冷兵器攻破的，钢铁雄城！”

【下一章规划（草拟参考）】
  第89章：【三】钢铁雄城奠基！跨越两千年的降维大基建——吴凡将数万百越战俘编入劳改营，利用现代高标号水泥和粗大的钢筋，配以挖掘机和起重设备，开始在大汉最南端疯狂浇筑“混凝土城墙”。前来刺探情报的曹操和孙权的细作，看着那些几天就能凝固成哪怕是用投石车都砸不坏的“灰白色无缝神石”，集体陷入了对深渊降维力量的极度惊恐之中！交州特区正式成型！"""

status = re.sub(r'【末尾衔接句】.*?【下一章规划（草拟参考）】.*?\n  第88章.*?冷兵器时代的神降临了！', new_chapter_plan, status, flags=re.DOTALL)

with io.open(status_file, "w", encoding="utf-8-sig") as f:
    f.write(status)

print("Status updated successfully.")
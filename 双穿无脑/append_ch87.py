# -*- coding: utf-8 -*-
import io

def count_chinese_chars(text):
    import re
    return len(re.findall(r'[\u4e00-\u9fff]', text))

with io.open("new_ch87.txt", "r", encoding="utf-8-sig") as f:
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

# Update Last Progress
import re
status = re.sub(r'已写到：第八十六章（.*?）', r'已写到：第八十七章（现代医药爆火！欧美财阀的低头）', status)
status = re.sub(r'正文文件：正文61-80章.txt', r'正文文件：正文81-100章.txt', status) # Fixing this minor bug

# Add word count
new_word_count_line = f"  第87章    {word_count}  已写"
status = re.sub(r'(第86章.*?\n)', r'\1' + new_word_count_line + '\n', status)

# Add event summary
new_event = "  第87章：【现】万界集团彻底击溃海外医药巨头的学术垄断与断供威胁。吴凡用特武安保镇压局面，向资本狮子大开口狂收数百亿定金。资金自由后，吴凡开启极其疯狂的重工业采购，将几千吨最高标号军工水泥、工业级无人机、太阳能发电阵列群收入系统空间，准备回三国建立钢铁雄城。"
status = re.sub(r'(第86章：【三】.*?彻底被震慑。)', r'\1\n' + new_event, status, flags=re.DOTALL)

# Update Next Chapter Plan
new_chapter_plan = r"""【末尾衔接句】
      吴凡冷笑了一声，身形随着最后一批物资，一同在现代仓库中彻底消失无踪。
      “准备迎接，来自现代基建狂魔的钢铁洪流吧！”

【下一章规划（草拟参考）】
  第88章：【三】降维震慑！百越蛮族的末日——吴凡携带巨量现代军工建材重返交州。此时周边百越生番联合士燮残党企图偷袭交州大本营。吴凡根本不废话，直接祭出两台现代大马力挖掘机和微型工程车破墙而出，配合特种防弹衣和现代强力防暴器械，对还在使用石器和简陋铜器的百越人进行了碾压式的屠杀般震撼！冷兵器时代的神降临了！"""

status = re.sub(r'【末尾衔接句】.*?【下一章规划（草拟参考）】.*?\n', new_chapter_plan + '\n', status, flags=re.DOTALL)

with io.open(status_file, "w", encoding="utf-8-sig") as f:
    f.write(status)

print("Status updated successfully.")

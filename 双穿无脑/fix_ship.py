import os
import io

def fix_ship_continuity():
    file_path = "正文61-80章.txt"
    # Create backup
    import shutil
    shutil.copy2(file_path, file_path.replace(".txt", "_backup_ship.txt"))

    with io.open(file_path, "r", encoding="utf-8-sig") as f:
        content = f.read()

    # Replacement 1: Update Wu Fan's demand to include the ship.
    old_text_1 = """        吴凡指了指盒子：“这一盒十六颗夜明琉璃，换你整整一船香料，外加你船上那
一半的大汉硬通红金。如何？”"""
    
    new_text_1 = """        吴凡指了指盒子：“这一盒十六颗最高品级的夜明琉璃，换你整整一船的香料，外加你这艘巨无霸海船，以及船上一半的大汉硬通红金。如何？至于你们回程？我交州有的是刚淘汰的东吴旧楼船，送你们三艘当交通工具！你们还白赚两大艘呢！”"""

    # Replacement 2: Update the merchant's reaction
    old_text_2 = """        “什么？还要我的黄金？”阿育达斯愣住了，脸上的肥肉一哆嗦。

        对于一个唯利是图的商人，要他的香料可以，要他的黄金简直是割他的肉。"""

    new_text_2 = """        “什么？连我的大帆船和黄金都要？！”阿育达斯愣住了，脸上的肥肉猛地一哆嗦。

        对于一个远洋商人，要他的货物可以，要他的命根子海船和黄金简直是要扒他的皮。"""

    # Replacement 3: Update the merchant leaving scene
    old_text_3 = """        阿育达斯凄厉地尖叫着扑向吴凡，一把死死抱住吴凡的大腿，生怕这位神仙反悔：“换！我们换！整船香料全归您！来人，快！把底舱的那三只黄金重箱抬上来！马上抬上来交给这位大人！”

        半个时辰后。

        阿育达斯像捧着祖宗牌位一样，小心翼翼、诚惶诚恐地捧着那盒装有十六颗现代玻璃弹珠的木盒。他带着极其感恩戴德的表情，一边亲吻着吴凡的靴尖，一边狂喜着扬帆远去。他感觉自己占了东方人天大的便宜，这简直是他一生最伟大的商业奇迹。"""

    new_text_3 = """        阿育达斯凄厉地尖叫着扑向吴凡，一把死死抱住吴凡的大腿，生怕这位神仙反悔：“换！我们统统换！整船香料、连这艘远洋宝船也全归您！来人，快！把底舱的那三只黄金重箱抬上来！马上抬上来交给这位大人！”

        半个时辰后。

        巨大的天竺海帆船被彻底清空了人员，落入了交州水军的掌控中。

        而阿育达斯则像捧着祖宗牌位一样，小心翼翼、诚惶诚恐地捧着那盒装有十六颗现代玻璃弹珠的木盒。他带着极其感恩戴德的表情，一边亲吻着吴凡的靴尖，一边带着自己的印度水手们，滚上了吴凡“大发慈悲”施舍给他的三艘东吴破旧木船，狂喜着连夜扬帆远去。他感觉自己占了东方人天大的便宜，这简直是他一生最伟大的商业奇迹。"""

    # Apply replacements
    updated_content = content.replace(old_text_1, new_text_1)
    updated_content = updated_content.replace(old_text_2, new_text_2)
    updated_content = updated_content.replace(old_text_3, new_text_3)

    if content == updated_content:
        print("Error: No replacements were made. Please check the old text snippets.")
        return

    with io.open(file_path, "w", encoding="utf-8-sig") as f:
        f.write(updated_content)
    
    print("Ship continuity successfully fixed!")

if __name__ == "__main__":
    fix_ship_continuity()

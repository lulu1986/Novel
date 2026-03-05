import os
import io
import re

def fix_ship_continuity():
    file_path = "正文61-80章.txt"

    with io.open(file_path, "r", encoding="utf-8-sig") as f:
        content = f.read()

    # Pattern 1
    p1 = r'这一盒十六颗夜明琉璃，换你整整一船香料，外加你船上那一半的大汉硬通红金。如何？'
    r1 = r'这一盒十六颗极品夜明琉璃，换你整整一船香料，外加你这艘巨型海船，以及船上一半的大汉硬通红金。如何？至于你们回程？我交州有的是刚缴获的旧木船，送你们三艘当交通工具！你们还白赚两大艘呢！'

    # Pattern 2
    p2 = r'“什么？还要我的黄金？”阿育达斯愣住了，脸上的肥肉一哆嗦。[\s\n]+对于一个唯利是图的商人，要他的香料可以，要他的黄金简直是割他的肉。'
    r2 = r'“什么？连我的远洋帆船和黄金都要？！”阿育达斯愣住了，脸上的肥肉猛地一哆嗦。\n\n        对于一个远洋倒爷，要他的香料可以，要他的命根子宝船和黄金简直是要扒他的皮。'

    # Pattern 3
    p3 = r'阿育达斯凄厉地尖叫着扑向吴凡，一把死死抱住吴凡的大腿，生怕这位神仙反悔：“换！我们换！整船香料全归您！来人，快！把底舱的那三只黄金重箱抬上来！马上抬上来交给这位大人！”[\s\n]+半个时辰后。[\s\n]+阿育达斯像捧着祖宗牌位一样，小心翼翼、诚惶诚恐地捧着那盒装有十六颗现代玻璃弹珠的木盒。他带着极其感恩戴德的表情，一边亲吻着吴凡的靴尖，一边狂喜着扬帆远去。他感觉自己占了东方人天大的便宜，这简直是他一生最伟大的商业奇迹。'
    r3 = r'阿育达斯凄厉地尖叫着扑向吴凡，一把死死抱住吴凡的大腿，生怕这位神仙反悔：“换！我们统统换！整船香料连带这艘海船全归您！来人，快！把底舱的那三只黄金重箱抬上来！马上抬上来交给这位大人！”\n\n        半个时辰后。\n\n        巨大的天竺远洋帆船被彻底清空了人员，由甘宁带水兵全面接管。\n\n        而阿育达斯则像捧着祖宗牌位一样，小心翼翼、诚惶诚恐地捧着那盒装有十六颗现代玻璃弹珠的木盒。他带着极其感恩戴德的表情，连连亲吻吴凡的靴尖，随后带着自己的手下，滚上了吴凡“大发慈悲”施舍给他的三艘东吴破旧木船，狂喜着连夜扬帆远去。他感觉自己占了东方人天大的便宜，这简直是他一生最伟大的商业奇迹。'

    updated_content = re.sub(p1, r1, content)
    updated_content = re.sub(p2, r2, updated_content)
    updated_content = re.sub(p3, r3, updated_content)


    if content == updated_content:
        print("Error: No replacements were made. Please check the regular expressions.")
        return

    m1 = re.search(p1, content)
    m2 = re.search(p2, content)
    m3 = re.search(p3, content)
    print(f"Match 1: {bool(m1)}")
    print(f"Match 2: {bool(m2)}")
    print(f"Match 3: {bool(m3)}")

    with io.open(file_path, "w", encoding="utf-8-sig") as f:
        f.write(updated_content)
    
    print("Ship continuity successfully fixed!")

if __name__ == "__main__":
    fix_ship_continuity()
import re

file_path = "章节规划.txt"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

new_chapters = """第179章  发现蜀茶              ——⚡吴凡在益州跟随诸葛亮拜访茶农·获赠一批顶贡蜀茶·随手塞进绿框带回现代
第180章  失传极品【现】         ——⚡吴凡把茶叶拿给苏妍手下茶叶顾问鉴定·对方沉默半晌说：这东西理论上应该已经绝种了·吴凡：我还有十麻袋
第181章  警局抢茶【现】         ——⚡陈薇不知多珍贵，随手拿了一整罐去警局泡·香味飘满走廊，被局长和同事瞬间抢空·吴凡哭笑不得
第182章  茶叶博览会【现】       ——⚡吴凡带蜀茶参加国际茶叶博览会·评委品尝后惊为天人·直接夺魁
第183章  拍出天价【现】         ——⚡极品蜀茶在拍卖会上拍出克价十万的天价·吴凡靠茶叶在现代狂赚数十亿
第184章  国家的注视【现】       ——⚡百亿财富、巨量黄金、绝版文物，加上这次凭空出现的汉朝绝种蜀茶，终于引起了国家最高级别的注意
第185章  联合调查组【现】       ——⚡国安与科学院组成联合调查组，秘密入驻江州市·吴凡的底细被彻底翻底，发现所有物资凭空出现，无任何物流轨迹
第186章  虫洞假说【现】         ——⚡首席科学家周教授提出一个疯狂的假设：吴凡掌握了某种启动虫洞、进行时空穿越的方法
第187章  摊牌与绿光【现】       ——⚡国家大佬与周教授亲自秘密会见吴凡·吴凡没有隐瞒，当着他们的面召唤出铜瓶绿框·全场死寂，因为绿光和绿框只有吴凡能看见并触碰
第188章  青铜神树计划【现】     ——⚡国家大佬震撼后拍板：成立最高机密"青铜神树计划"·吴凡答应帮忙，成为唯一特聘核心，利用他的特质寻找时空关键节点
第189章  国家级靠山【现】       ——⚡吴凡的"古物出货"正式转为"国家科研项目捐赠与授权收益"·海外间谍试图窃取蜀茶机密，刚露头就被国安雷霆扫灭·吴凡感叹：这才是真正的护身符
"""

# We need to shift chapters 179 to max_ch by +11
all_nums = [int(m) for m in re.findall(r'第(\d{3,4})章', content)]
max_ch = max(all_nums) if all_nums else 999

# Shift from max_ch down to 179
for n in range(max_ch, 178, -1):
    old = f"第{n:03d}章"
    new = f"第{n+11:03d}章"
    content = content.replace(old, new)

# Insert the new chapters
insert_after = "第178章  诸葛亮入川主事        ——⚡诸葛亮入益州处理政务·庞统则随刘备继续率军·完美分工\n"
content = content.replace(insert_after, insert_after + new_chapters, 1)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Inserted 11 chapters and shifted numbering by +11.")

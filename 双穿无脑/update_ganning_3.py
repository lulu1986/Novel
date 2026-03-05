import re

with open("正文61-80章.txt", "r", encoding="utf-8-sig") as f:
    text = f.read()

# Make a backup
with open("正文61-80章_backup.txt", "w", encoding="utf-8-sig") as f:
    f.write(text)

# Replacement 1: Modify the scene where Gan Ning complains about the ships to explicitly state his resignation
pattern_ch63 = re.compile(r'(结果呢？他娘的就拨了三艘破破烂烂、船底都快漏水的旧蒙冲！连点像样的兵器和铠甲都没给，就给了几百石发霉的陈粮和一堆破布！这摆明了是看不起咱们，想让咱们死在去交州的路上啊！”\s*甘宁越说越气.*?把孙权那小子的紫胡子给揪下来！”\s*院子里的护卫们听到甘宁的话.*?吴凡一声令下。)', re.DOTALL)

replacement_ch63 = """结果呢？他娘的就拨了三艘破破烂烂、船底都快漏水的旧蒙冲！连点像样的兵器和铠甲都没给，就给了几百石发霉的陈粮和一堆破布！这摆明了是看不起咱们，想让咱们死在去交州的路上啊！”

甘宁越说越气，猛地一刀砍在旁边的木桩上，木屑四溅：“大哥，只要你一句话，我这就带着兄弟们杀进吴侯府，把孙权那小子的紫胡子给揪下来！”

说到这里，甘宁一把扯下头盔，重重地摔在地上，虎目圆睁：“这鸟气老子受够了！大哥你既然要去交州，我甘兴霸也不在江东受这夹板气了！什么狗屁校尉、将军，老子不干了！我这就去把我的兵符印信甩到周瑜脸上！这辈子，我甘宁就认你一个大哥，你去哪儿，我跟去哪儿！”

院子里的护卫们听到甘宁的话，也都停下了手中的活计，一个个义愤填膺，连声附和，只等吴凡一声令下。"""

if pattern_ch63.search(text):
    text = pattern_ch63.sub(replacement_ch63, text)
    print("Found and replaced in Ch 63")
else:
    print("Not found in Ch 63")

# Replacement 2: Modify his anger to peace
pattern_ch63_2 = re.compile(r'("破船就破船，能载人就行.*?把刀收起来。".*?甘宁虽然听不懂什么是“钢铁巨舰”.*?强烈的期待。)', re.DOTALL)

# Let's do it safer
pattern_ch63_2 = re.compile(r'(取而代之的是一种强烈的期待。)', re.DOTALL)

replacement_ch63_2 = """取而代之的是一种强烈的期待。大哥描绘的世界，远比在孙权手下当个只会被防备和猜忌的将领要痛快一百倍！"""

if pattern_ch63_2.search(text):
    text = text.replace('取而代之的是一种强烈的期待。', replacement_ch63_2)
    print("Replaced expectation line")

with open("正文61-80章.txt", "w", encoding="utf-8-sig") as f:
    f.write(text)

print("Update to Ch 61-80 completed.")

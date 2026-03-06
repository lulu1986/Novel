# -*- coding: utf-8 -*-
import codecs

filename = r'c:\Users\xiaol\Desktop\小说\双穿无脑\正文121-160章.txt'

with codecs.open(filename, 'r', 'utf-8') as f:
    text = f.read()

# Make the specific replacements to change Zhang Ren's weapon back to his historical spear

# Replace 1
old1 = "“都给老子扔掉刀剑！拿狼牙棒！拿铁索！用绳套！！”张任冲在最前方，他浑身的衣服都在滴着黄泥水，手中破天荒地拎着一把沉重无比的四棱铁蒺藜骨朵！"
new1 = "“都给老子扔掉短刀！拿狼牙棒！拿铁索！用绳套！！”张任冲在最前方，他浑身的衣服都在滴着黄泥水，手中紧紧握着那杆随他南征北战的精钢百炼长枪！"
text = text.replace(old1, new1)

# Replace 2
old2 = "张任的战术简直聪明到了变态的地步他算准了这群重甲兵在泥浆里就是一具具根本动不了的笨重铁棺材。只要用绳索把他们套死，用钝器狠狠地透过头盔震荡里面的大脑，就算砸不烂这层铁壳，也能把里面的人活活震晕、憋死！"
new2 = "张任的战术简直聪明到了变态的地步。他算准了这群重甲兵在泥浆里就是一具具根本动不了的笨重铁棺材。只要用绳索把他们套死，然后用沉重的长枪枪钻狠狠地顺着盔甲缝隙往里捅，就算这铁壳再硬，也能找到弱点！"
text = text.replace(old2, new2)

# Replace 3
old3 = "那是张任的四棱铁骨朵和甘宁的鬼头大刀狠狠撞击在一起的声音！"
new3 = "那是张任那条势大力沉的精钢长枪和甘宁的鬼头大刀狠狠绞杀在一起的声音！"
text = text.replace(old3, new3)

# Replace 4
old4 = "“贼将受死！”张任根本不管自己手臂的伤，怒吼一声，手中的铁骨朵化作一道极其狠毒的黑风，专门朝着甘宁没有铠甲保护的脖颈、心脏等要害疯狂乱砸！"
new4 = "“贼将受死！”张任根本不管自己手臂的伤，怒吼一声，手中的精钢长枪化作无数道极其狠毒的枪花，如同毒蛇吐信般专门朝着甘宁没有铠甲保护的脖颈、心脏等要害疯狂突刺！"
text = text.replace(old4, new4)

# Replace 5
old5 = "吴凡居高临下，用一种极其复杂、既有愤怒又带着某种极高赞赏的眼神，看着泥潭中那个持着铁骨朵倒气、双眼却依旧如孤狼般不屈的张任。"
new5 = "吴凡居高临下，用一种极其复杂、既有愤怒又带着某种极高赞赏的眼神，看着泥潭中那个拄着长枪半跪倒气、双眼却依旧如孤狼般不屈的张任。"
text = text.replace(old5, new5)

# Replace 6
old6 = "张任极其无力地松开了手，那把沾满泥水和甘宁鲜血的四棱铁骨朵掉进了泥浆里。"
new6 = "张任极其无力地松开了手，那杆沾满了泥水和划痕的精钢长枪颓然倒在了泥浆里。"
text = text.replace(old6, new6)

with codecs.open(filename, 'w', 'utf-8') as f:
    f.write(text)

print("Success: Changed Zhang Ren's weapon from mace to spear.")
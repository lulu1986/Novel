with open('正文21-40章.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# Step 1: remove reunion from wrong place (after 他终于来了！)
wrong_start = content.find('他终于来了！\n\n*\n\n就在吴凡准备出门的时候，手机震了一下。')
wrong_end = content.find('\n第033章 ★神医折服【三】')
if wrong_start > 0 and wrong_end > 0:
    content = content[:wrong_start + len('他终于来了！')] + '\n\n' + content[wrong_end + 1:]
    print('Removed reunion from wrong place OK')
else:
    print('WARNING: wrong_start=', wrong_start, 'wrong_end=', wrong_end)

# Step 2: insert reunion in modern world section
insert_after = '吴凡交了定金，留下联系方式后，便离开了写字楼。'
idx_after = content.find(insert_after)
if idx_after > 0:
    new_segment = (
        '\n\n走到路边，他掏出手机准备打车，屏幕亮着，最上面一条是高中群的消息。\n\n'
        '高中的聚会群，几年前沉寂的那个，今天突然活了。\n\n'
        '有人在里面发消息，说今晚在城南粤菜馆有个小聚，问他来不来。\n\n'
        '吴凡看了一眼时间，采购的事明天也来得及。\n\n'
        '他回了一个字：来。\n\n*\n\n'
        '包厢里来了十几个人。\n\n'
        '吴凡进去的时候，有几个认出了他，打了个招呼，然后视线很快就移开了。\n\n'
        '他挑了角落的位置坐下，倒了杯茶。\n\n'
        '桌上已经热闹起来了。坐他斜对面的班长靠着国企编制说了半天稳定，旁边的学委把宝马车钥匙随手搁在桌上，说自己公司今年流水大几百万，累是累，但自由。两人一唱一和，周围一圈奉承声。\n\n'
        '吴凡喝着茶，没参与。\n\n'
        '当年的班花陈雅过来打招呼，问他现在做什么。他说做点小买卖，她点了点头，笑了笑，把话头转去了旁边。那个笑的意思，他读得懂——说不清楚的，就是说不清楚的那种。\n\n'
        '几年前的那次聚会，也是这样走的。\n\n'
        '那时他什么都说不出口，只能低着头AA付款先走。\n\n'
        '这次，他不急着走，倒了第二杯茶，等着。\n\n'
        '吃了一半，学委提起结账的事，说还是AA制，每人几百。\n\n'
        '吴凡从口袋里摸出那张卡，站起身，去门口叫了服务员过来，把卡递过去："结账，这桌我来。"\n\n'
        '服务员接过卡，低头看了一眼，顿了一秒。\n\n'
        '另一个服务员站在旁边，悄悄扯了他同事的袖子，压低声音说了句什么。\n\n'
        '这个细节，被桌上一个做银行的同学看见了。\n\n'
        '他在银行工作，对那类卡不陌生，盯着吴凡背影看了两秒，没说话。\n\n'
        '吴凡结完账，冲包厢里抬了抬手："大家吃好，我还有事，先走。"\n\n'
        '等他走出包厢，门带上了。\n\n'
        '包厢里安静了一秒。\n\n'
        '那个做银行的同学放下筷子，轻声说了一句：\n\n'
        '"他那张卡，是招行私行的。"\n\n'
        '"私行是什么？"旁边有人问。\n\n'
        '"就是你得先在他们那放一千万，他们才给你发的那种。"\n\n'
        '桌上没人说话。\n\n'
        '学委的手伸向宝马车钥匙，又缩了回去。\n\n'
        '班长端着的那杯酒，慢慢放回了桌上。\n\n'
        '陈雅没吭声，侧过脸，看了一眼已经关上的包厢门。\n\n'
    )
    insert_pos = idx_after + len(insert_after)
    content = content[:insert_pos] + new_segment + content[insert_pos:]
    print('Inserted reunion in correct place OK')
else:
    print('WARNING: insertion point not found, idx_after=', idx_after)

with open('正文21-40章.txt', 'w', encoding='utf-8') as f:
    f.write(content)
print('Done.')

# -*- coding: utf-8 -*-
"""智能插入式扩写脚本 - 在章节末尾前插入额外内容"""

def smart_expand():
    file_path = r'c:\Users\xiaol\Desktop\小说\三国穿越小说\115 小说.md'
    
    # 读取文件
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # 查找各章节的结束位置（下一章的开始位置前）
    chapters = {}
    for i, line in enumerate(lines):
        if '# 第二百三十四章' in line:
            chapters[234] = i
        elif '# 第二百三十五章' in line:
            chapters[235] = i
        elif '# 第二百三十六章' in line:
            chapters[236] = i
        elif '# 第二百三十七章' in line:
            chapters[237] = i
        elif '# 第二百三十八章' in line:
            chapters[238] = i
        elif '# 第二百三十九章' in line:
            chapters[239] = i
        elif '# 第二百四十章' in line:
            chapters[240] = i
        elif '# 第二百四十一章' in line:
            chapters[241] = i
    
    # 234章补充（在章节结尾前插入）
    if 234 in chapters and 235 in chapters:
        insert_pos = chapters[235] - 2  # 在下一章标题前2行插入
        additional_234 = '''
城墙上，一名老卒望着脚下汹涌的水流，喃喃道："完了，真的完了……"

他身边的年轻士兵浑身发抖："将军会带我们突围的，对吧？"

老卒没有回答，只是默默解下腰间的令牌，扔进了水里。那是他跟随吕布十年的凭证，如今只能葬身水底。

东门外，赵云收枪而立，望向吕布远去的背影。

他身后，龙骧营整队待命，每个人都在等他一声令下。

"子龙，追吗？"副将问道。

赵云摇头："不追。主公说了，今日只要寿春，不急着要吕布的命。困兽之斗，徒增伤亡。"

他转身望向城中，那片泽国已经开始慢慢退水，但留下的只有残垣断壁和数不清的尸体。

"传令全军，进城！救治伤员，清点粮草，安抚百姓。"

"是！"

'''
        lines.insert(insert_pos, additional_234)
        print("✓ 234章补充完成")
    
    # 235章补充
    if 235 in chapters and 236 in chapters:
        insert_pos = chapters[236] - 2
        additional_235 = '''
战场边缘，一名西凉骑兵跌下马来，半边身子陷在泥水中。他看见马超的白色身影在前方厮杀，想喊却喊不出声，只能眼睁睁看着生命流逝。

"将军……"

他的声音淹没在雨声和厮杀声中，再也没有人能听见。

远处山岗上，庞统收起羽扇，对身边的陈宁道："寿春已下，吕布已走，接下来是追击还是修整？"

陈宁沉默片刻："修整三日，然后——追到天涯海角。"

'''
        lines.insert(insert_pos, additional_235)
        print("✓ 235章补充完成")
    
    # 236章补充
    if 236 in chapters and 237 in chapters:
        insert_pos = chapters[237] - 2
        additional_236 = '''
夜幕降临，战场终于安静下来。

遍地都是兵器碎片和战马尸体，血水混着雨水，把整个原野染成暗红色。陈宁军开始收拢战俘，清点伤亡，搭建临时营帐。

贾诩走到陈宁身边，递上一份战报："主公，今日斩敌三千，俘虏五千，己方损失八百。吕布败军约剩两千人，正向东南逃窜。"

陈宁接过战报，目光扫过那些数字："八百条命，换不回来了。"

"战争总有代价。"贾诩淡淡道，"但寿春一下，淮南尽在掌中。这八百人的牺牲，值得。"

陈宁没有说话，只是将战报收起，望向东南方的夜色。

那里，吕布正在逃亡。

但这场追杀，才刚刚开始。

'''
        lines.insert(insert_pos, additional_236)
        print("✓ 236章补充完成")
    
    # 237章补充
    if 237 in chapters and 238 in chapters:
        insert_pos = chapters[238] - 2
        additional_237 = '''
吕布的残军在泥泞中艰难行进。

每个人都精疲力竭，战马也走得踉踉跄跄。有人在行军中睡着，从马上摔下来，再也没能爬起来。

"将军，不能再走了。"郝萌策马追上吕布，"弟兄们已经两天没吃东西，再这样下去，不用敌军追，我们自己就散了。"

吕布勒住赤兔，回头看了一眼队伍。

那些曾经跟随他征战天下的勇士，如今个个面色蜡黄，眼神涣散，连握枪的力气都快没了。

"停。"吕布沉声道，"就地扎营。"

'''
        lines.insert(insert_pos, additional_237)
        print("✓ 237章补充完成")
    
    # 238章补充
    if 238 in chapters and 239 in chapters:
        insert_pos = chapters[239] - 2
        additional_238 = '''
陈宁军大营中，将领们围坐一圈，商议下一步战略。

"吕布已是强弩之末。"黄忠道，"我军若全力追击，三日内必能拿下。"

"不可。"贾诩摇头，"吕布虽败，犹是虎狼。困兽犹斗，若逼他殊死一战，我军必有重伤亡。不如缓追徐围，待其彻底崩溃，再一举拿下。"

马超不服："先生此言太过谨慎。吕布不过两千残兵，我西凉骑五千，一个冲锋就能荡平！"

"孟起！"陈宁喝止了他，"贾先生说得对。吕布是神话三国第一猛将，即使只剩一人一骑，也能杀个七进七出。我们不能因为贪功，让将士们无谓牺牲。"

马超不甘，但还是抱拳退下。

陈宁继续道："传令，保持压力，但不强攻。让吕布一路逃，一路崩溃，等他彻底绝望的时候——那才是我们收网的时候。"

'''
        lines.insert(insert_pos, additional_238)
        print("✓ 238章补充完成")
    
    # 239章补充
    if 239 in chapters and 240 in chapters:
        insert_pos = chapters[240] - 2
        additional_239 = '''
夜深了，营帐里只剩下吕布一人。

他坐在破旧的行军床上，手抚方天画戟，眼神空洞。曾经的霸王，如今沦落至此，连个睡觉的地方都不安全。

"主公。"张辽掀开帐帘，端着一碗热汤进来，"喝点东西吧。"

吕布接过汤碗，却没有喝，只是盯着碗里飘浮的几片菜叶："文远，我是不是错了？"

张辽一怔："主公何出此言？"

"当年白门楼，我若降了曹操，也许……"吕布自嘲一笑，"也许现在也不至于落到这步田地。"

"主公！"张辽沉声道，"吕布若降，还是吕布吗？霸王宁死不降，这才是您！"

吕布看着张辽，许久才点了点头："你说得对。"

他一口喝干汤水，站起身："告诉弟兄们，明日继续走。只要还有一口气，吕布就不会放弃！"

'''
        lines.insert(insert_pos, additional_239)
        print("✓ 239章补充完成")
    
    # 240章补充
    if 240 in chapters:
        # 查找241章，如果没有就在文件末尾插入
        if 241 in chapters:
            insert_pos = chapters[241] - 2
        else:
            insert_pos = len(lines) - 1
        
        additional_240 = '''
天边泛起鱼肚白，新的一天开始了。

吕布站在营外，望着东方的朝阳。那轮红日缓缓升起，染红了半边天空，也照亮了他疲惫的脸庞。

"也许，这就是命吧。"他喃喃道。

身后，残军开始拔营。这支曾经横扫天下的霸王军，如今只剩不到两千人，每个人都知道，前方等待他们的，可能是最后一战。

但没有人退缩。

因为他们跟随的，是吕布。

是那个永不言败的霸王。

赤兔马轻嘶一声，似是在安慰主人。吕布翻身上马，方天画戟往前一指："兄弟们，走！"

残军再次启程，向着未知的命运前进。

而在他们身后十里处，陈宁军的追兵已经出发。

这场追逐，即将迎来最终的结局。

'''
        lines.insert(insert_pos, additional_240)
        print("✓ 240章补充完成")
    
    # 写回文件
    with open(file_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    
    print("\n智能扩写完成！重新统计字数...")
    
    # 重新读取文件统计
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    for i in range(233, 241):
        if i == 233:
            chapter_title = '# 第二百三十三章'
        elif i == 234:
            chapter_title = '# 第二百三十四章'
        elif i == 235:
            chapter_title = '# 第二百三十五章'
        elif i == 236:
            chapter_title = '# 第二百三十六章'
        elif i == 237:
            chapter_title = '# 第二百三十七章'
        elif i == 238:
            chapter_title = '# 第二百三十八章'
        elif i == 239:
            chapter_title = '# 第二百三十九章'
        elif i == 240:
            chapter_title = '# 第二百四十章'
        
        start_pos = content.find(chapter_title)
        if start_pos == -1:
            continue
        
        # 查找下一章
        next_titles = ['# 第二百三十四章', '# 第二百三十五章', '# 第二百三十六章', 
                      '# 第二百三十七章', '# 第二百三十八章', '# 第二百三十九章',
                      '# 第二百四十章', '# 第二百四十一章']
        end_pos = -1
        for next_title in next_titles:
            pos = content.find(next_title, start_pos + 1)
            if pos != -1 and (end_pos == -1 or pos < end_pos):
                end_pos = pos
        
        if end_pos == -1:
            chapter_content = content[start_pos:]
        else:
            chapter_content = content[start_pos:end_pos]
        
        word_count = len(chapter_content)
        status = "✓ 达标" if word_count >= 2000 else f"✗ 差{2000-word_count}字"
        print(f"第{i}章：{word_count}字 {status}")

if __name__ == '__main__':
    smart_expand()

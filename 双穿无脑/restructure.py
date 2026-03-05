# -*- coding: utf-8 -*-
"""
Restructure 章节规划.txt:
1. Rewrite Ch323-340 (司马懿退走+西征准备)
2. Replace Ch376-410 (扫荡+许都+司马懿入狱)
3. Insert 35 new chapters (old钟会→Ch411-445)
4. Renumber old Ch411-604 → Ch446-639
5. Update volume headers and appendices
"""
import io, re, shutil

filepath = r'c:\Users\xiaol\Desktop\小说\双穿无脑\章节规划.txt'
backup = filepath + '.bak_restructure'

# Backup
shutil.copy2(filepath, backup)
print(f"Backup saved to {backup}")

with io.open(filepath, 'r', encoding='utf-8-sig') as f:
    content = f.read()

lines = content.split('\n')
print(f"Total lines: {len(lines)}")

# ============================================================
# HELPER: Find line range for a chapter section
# ============================================================
def find_chapter_line(lines, chapter_num):
    """Find the line index containing 第XXX章"""
    patterns = [
        f'第{chapter_num}章',
        f'第{chapter_num:03d}章',
    ]
    for i, line in enumerate(lines):
        for p in patterns:
            if p in line:
                return i
    return -1

# ============================================================
# STEP 1: Rewrite Ch323-340
# ============================================================
# Find the section header before Ch323 and the卷完毕 line after Ch340
# We need to replace everything from the 司马懿告别 header to the 卷完毕 line

# Find markers
ch323_header_idx = -1
for i, line in enumerate(lines):
    if '司马懿告别' in line and 'Ch323' in line:
        ch323_header_idx = i
        break

if ch323_header_idx == -1:
    # Try alternative search
    for i, line in enumerate(lines):
        if '第323章' in line:
            # go back to find the section header
            for j in range(i-1, max(i-5, 0), -1):
                if lines[j].strip().startswith('⚡【') or lines[j].strip() == '':
                    ch323_header_idx = j
                    break
            if ch323_header_idx == -1:
                ch323_header_idx = i - 1
            break

ch340_end_idx = -1
for i, line in enumerate(lines):
    if '第四卷完毕' in line:
        ch340_end_idx = i
        break

print(f"Ch323 section starts at line {ch323_header_idx+1}")
print(f"Ch340 end (卷完毕) at line {ch340_end_idx+1}")

# New content for Ch323-340
new_ch323_340 = """  ⚡【司马懿退走·天下未定·Ch323-328】

第323章  司马懿突围            ——⚡洛阳城破之际·司马懿率三千残兵从北门夜突·消失在夜色中
第324章  "他会去许都"         ——⚡诸葛亮判断："司马懿必退许都·那是曹魏的心脏·他会死守"
第325章  刘备论天下            ——⚡洛阳已取·但天下未定：长安邓艾·凉州钟会·许都司马懿·东吴孙权
第326章  拒绝公爵              ——⚡刘备要封公爵·吴凡："仗还没打完·打完再说"·刘备大笑
第327章  通天君                ——⚡民间开始称吴凡通天君·通天祠遍布各要道
第328章  诸葛亮的眼泪          ——⚡诸葛亮私下找到吴凡·"先生·亮此生未敢想能亲眼见洛阳光复"·眼眶泛红

  ⚡【★最打动人心一幕·Ch329】

第329章  老槐树下              ——⚡★洛阳城破之日·吴凡没有站在城头接受欢呼·而是独自坐在城外老槐树下·看着手里的铜瓶·想起了许都大狱里那个说"老夫若有来生·定做太平之世的一个普通大夫"的华佗

  ⚡【西征布局·Ch330-340】

第330章  诸葛亮的战略          ——⚡先长安·后扫荡·最后许都·"先断四肢·再取心脏"
第331章  十万支箭              ——⚡十万支箭正式登场·绿框批量传入·为西征全面备战
第332章  步练师备粮            ——⚡通天商号全力备战：三十万斤粮草+药材+铁丝网·步练师："我的账差不了"
第333章  甘宁水路准备          ——⚡甘宁率锦帆卫打通渭水上游水路·为攻长安做后勤支撑
第334章  赵云先锋              ——⚡赵云率骑兵先行西进·白甲银枪·为西征大军探路
第335章  关羽请战              ——⚡关羽："长安我来攻！"·提刀请命·刘备大笑应允
第336章  庞统献计              ——⚡庞统："长安城高·正面强攻损失太大·需要奇计"
第337章  魏延的路              ——⚡魏延主动请缨翻越秦岭·从南面奇袭·"我最擅长走别人不敢走的路"
第338章  全军出发              ——⚡五路大军再次出征·目标：长安
第339章  吴凡的感觉            ——⚡吴凡骑在马上·看着大军西行的背影："打完长安·还有许都·还有孙权·路还很长"
第340章  司马懿在许都          ——⚡司马懿抵达许都·收拢残兵两万·开始加固城防·"洛阳丢了·许都不能再丢"

         【第四卷完毕·洛阳决战·汉室兴复·通天君封神·天下尚未统一】"""

# ============================================================
# STEP 2: Save old Ch376-410 content (钟会), prepare new content
# ============================================================

# Find 钟会 section
zhonghui_header_idx = -1
for i, line in enumerate(lines):
    if '钟会之乱' in line and 'Ch376' in line:
        zhonghui_header_idx = i
        break

if zhonghui_header_idx == -1:
    for i, line in enumerate(lines):
        if '第376章' in line:
            for j in range(i-1, max(i-5, 0), -1):
                if lines[j].strip().startswith('⚡【') or lines[j].strip() == '':
                    zhonghui_header_idx = j
                    break
            if zhonghui_header_idx == -1:
                zhonghui_header_idx = i - 1
            break

# Find end of钟会 section (right before 淮南扫尾 header or Ch411)
zhonghui_end_idx = -1
for i, line in enumerate(lines):
    if '淮南扫尾' in line or ('Ch411' in line and '⚡【' in line):
        zhonghui_end_idx = i
        break

if zhonghui_end_idx == -1:
    # Find line with 第411章
    for i, line in enumerate(lines):
        if '第411章' in line:
            # Go back to find section header
            for j in range(i-1, max(i-5,0), -1):
                if '⚡【' in lines[j]:
                    zhonghui_end_idx = j
                    break
            if zhonghui_end_idx == -1:
                zhonghui_end_idx = i - 2  # blank lines before
            break

print(f"钟会 section: lines {zhonghui_header_idx+1} to {zhonghui_end_idx}")

# Save old钟会 content
old_zhonghui_lines = lines[zhonghui_header_idx:zhonghui_end_idx]
old_zhonghui_text = '\n'.join(old_zhonghui_lines)
print(f"Old 钟会 content: {len(old_zhonghui_lines)} lines")

# ============================================================
# New Ch376-410: 扫荡 + 许都 + 司马懿入狱
# ============================================================
new_ch376_410 = """  ⚡【扫荡北方·进军许都·Ch376-385】

第376章  天下形势              ——长安已取·北方各郡纷纷归降·唯许都司马懿拥兵五万死守
第377章  赵云扫北              ——⚡赵云率骑兵横扫并州冀州·各城闻风而降·白甲将军名震北方
第378章  庞统取淮南            ——⚡庞统率军东进取淮南·守将不战而降·"凤雏一到·谁还敢打"
第379章  关羽下徐州            ——⚡关羽挥军入徐州·"关云长来了"·城门大开·百姓箪食壶浆
第380章  天下只剩许都          ——⚡曹魏版图缩至许都一城·司马懿集结最后精兵·与吴凡的终极对决即将到来

第381章  许都城头              ——⚡⚡司马懿站在许都城楼·看着四面包围·"许都·曹魏起家之地·司马懿在·许都在"
第382章  吴凡的眼神            ——⚡吴凡站在许都城外·"华佗就死在这座城里"·表情从未如此严肃
第383章  第一次攻城            ——关羽强攻北门·司马懿防守如铁·三次冲锋全被打退·"不愧是司马懿"
第384章  司马懿夜袭            ——⚡司马懿派精兵从暗道出城偷袭汉军粮营·吴凡损失一批药材
第385章  "不愧是他"           ——⚡吴凡苦笑："围成铁桶了还能反咬一口·也就他了"

  ⚡【许都攻防·围城苦战·Ch386-395】

第386章  热气球侦察            ——⚡吴凡升热气球俯瞰许都·发现司马懿在城内布了三层防线
第387章  断水断粮              ——⚡切断许都全部水源粮道·铁丝网封锁四面·围成铁桶
第388章  司马懿不慌            ——⚡早囤三月粮草·凿井二十口·"我等得起·他们等不起"
第389章  印刷传单              ——⚡热气球撒传单·"投降免死·分田分屋"·城内军心动摇·司马懿当众烧毁传单："谁捡谁死"
第390章  围城两月              ——两个月死围·许都弹尽粮绝·但司马懿仍不降

第391章  城内哗变              ——⚡曹魏宗室暗中联络汉军·打开南门·吴凡当年贿赂的暗子终于动了
第392章  许都城破              ——⚡⚡大汉旗帜升上许都城楼·曹魏最后一座城池陷落
第393章  司马懿被俘            ——⚡司马懿在府中端坐不动·被包围·拒绝自尽·"我要看看他到底是什么人"
第394章  曹叡投降              ——⚡曹叡出城跪降·曹魏正式灭亡·四百年大汉名义上光复·然凉州钟会尚在
第395章  吴凡进城              ——吴凡走进许都城门·一步步走向大狱方向·所有人都在庆祝·只有他沉默

  ⚡【华佗的牢房·司马懿知真相·Ch396-410】

第396章  华佗的牢房            ——⚡⚡吴凡下令："把司马懿关进许都大狱·最里面那间"·"那间？"·"对·华佗住过的那间"
第397章  同一面墙              ——⚡司马懿在牢中·借火把看到墙上有刻痕·隐约可辨认·是一行医方·旁边刻着两个小字："华佗"
第398章  吴凡探监·一           ——⚡吴凡带了一瓶二锅头来·牢门打开·两人在昏暗中对坐·"你知道这间牢以前关的谁吗"
第399章  "华佗"               ——司马懿："华佗·被曹操处死的神医·你为何偏要关我在这里"·吴凡："因为我穿越到三国做的第一件事·就是来这间牢救他"
第400章  "穿越？"             ——⚡司马懿皱眉·"穿越？什么穿越？"·吴凡开始说·铜瓶·绿框·另一个时代·一千八百年后

第401章  司马懿不信            ——"天下岂有此等荒唐之事·你疯了"·吴凡笑了笑·没急着争辩
第402章  ⚡当面显示绿框         ——⚡⚡吴凡当着司马懿的面·从绿框中凭空取出一个手电筒·按下开关·光柱照亮整个牢房·司马懿瞳孔骤缩
第403章  又取一物              ——⚡吴凡再从绿框中取出一面镜子·一个打火机·一瓶矿泉水·依次摆在司马懿面前·"够了吗？还是再来几件？"
第404章  司马懿沉默            ——⚡司马懿盯着那些物件·一天一夜没说话·饭也没吃·酒也没喝·只看着手电筒的光

第405章  "一千八百年"         ——⚡⚡司马懿终于开口·声音沙哑："我…不是输给了你·是输给了一千八百年"
第406章  吴凡送二锅头          ——⚡"喝一杯·这瓶酒也是一千八百年后的"·司马懿接过·仰头喝了一大口·呛出眼泪
第407章  "此生无缘再争锋"     ——⚡⚡司马懿放下酒瓶·声音平静·但手在抖·"此生…无缘再争锋了"·这句话说了整整十年·今天终于说出口
第408章  投降                  ——⚡⚡司马懿起身·向吴凡深揖行礼："先生·懿…愿追随"·吴凡扶起他："不叫先生·叫大哥"
第409章  走出牢门              ——⚡吴凡亲手打开牢门·司马懿走出来·阳光刺眼·他在华佗墙上刻字旁站了一会儿·低声说："华先生·我替你看到了"
第410章  "跟我走"             ——⚡吴凡："天下还没太平·凉州钟会在闹·东吴孙权还在·你跟我走·这次咱们站同一边"·司马懿点头"""

# ============================================================
# STEP 3: Adapt old钟会 content for new Ch411-445 
# ============================================================
# Take old Ch376-410 content, renumber chapters +35, adjust text
adapted_zhonghui = old_zhonghui_text

# Renumber chapter entries: 第376章 → 第411章, etc.
for old_num in range(410, 375, -1):  # reverse to avoid double-replace
    new_num = old_num + 35
    adapted_zhonghui = adapted_zhonghui.replace(f'第{old_num}章', f'第{new_num}章')

# Fix section headers
adapted_zhonghui = adapted_zhonghui.replace('Ch376-410', 'Ch411-445')
adapted_zhonghui = adapted_zhonghui.replace('Ch376-396', 'Ch411-431')
adapted_zhonghui = adapted_zhonghui.replace('Ch397-408', 'Ch432-443')

# Fix text content
adapted_zhonghui = adapted_zhonghui.replace(
    '长安失后·钟会在凉州自立',
    '许都陷落·曹魏灭亡后·钟会在凉州拒不投降'
)

# Fix the last chapter (old 410 → 445): was "曹魏残部" → now transition to 伐吴
adapted_zhonghui = adapted_zhonghui.replace(
    '曹魏残部仍在·但已无力抵抗·使者来降·提条件："保我们性命"',
    '北方彻底平定·凉州归汉·天下只剩东吴·刘备："最后一战"'
)
adapted_zhonghui = adapted_zhonghui.replace(
    '曹魏残部',
    '天下剩东吴'
)

# Old Ch409 现代打脸 → Ch444
# Keep as is, just renumbered

print(f"Adapted 钟会 content: {len(adapted_zhonghui.split(chr(10)))} lines")

# ============================================================
# STEP 4: Build the new file content
# ============================================================

# We need to:
# A) Replace lines from ch323_header_idx to ch340_end_idx with new_ch323_340
# B) Replace lines from zhonghui_header_idx to zhonghui_end_idx with new_ch376_410 + adapted_zhonghui
# C) Renumber all chapters from old 411+ to +35

# But A and B are at different positions, so let's do it carefully
# First, build the file in sections

# Find the exact line positions
# Section 1: everything before Ch323 header (keep as is)
# Section 2: Ch323-340 (replace)
# Section 3: Ch341-375 (keep as is)
# Section 4: Ch376-410 old钟会 (replace with new + insert)
# Section 5: Ch411-604 (keep but renumber)

# For the Vol5 header, we need to update it
vol5_header_idx = -1
for i, line in enumerate(lines):
    if '第五卷' in line and '天下一统' in line:
        vol5_header_idx = i
        break

vol5_defn_idx = -1
for i, line in enumerate(lines):
    if '西征长安·邓艾钟会' in line:
        vol5_defn_idx = i
        break

print(f"Vol5 header at line {vol5_header_idx+1}")

# Find Vol5 ending
vol5_end_idx = -1
for i, line in enumerate(lines):
    if '第五卷完毕' in line:
        vol5_end_idx = i
        break

# Find Vol6 header
vol6_header_idx = -1
for i, line in enumerate(lines):
    if '第六卷' in line and '印度' in line:
        vol6_header_idx = i
        break

# Find Vol7 header  
vol7_header_idx = -1
for i, line in enumerate(lines):
    if '第七卷' in line and '空间时代' in line:
        vol7_header_idx = i
        break

print(f"Vol5 end at line {vol5_end_idx+1}")
print(f"Vol6 header at line {vol6_header_idx+1}")
print(f"Vol7 header at line {vol7_header_idx+1}")

# Now build the new file
new_lines = []

# Part 1: Everything up to (but NOT including) ch323 header line
new_lines.extend(lines[:ch323_header_idx])

# Part 2: New Ch323-340 content
new_lines.extend(new_ch323_340.split('\n'))

# Part 3: Everything from after old ch340_end to before zhonghui_header (Ch341-375 + vol5 header region)
# This includes the vol5 header 
new_lines.extend(lines[ch340_end_idx+1:zhonghui_header_idx])

# Part 4: New Ch376-410 (扫荡+许都+司马懿)
new_lines.extend(new_ch376_410.split('\n'))
new_lines.append('')  # blank line separator

# Part 5: Adapted钟会 as Ch411-445
new_lines.extend(adapted_zhonghui.split('\n'))

# Part 6: Everything from zhonghui_end onward (Ch411+ → will be renumbered)
remaining_lines = lines[zhonghui_end_idx:]

# Renumber chapters 411-604 → 446-639 in remaining content
remaining_text = '\n'.join(remaining_lines)

# Do renumbering in reverse order to avoid double-replacement
for old_num in range(604, 410, -1):
    new_num = old_num + 35
    # Replace chapter entries
    remaining_text = remaining_text.replace(f'第{old_num}章', f'第{new_num}章')

# Also replace chapter references in appendixes and section headers
# These use patterns like "第XXX章" or just "XXX章" in various contexts
# Handle specific reference patterns in appendices
for old_num in range(604, 410, -1):
    new_num = old_num + 35
    # Handle "Ch411" style references 
    remaining_text = remaining_text.replace(f'Ch{old_num}', f'Ch{new_num}')
    # Handle bare number references in appendix tables like "411章"
    # Be careful not to over-replace
    
print("Renumbering done for remaining content")

new_lines.extend(remaining_text.split('\n'))

# ============================================================
# STEP 5: Fix volume headers and specific text
# ============================================================
full_text = '\n'.join(new_lines)

# Fix Vol5 header: Ch341-490 → Ch341-525, 30万字 → 37万字
full_text = full_text.replace(
    '第五卷·天下一统（第341-490章）· 约30万字',
    '第五卷·天下一统（第341-525章）· 约37万字'
)
full_text = full_text.replace(
    '西征长安·邓艾钟会·伐吴归一·真正的大一统战争',
    '西征长安·许都决战·司马懿归降·邓艾钟会·伐吴归一'
)

# Fix Vol5 ending: update chapter range
full_text = full_text.replace(
    '【第五卷完毕·长安攻略·邓艾归降·钟会覆灭·伐吴灭吴·天下一统】',
    '【第五卷完毕·长安攻略·许都决战·司马懿归降·钟会覆灭·伐吴灭吴·天下一统】'
)

# Fix Vol6 header: Ch491-564 → Ch526-599
full_text = full_text.replace(
    '第六卷·印度寻神鸟·告别三国（第491-564章）',
    '第六卷·印度寻神鸟·告别三国（第526-599章）'
)

# Fix Vol7 header: Ch565-604 → Ch600-639
full_text = full_text.replace(
    '第七卷·空间时代·收官（第565-604章）',
    '第七卷·空间时代·收官（第600-639章）'
)

# Fix title: 604章 → 639章, 121万字 → 128万字
full_text = full_text.replace('604章·章节规划总表', '639章·章节规划总表')
full_text = full_text.replace('121万字 · 每章约2000字', '128万字 · 每章约2000字')

# Fix 洛阳决战 section header: Ch311-350 → Ch311-340 (it was already wrong range)
full_text = full_text.replace(
    '（洛阳决战·全书三国线最宏大战争高潮·Ch311-350·约40章）',
    '（洛阳决战·全书三国线最宏大战争高潮·Ch311-340·约30章）'
)
full_text = full_text.replace(
    '司马懿最终告别——极其悲壮的敌手离别。',
    '司马懿退守许都——终极对决留到许都篇。'
)

# Fix old Ch411-412 content that's now redundant (now Ch446-447)
# Old 411: 淮南受降·曹魏正式灭亡 → now 446: should be about preparing 伐吴 after 钟会
full_text = full_text.replace(
    '第446章  淮南受降              ——⚡诸葛亮亲赴淮南受降·曹魏正式灭亡·⚡"大魏·亡了"',
    '第446章  刘备再设宴            ——⚡钟会平定·北方彻底归汉·刘备洛阳设宴·"只差江东·朕的天下就圆了"'
)
full_text = full_text.replace(
    '第447章  北方一统              ——⚡从洛阳到长安到凉州到淮南·北方全境归汉·天下只剩东吴',
    '第447章  司马懿献策            ——⚡司马懿首次以幕僚身份参与军议·"孙权必不会降·须三路合围"·诸葛亮点头'
)

# Fix section header for 伐吴: 淮南扫尾 → 伐吴准备
full_text = full_text.replace(
    '⚡【淮南扫尾·盯上东吴·Ch446-465】',
    '⚡【伐吴准备·盯上东吴·Ch446-465】'
)
# Also try old format
full_text = full_text.replace(
    '⚡【淮南扫尾·盯上东吴·Ch411-430】',
    '⚡【伐吴准备·盯上东吴·Ch446-465】'
)

# Fix the 长江大战 section header Ch reference
full_text = full_text.replace('Ch431-460', 'Ch466-495')
full_text = full_text.replace('Ch461-490', 'Ch496-525')

# Fix 天下一统·战后安排 section headers
full_text = full_text.replace(
    '⚡【天下一统·战后安排·Ch496-525】',
    '⚡【天下一统·战后安排·Ch496-525】'  # already correct from renumber
)

# Fix Ch514-520 → Ch549-555
full_text = full_text.replace('Ch514-520', 'Ch549-555')
# Fix Ch521-529 → Ch556-564
full_text = full_text.replace('Ch521-529', 'Ch556-564')
# Fix Ch530-395 → Ch565-xxx (the old header had wrong number anyway)
full_text = full_text.replace('Ch530-395', 'Ch565-570')
# Fix Ch537-545 
full_text = full_text.replace('Ch537-545', 'Ch572-580')
# Fix Ch546-553
full_text = full_text.replace('Ch546-553', 'Ch581-588')
# Fix Ch554-414 → Ch589-xxx
full_text = full_text.replace('Ch554-414', 'Ch589-594')
# Fix Ch565-576
full_text = full_text.replace('Ch565-576', 'Ch600-611')
# Fix Ch577-588
full_text = full_text.replace('Ch577-588', 'Ch612-623')
# Fix Ch589-596
full_text = full_text.replace('Ch589-596', 'Ch624-631')
# Fix Ch597-604
full_text = full_text.replace('Ch597-604', 'Ch632-639')

# ============================================================
# STEP 6: Fix Appendix references
# ============================================================

# 附录一 system upgrade table - chapter references
# Already handled by the global renumber (第XXX章 patterns)
# But we need to fix the range references like "第052-326章"

# 附录五 title: 052-326章 → update to include 许都
full_text = full_text.replace(
    '第052-326章',
    '第052-445章'
)

# 附录五 last entries reference Ch323-326 (old 司马懿 farewell)
# These need to be updated to the new 许都 arc
# OLD:
#   323章    ★最后一次见面      完败后主动来找吴凡
#   324章    ★"此生无缘再战"    深揖行礼
#   325章    吴凡送二锅头       "回去保重"
#   326章    ★司马懿转身离去    拿着瓶子·再没回头
# NEW: Replace with许都 entries

old_farewell = """  323章    ★最后一次见面      完败后主动来找吴凡
  324章    ★"此生无缘再战"    深揖行礼
  325章    吴凡送二锅头       "回去保重"
  326章    ★司马懿转身离去    拿着瓶子·再没回头"""

new_farewell = """  323章    洛阳城破·司马懿突围  率残兵北门夜突·退往许都
  340章    司马懿在许都       收拢残兵·加固城防
  381章    ★许都攻防          司马懿死守许都·最后一战
  388章    三月粮不慌         凿井囤粮·围城不降
  393章    ★司马懿被俘       拒绝自尽·"我要看看他到底是什么人"
  396章    ★华佗的牢房       吴凡把司马懿关进华佗旧牢
  402章    ★★当面显绿框      凭空取出手电筒·光照牢房
  405章    ★★"一千八百年"   "我不是输给了你·是输给了一千八百年"
  407章    ★"此生无缘再争锋" 声音平静·但手在抖·终于说出口
  408章    ★★投降            深揖行礼·"懿…愿追随"
  410章    ★跟着吴凡          "这次咱们站同一边"·司马懿点头"""

full_text = full_text.replace(old_farewell, new_farewell)

# Update 附录五 summary
full_text = full_text.replace(
    '司马懿斗法总计：吴凡胜7回合·平0回合·负0回合',
    '司马懿斗法总计：吴凡胜7回合·平0回合·负0回合·最终司马懿归降'
)
full_text = full_text.replace(
    '司马懿评价吴凡：非寻常人·器物非人间所有·此生憾事不能再战',
    '司马懿评价吴凡：非寻常人·输给一千八百年·最终追随吴凡'
)

# 附录二B 司马懿斗法爽点节点 - update Ch323-326 entries
full_text = full_text.replace(
    '第323章：⚡最后一次见面',
    '第323章：⚡司马懿洛阳突围·退往许都'
)
full_text = full_text.replace(
    '第324章：⚡"此生无缘再争锋"·深揖行礼',
    '第405章：⚡⚡"一千八百年"·华佗旧牢中的终极对话'
)
full_text = full_text.replace(
    '第325章：吴凡送二锅头',
    '第407章：⚡"此生无缘再争锋"·手在抖·十年终于说出口'
)
full_text = full_text.replace(
    '第326章：⚡司马懿带瓶子转身离去·再没回头',
    '第408章：⚡⚡司马懿深揖投降·"懿…愿追随"·从对手变战友'
)

# 附录二C 打脸 - old Ch327 拒绝公爵 → Ch326
full_text = full_text.replace(
    '第327章：拒绝公爵只要通天商号令',
    '第326章：拒绝公爵·"仗还没打完"'
)
# Old Ch409 → Ch444
full_text = full_text.replace(
    '第409章：学者质疑专利·一张表打发走',
    '第444章：学者质疑专利·一张表打发走'
)
# Old Ch484 → Ch519
full_text = full_text.replace(
    '第484章：首富榜排第三·"第三就第三·无所谓"',
    '第519章：首富榜排第三·"第三就第三·无所谓"'
)

# 附录三 character entries - update章节 for renumbered characters
# 陆逊 425→460, 丁奉 439→474
full_text = full_text.replace(
    '陆逊            第425章',
    '陆逊            第460章'
)
full_text = full_text.replace(
    '丁奉            第439章',
    '丁奉            第474章'
)
# 周教授 503→538, 老陈 506→541, 卡兰加 096 (keep), 山本 069 (keep)
full_text = full_text.replace(
    '周教授          第503章',
    '周教授          第538章'
)
full_text = full_text.replace(
    '老收藏家老陈    第506章',
    '老收藏家老陈    第541章'
)
# 卡兰加 第494章再次登场 → 第529章再次登场
full_text = full_text.replace(
    '第494章再次登场',
    '第529章再次登场'
)
# 邧艾 343 stays, 钟会 344 stays (these are in Ch341-375 range, not renumbered)

# 附录四 现代线章节 - renumber post-409 chapters
full_text = full_text.replace(
    '第409章 第483-484章',
    '第444章 第518-519章'
)
full_text = full_text.replace(
    '第503-513章（寻神鸟·现代线）',
    '第538-548章（寻神鸟·现代线）'
)
full_text = full_text.replace(
    '第554-564章（神鸟合体·虫洞初现）',
    '第589-599章（神鸟合体·虫洞初现）'
)
full_text = full_text.replace(
    '第565-604章（终章·全现代线·空间时代·考古·收官）',
    '第600-639章（终章·全现代线·空间时代·考古·收官）'
)

# 附录六 伏笔位置 - Ch505 → Ch540
full_text = full_text.replace(
    '第505章：铜瓶刻痕与神鸟线条正式对比·揭开真相',
    '第540章：铜瓶刻痕与神鸟线条正式对比·揭开真相'
)

# Fix specific chapter references in考古验证 and final arc
# 司马懿家族墓 line - update to reference new content
# "精钢铠甲·烈酒空瓶·积木城堡残件·没有人知道为什么那瓶酒是空的"
# This is fine - it's the same story detail, just renumbered chapter

# Fix old伐吴 section headers that still have old range refs
# Already handled by global Ch renumber

# Fix the "第571章" 诺贝尔 → already renumbered to 第606章
# Fix the "第573章" 记者 → already renumbered to 第608章  
# Fix the "第574章" 菜市场 → already renumbered to 第609章
# Fix the "第575章" 采访 → already renumbered to 第610章
# Fix the "第603章" 陈薇 → already renumbered to 第638章

# Fix appendix C打脸 references that use 第XXX章 format (already renumbered)
# But there are bare number refs like "571章" which need fixing
full_text = full_text.replace(
    '第606章：诺贝尔名单吴凡要求匿名',
    '第606章：诺贝尔名单吴凡要求匿名'  # already correct
)

# Fix Vol6 ending text
full_text = full_text.replace(
    '【本卷结束·告别三国·神鸟合体·虫洞初现·空间时代序幕拉开】',
    '【本卷结束·告别三国·神鸟合体·虫洞初现·空间时代序幕拉开】'  # already correct
)

# Fix 考古 section - 司马懿 chapter reference
# old Ch599: 司马懿的酒 → new Ch634
# The renumbering should have handled第599章→第634章

# ============================================================
# STEP 7: Fix section headers affected by Ch renumbering
# ============================================================

# The long过渡 section headers that used Ch numbers in parentheses
# Most were already handled above. Let's check for any remaining issues.

# Fix 第448章 (old 413) 刘备设宴 content - adjust text
full_text = full_text.replace(
    '——⚡刘备在洛阳大宴群臣庆祝北方一统·"只差江东·朕的天下就圆了"',
    '——⚡钟会平定后·刘备在洛阳大宴群臣·"凉州定了·只差江东·朕的天下就圆了"'
)

# ============================================================
# STEP 8: Write output
# ============================================================

with io.open(filepath, 'w', encoding='utf-8-sig') as f:
    f.write(full_text)

print("\n=== RESTRUCTURE COMPLETE ===")

# Verify
ch_matches = re.findall(r'第(\d+)章', full_text)
ch_nums = sorted(set(int(m) for m in ch_matches))
print(f"Unique chapters found: {len(ch_nums)}, range {ch_nums[0]}-{ch_nums[-1]}")

# Check for key content
checks = [
    ('司马懿突围 in Ch323', '第323章  司马懿突围' in full_text),
    ('华佗的牢房 in Ch396', '第396章  华佗的牢房' in full_text),
    ('投降 in Ch408', '第408章  投降' in full_text),
    ('钟会 in Ch411', '第411章' in full_text and '钟会' in full_text),
    ('639章 title', '639章' in full_text),
    ('Vol5: 341-525', '第341-525章' in full_text),
    ('Vol6: 526-599', '第526-599章' in full_text),
    ('Vol7: 600-639', '第600-639章' in full_text),
    ('Old 司马懿道别 removed', '司马懿道别' not in full_text),
    ('Old 司马懿告别 header removed', '司马懿告别·全书最动人' not in full_text),
    ('一千八百年 in text', '一千八百年' in full_text),
    ('许都城破 in text', '许都城破' in full_text),
]
for label, ok in checks:
    print(f"  {label}: {'OK' if ok else 'FAIL!'}")

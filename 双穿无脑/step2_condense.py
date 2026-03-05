import io, re

filepath = r'c:\Users\xiaol\Desktop\小说\双穿无脑\章节规划.txt'
with io.open(filepath, 'r', encoding='utf-8-sig') as f:
    text = f.read()

# ═════════════════════════════════════════════════════
# MARKERS
# ═════════════════════════════════════════════════════
m_old_v5_start = '第五卷·印度寻神鸟·告别三国（第341-444章）'
m_old_v5_end   = '【本卷结束·告别三国·神鸟合体·虫洞初现·空间时代序幕拉开】'
m_old_v6_start = '第六卷·空间时代·功成身退（第415-510章）'
m_old_v6_end   = '【本卷结束·功成身退·空间时代开启】'
m_old_v7_start = '第七卷·收官篇（第511-550章）'
m_old_v7_end   = '——全文完——'
m_appendix     = '═══════════════════════════════════════════════════════════'

# ═════════════════════════════════════════════════════
# STEP 1: Find and extract old Vol5 chapter content
# ═════════════════════════════════════════════════════
idx_v5s = text.find(m_old_v5_start)
idx_v5e = text.find(m_old_v5_end)
assert idx_v5s > 0, "Old Vol5 start not found"
assert idx_v5e > idx_v5s, "Old Vol5 end not found"

# Extract old Vol5 content (just the chapters, between header and end tag)
# Find the first chapter line after the header
v5_block_start = text.find('\n第341章', idx_v5s)
v5_block_end = idx_v5e  # up to but not including the end tag
old_v5_chapters = text[v5_block_start:v5_block_end]

# Renumber: Ch341-414 → Ch491-564 (+150)
def renumber_block(block, old_start, old_end, new_start):
    """Renumber chapters in a text block"""
    shift = new_start - old_start
    # Process in REVERSE order to avoid collision
    for old_num in range(old_end, old_start - 1, -1):
        block = block.replace(f'第{old_num}章', f'第{old_num + shift}章')
    # Also fix sub-section headers like "Ch341-370" → "Ch491-520"
    for old_num in range(old_end, old_start - 1, -1):
        block = block.replace(f'Ch{old_num}', f'Ch{old_num + shift}')
    return block

renumbered_v5 = renumber_block(old_v5_chapters, 341, 414, 491)
print("STEP1: Old Vol5 chapters renumbered 341-414 → 491-564")

# ═════════════════════════════════════════════════════
# STEP 2: Build new Vol6 (renumbered old Vol5)
# ═════════════════════════════════════════════════════
new_vol6 = '''

───────────────────────────────────────────────────────────
第六卷·印度寻神鸟·告别三国（第491-564章）· 约15万字
定调：两界同步追神鸟，古蜀秘密揭晓，制度传承，永别三国
───────────────────────────────────────────────────────────
''' + renumbered_v5 + '''         【本卷结束·告别三国·神鸟合体·虫洞初现·空间时代序幕拉开】
'''

# ═════════════════════════════════════════════════════
# STEP 3: Build condensed Vol7 (40 chapters, Ch565-604)
# Replaces old Vol6 (96章) + old Vol7 (40章) = 136章 → 40章
# ═════════════════════════════════════════════════════
new_vol7 = '''
───────────────────────────────────────────────────────────
第七卷·空间时代·收官（第565-604章）· 约8万字
定调：虫洞时代开启·考古验证·功成身退·铜瓶入盒
───────────────────────────────────────────────────────────

  ⚡【虫洞时代·中国崛起·Ch565-576】

第565章  虫洞扩大              ——⚡国家实验室虫洞稳定至可传输物质·军方介入·民用并行
第566章  样机测试              ——⚡虫洞辅助飞行器测试成功·消息泄露·美国情报察觉
第567章  国际博弈              ——⚡技术封锁·科学家签证拒签·核心数据全在吴凡手里·封锁无用
第568章  ⚡中国正式宣布        ——⚡虫洞技术突破·全球震惊·物流成本归零·制造业重构
第569章  空间时代开幕          ——⚡虫洞货运站首批投入使用·上海→洛杉矶·货物传输3秒
第570章  中国战略优势          ——⚡军事物流效率提升百倍·不战而屈人之兵·中国成为唯一超级强国
第571章  诺贝尔颁奖台          ——⚡周教授得奖演讲·最重要的启示来自一位不愿具名的朋友·吴凡在家看直播吃花生
第572章  山本落网              ——⚡山本组织全部落网·陈司令致谢带茅台·两人当晚喝完了
第573章  [现代打脸]被问来历    ——⚡记者问"神树计划是谁推动的"·官方回答：一位民间学者
第574章  菜市场被认出          ——⚡吴凡买菜被认出·"你不是电视上那个……"·"不是，我就是个买菜的"⚡
第575章  唯一一次采访          ——⚡记者问最大秘密·沉默五秒·"一个旧铜瓶"·说完站起来走了
第576章  铜瓶放回木盒          ——回到书房·把铜瓶放回当年那个旧木盒·关上

  ⚡【考古验证·三国痕迹·Ch577-588】

第577章  三国史书异常          ——⚡历史学家发现建安24-32年蜀汉史料出现大量无法解释的"奇迹段落"
第578章  通天商号遗址          ——⚡考古队在广西发现通天商号遗址·出土铜钱和异形陶器·刻痕与铜瓶完全一致
第579章  锦帆卫旗帜残片        ——⚡出土织物残片上绣锦帆二字·吴凡独自对着残片坐了很久·没说话
第580章  诸葛亮政论·庞统传记   ——⚡诸葛亮政论残卷施政思路与现代管理学高度吻合·《凤雏别传》：庞统活到63岁·一生未败
第581章  落凤坡没有坟          ——《别传》记载：雒城西北落凤坡·无一将校战死于此·后人称其为绕道坡
第582章  步练师的商号·吴行记载 ——⚡商号延续至晋朝·家谱记次子吴行·"幼时父常不在家·归来必带神物"·神物清单：白糖·琉璃杯·铁指发火
第583章  关羽碑文·魏延守汉中   ——⚡关羽中寿而终76岁·碑文末句"此生无憾"·魏延镇守汉中三十年从未失守
第584章  司马懿家族墓          ——⚡陪葬品清单：精钢铠甲·烈酒空瓶·积木城堡残件·没有人知道为什么那瓶酒是空的
第585章  邓艾的渠              ——⚡考古发现：凉州古渠遗址·工程水平远超同时代·使用了某种"类水泥"材料·学界称之为邓艾渠
第586章  卡兰加碑文·海路笔记   ——⚡印度出土汉字石碑"汉人一至·神火降临"·阿育家族商队笔记记录航线"由通天先生所授"
第587章  三国变动清单          ——吴凡打开文件夹·这些年悄悄记录的50多个历史偏差点·全部在史料里得到印证·无一例外
第588章  全部对上了            ——⚡吴凡合上文件夹·看了很久·想起甘宁的脸

  ⚡【空间时代·家庭·Ch589-596】

第589章  太空首航              ——⚡虫洞辅助飞船神树一号完成载人绕月·全程17分钟·全球直播
第590章  麻沸散上市            ——⚡麻沸散系列药物正式上市·首日市值破千亿·三星堆新展区开幕
第591章  铜铜出生              ——⚡吴凡和陈薇的孩子出生·小名铜铜·第一件玩具是摸了一下铜瓶
第592章  全家去广汉            ——⚡铜铜指着展柜说"爸爸那个画像长得像你"·吴凡："我年轻一点的时候"
第593章  铜铜问爸爸            ——铜铜历史课问汉室为什么兴复了·吴凡放下筷子："因为刚好有人在对的时候做了对的事"
第594章  铜瓶暗淡              ——吴凡打开木盒·铜瓶刻痕完全暗淡·再没亮过·"它完成了"
第595章  最后一次开通道        ——⚡吴凡最后一次打开时空通道·一个人站在门口·三国那边甘宁的船在江上·诸葛亮的旗在风里
第596章  关上·"好了"          ——通道缓缓关闭·陈薇走进来·"好了吗？"·⚡"好了。"

  ⚡【三国线最后·收官·Ch597-604】

第597章  三国线最后            ——⚡诸葛亮在洛阳城楼看着大汉旗帜·展开吴凡最后那封信·再读一遍
第598章  甘宁的船·庞统的火    ——⚡甘宁在港口给通天祠上三根香·船队出海·庞统在城楼掏打火机点烛火·笑了
第599章  司马懿的酒            ——情报传来：司马懿书桌上摆着一个乐高城堡·和一瓶没喝完的二锅头
第600章  刘备驾崩              ——刘备驾崩前·把通天商号令放在枕边·没有遗言
第601章  关羽七十六岁          ——关羽最后一件事是去吴凡当年在建业的铺子遗址上拜了一拜·海路永不断
第602章  陈薇问后悔过吗        ——⚡吴凡坐在沙发上看虫洞飞船绕月直播·陈薇问·吴凡说没有
第603章  "都没有·值了"        ——⚡陈薇问：哪一边都没有？·吴凡：都没有·停了一秒·值了·⚡
第604章  铜瓶入盒              ——⚡⚡全书最后一句话：那盏灯灭了。那个时代，才刚刚开始。
         ——全文完——
'''

# ═════════════════════════════════════════════════════
# STEP 4: Assemble the file
# ═════════════════════════════════════════════════════

# Find the boundaries
# Part A: everything BEFORE old Vol5 (including new military arc ending)
# The old Vol5 starts with "───" separator line before its header
# Let's find the separator before "第五卷·印度寻神鸟"
sep_before_old_v5 = text.rfind('───', 0, idx_v5s)
# Go back to the newline before it
nl_before_sep = text.rfind('\n', 0, sep_before_old_v5)
part_a = text[:nl_before_sep]

# Part D: appendix (everything from first ═══ after the old Vol7)
idx_end_all = text.find(m_old_v7_end)
assert idx_end_all > 0, "全文完 not found"
idx_appendix = text.find(m_appendix, idx_end_all)
assert idx_appendix > 0, "Appendix start not found"
part_d = text[idx_appendix:]

# Assemble
final = part_a + new_vol6 + new_vol7 + '\n\n' + part_d

with io.open(filepath, 'w', encoding='utf-8-sig') as f:
    f.write(final)

# ═════════════════════════════════════════════════════
# VERIFY
# ═════════════════════════════════════════════════════
matches = re.findall(r'第(\d+)章', final)
nums = sorted(set(int(m) for m in matches))
print(f"Chapter range: {nums[0]} - {nums[-1]}, unique: {len(nums)}")

# Check for gaps
expected = set(range(1, nums[-1]+1))
gaps = expected - set(nums)
if gaps:
    sorted_gaps = sorted(gaps)
    print(f"GAPS: {sorted_gaps[:20]}...")
else:
    print("No gaps ✓")

# Check for duplicates
from collections import Counter
counts = Counter(int(m) for m in matches)
dups = {k:v for k,v in counts.items() if v > 1}
if dups:
    print(f"DUPLICATES: {dict(list(dups.items())[:10])}")
else:
    print("No duplicates ✓")

print("\n=== FILE SAVED ===")

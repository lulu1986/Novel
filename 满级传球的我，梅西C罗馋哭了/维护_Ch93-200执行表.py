# -*- coding: utf-8 -*-
"""第二卷执行总表生成 / 校验。运行：py -3 维护_Ch93-200执行表.py
起点＝正文第九十二章终场真账（覆盖 Ch1-100 CSV 的 Ch84/90 旧格）。
禁止 --rebuild 覆盖手工改过的叙事列时：改本文件 CHAPTERS 再跑。
"""
from __future__ import annotations

import csv
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).parent
CSV_PATH = ROOT / "Ch93-200_执行总表.csv"
VOL1_CSV = ROOT / "Ch1-100_执行总表.csv"

ATTR_KEYS = [
    "速度", "爆发", "体能", "力量", "身体对抗", "平衡", "抗伤", "恢复",
    "停球", "短传", "直塞", "长传", "传中", "控球", "盘带", "弱足",
    "射门", "远射", "门前冷静", "无球跑位", "头球",
    "抢断", "拦截", "防守站位",
    "视野", "球商", "预判", "心理抗压",
]
HEADERS = [
    "章", "综合", "英超(场/进/助)", "全赛事(场/进/助)", "助攻榜", "拉卡英超进球", "身份",
    "本场贡献", "比分过程", "技能/奖励", "本章属性Δ",
    "赛前发布会", "赛后发布会", "记者采访", "广告代言", "球迷场外", "配角日常",
    "女主互动", "女主短信",
] + ATTR_KEYS

# 正文 Ch92 终场（指令覆盖 CSV：抗压81、综合80、六项随机）
BASE_ATTR = {
    "速度": 74, "爆发": 74, "体能": 76, "力量": 67, "身体对抗": 67, "平衡": 79,
    "抗伤": 88, "恢复": 84, "停球": 79, "短传": 85, "直塞": 88, "长传": 82,
    "传中": 72, "控球": 80, "盘带": 69, "弱足": 60, "射门": 59, "远射": 52,
    "门前冷静": 58, "无球跑位": 74, "头球": 48, "抢断": 57, "拦截": 61,
    "防守站位": 61, "视野": 93, "球商": 93, "预判": 91, "心理抗压": 81,
}

# 每章覆盖。未写的键＝沿用上章数值 / 空媒体。
# pl/all: (场Δ, 进Δ, 助Δ)；laca: 拉卡英超进球Δ；ov: 综合目标；attrs: 绝对目标值
def skip_row(into: str) -> dict:
    return dict(
        contrib=f"SKIP｜并入{into}｜不写正文",
        score="—｜SKIP",
        skill="—",
        delta="—",
        lisa="无",
        sms="无",
    )


# 余波 8→3；Ch96–100 标 SKIP，Ch101 起章号不动（禁止整体 -5）
CHAPTERS = {
    93: dict(
        contrib="混合区小法沉默+封号坐实+最佳阵一闪",
        score="—｜无正式比赛（赛后当面）",
        post="孔蒂嘴硬可半句",
        press="小法被追问经验·沉默；华文 New Fabregas；半程最佳阵一闪即可",
        mate="无",
        lisa="无",
        sms="无",
    ),
    94: dict(
        contrib="丽莎当面约饭（Ch92已心疼，本场换约饭）",
        score="—｜无正式比赛（女主）",
        lisa="当面约饭（禁剪辑课；禁再写耐克）",
        sms="无",
        fan="约会可狗仔预埋，勿抢戏",
    ),
    95: dict(
        contrib="温格一眼+争冠主线叮+空训练场",
        score="—｜无正式比赛（收束开跑）",
        skill="主线任务：英超冠军",
        delta="无属性跳",
        press="周启明若未在Ch93出场可焊半页，勿另开章",
        mate="温格办公室一眼不泄名单；科尔尼空训练场",
        lisa="无",
        sms="可有｜一句未说满",
    ),
    96: skip_row("Ch94"),
    97: skip_row("Ch92（耐克已写）"),
    98: skip_row("Ch93"),
    99: skip_row("Ch95"),
    100: skip_row("Ch95"),
    101: dict(contrib="足总杯客场森林·轮换阵被打穿", score="进行中｜足总杯客森林｜轮换翻车｜林越不上", pre="温格轮换口径", lisa="无", sms="无"),
    102: dict(contrib="终场森林2-4·舆论骂轮换", score="终场森林2-4阿｜杯赛翻车｜林越官方:+0（不上）｜勿复用:主力满战杯赛", post="温格扛锅一句", press="骂轮换/骂温格", lisa="无", sms="无"),
    103: dict(all=(1, 0, 0), contrib="联赛杯半决赛客切尔西0-0·肉搏", score="终场切尔西0-0阿｜模式:肉搏闷平｜林越可半场｜官方:+0｜禁卸坎特/贝氏复读", pre="可补：孔蒂半句", fan="客场斯坦福桥勿复读通道对骂", lisa="摄像区无对白", sms="无"),
    104: dict(pl=(1, 0, 1), all=(1, 0, 1), laca=1, contrib="英超客场伯恩茅斯改胜1助", score="终场阿2-1伯恩茅斯｜模式:先丢再翻｜林越官方:+0球+1助｜史实负改胜", post="可补：伯恩茅斯主帅半句", lisa="无", sms="无"),
    105: dict(pl=(1, 0, 1), all=(1, 0, 1), contrib="英超主场水晶宫4-1·1助不进球", score="终场阿4-1水晶宫｜模式:本方先下手数据压场｜林越官方:+0球+1助｜后点已在利物浦Ch72兑现｜本场禁再写远端第二落点", lisa="无", sms="无"),
    106: dict(contrib="联赛杯半决赛主切尔西·上半胶着", score="联赛杯半决赛主切尔西进行中｜尚未完赛｜禁斯坦福桥复读", lisa="无", sms="无"),
    107: dict(all=(1, 0, 1), contrib="联赛杯半决赛主切尔西2-1晋级", score="终场阿2-1切尔西｜模式:最后十分钟拉长｜林越官方全赛事+1助（不计英超）｜晋级决赛", post="温格短评晋级", lisa="无", sms="无", mate="更衣室勿请客记账"),
    108: dict(pl=(1, 0, 1), all=(1, 0, 1), contrib="英超客场斯旺西改胜1助；桑切斯流言", score="终场阿2-1斯旺西｜模式:本方先下手｜林越官方:+0球+1助｜史实负改胜", mate="桑切斯要走流言", lisa="无", sms="无"),
    109: dict(idn="组织核", contrib="冬窗：桑切斯去曼联；姆希塔良来", score="—｜无正式比赛（冬窗）", mate="更衣室短·球必须由他分", lisa="无", sms="无"),
    110: dict(
        ov=81, idn="组织核",
        contrib="奥巴梅扬加盟训练；B拉姆塞·门前推射",
        score="—｜无正式比赛（发卡）",
        skill="B「拉姆塞·门前推射」",
        delta="B拉姆塞·门前推射；射门59→64；门前冷静58→64；无球跑位74→78",
        attrs={"射门": 64, "门前冷静": 64, "无球跑位": 78},
        lisa="无", sms="无",
    ),
    111: dict(pl=(1, 0, 1), all=(1, 0, 1), laca=1, contrib="英超主场埃弗顿5-1·奥巴亮相·1助", score="终场阿5-1埃弗顿｜模式:本方先下手｜林越官方:+0球+1助｜奥巴可进球；拉姆塞卡可兑现一脚", lisa="催睡/别加练到天黑", sms="无"),
    112: dict(contrib="英超客场热刺·先落后被贴防", score="热刺客场进行中｜模式:先丢（学A116）｜尚未完赛｜史实0-1改写铺垫", pre="热刺球员可嘲一句", fan="德比场外对骂短采（勿狗仔同场）", lisa="无", sms="无"),
    113: dict(pl=(1, 0, 1), all=(1, 0, 1), contrib="热刺下半2-1德比打脸", score="终场阿2-1热刺｜模式:先丢再翻｜林越官方:+0球+1助｜史实负改胜", post="波帅不服半句", lisa="无", sms="有｜客场回一句"),
    114: dict(all=(1, 0, 1), contrib="欧联主场厄斯特松3-0", score="终场阿3-0厄斯特松｜模式:本方先下手｜林越官方全赛事+1助｜可轮换", pre="温格/博尔德拦加练", lisa="无", sms="无"),
    115: dict(all=(1, 0, 0), contrib="欧联客场厄斯特松1-2总比分出线", score="终场厄斯特松2-1阿｜总比分出线｜模式:轮换客场｜林越可70′后上场｜官方:+0", fan="★欧战客场D类华国旗点缀", lisa="无", sms="无"),
    116: dict(contrib="温布利战前：瓜帅/德布劳内", score="—｜联赛杯决赛战前｜无正式比分", pre="媒体新法布雷加斯vs宇宙队", fan="温布利外国球迷尖叫（B类）", lisa="无", sms="无"),
    117: dict(contrib="温布利开场被压先丢", score="温布利进行中｜模式:强敌先压｜先丢｜禁卸坎特复读", lisa="无", sms="无"),
    118: dict(contrib="温布利再丢；中场温格只改一句", score="温布利进行中｜再丢｜半场布置：别对攻对冲", lisa="无", sms="无"),
    119: dict(contrib="下半抢体面仍落后", score="温布利进行中｜可有威胁球｜比分仍0-2或0-3", lisa="无", sms="无"),
    120: dict(all=(1, 0, 0), contrib="终场0-3惜败；瓜帅不轻视；温格联赛还在", score="终场曼城3-0阿｜模式:虽败犹荣惜败｜林越官方:+0｜默认0-3勿改赢", post="瓜帅不轻视；温格：联赛还在", lisa="心疼一句（禁交片）", sms="无"),
    121: dict(contrib="英超主场曼城·先被进", score="酋长对曼城进行中｜模式:久守必失先丢｜尚未完赛｜史实0-3改写", pre="瓜帅/费尔南迪尼奥可半句", lisa="无", sms="无"),
    122: dict(contrib="半场：边中结合别跟费尔南迪尼奥抡", score="曼城进行中｜半场布置一句｜比分仍落后", lisa="无", sms="无"),
    123: dict(contrib="扳平·奥巴或拉卡终结", score="曼城进行中｜扳平｜林越最后一传尚未入账到终场行", laca=0, lisa="无", sms="无"),
    124: dict(pl=(1, 0, 1), all=(1, 0, 1), laca=1, contrib="再超2-1争冠转折1助", score="终场阿2-1曼城｜模式:先丢再翻｜林越官方:+0球+1助｜史实0-3改胜｜本卷对曼城再来一次", post="瓜帅认节奏半句", press="禁助攻榜主题会", lisa="无", sms="无"),
    125: dict(contrib="赛后积分榜第一次不像笑话", score="—｜曼城余波无新比分", press="积分榜一闪", lisa="无", sms="无"),
    126: dict(
        pl=(1, 1, 0), all=(1, 1, 0), ov=83,
        contrib="英超客场布赖顿改胜·第7球+A卡索拉·双脚洗球",
        score="终场阿2-0布赖顿｜模式:密集防守破局｜林越官方:+1球+0助｜第7球｜史实负改胜",
        skill="A「卡索拉·双脚洗球」",
        delta="A卡索拉·双脚洗球；弱足60→70；控球80→85；短传85→88；盘带69→73；平衡79→82",
        attrs={"弱足": 70, "控球": 85, "短传": 88, "盘带": 73, "平衡": 82},
        lisa="无", sms="无",
    ),
    127: dict(all=(1, 0, 1), contrib="欧联客场米兰2-0", score="终场米兰0-2阿｜模式:命运战客场｜林越官方全赛事+1助", fan="★米兰客场D类华国旗/留学生", lisa="无", sms="无"),
    128: dict(pl=(1, 0, 0), all=(1, 0, 0), laca=1, contrib="英超主场沃特福德3-0·压场不进球", score="终场阿3-0沃特福德｜模式:本方先下手｜林越官方:+0｜洗球再亮一次即停｜第7球已在布赖顿", lisa="无", sms="无"),
    129: dict(all=(1, 0, 1), contrib="欧联主场米兰3-1出线", score="终场阿3-1米兰｜模式:本方先下手再扩｜林越官方全赛事+1助｜出线", lisa="无", sms="无"),
    130: dict(contrib="★华国友谊赛惨案档威尔士0-6", score="—｜无俱乐部正式比赛（华国空窗）", press="★华国0-6威尔士穿插·体育五套+贴吧", lisa="无", sms="无"),
    131: dict(contrib="空窗训练；温格疲惫一眼", score="—｜无正式比赛（空窗）", lisa="心疼/催睡（勿交片）", sms="无", mate="温格神情疲惫一眼"),
    132: dict(pl=(1, 1, 0), all=(1, 1, 0), contrib="英超主场斯托克3-0·第8球", score="终场阿3-0斯托克｜模式:本方先下手｜林越官方:+1球+0助", lisa="无", sms="无"),
    133: dict(pl=(1, 1, 0), all=(1, 1, 0), contrib="英超主场南安普顿先丢再翻·第9球", score="终场阿3-2南安普顿｜模式:先丢再翻｜林越官方:+1球+0助", lisa="无", sms="无"),
    134: dict(pl=(1, 0, 0), all=(1, 0, 0), contrib="英超客场纽卡改胜", score="终场阿2-1纽卡｜模式:高压消耗｜林越官方:+0｜史实负改胜", lisa="无", sms="无"),
    135: dict(contrib="换气：积分榜/奥巴金靴配菜", score="—｜无正式比赛（换气）", press="积分榜一闪", lisa="无", sms="无"),
    136: dict(contrib="欧联中央陆军前瞻；拦加练", score="—｜无正式比赛（前瞻）", pre="温格/博尔德拦加练", lisa="无", sms="无"),
    137: dict(all=(1, 0, 1), contrib="欧联主场中央陆军4-1", score="终场阿4-1中央陆军｜模式:本方先下手｜林越官方全赛事+1助", lisa="无", sms="无"),
    138: dict(all=(1, 0, 0), contrib="欧联客场2-2出线", score="终场中央陆军2-2阿｜总比分出线｜林越官方:+0", fan="★东欧客场D类华国旗", lisa="无", sms="无"),
    139: dict(pl=(1, 1, 0), all=(1, 1, 0), contrib="英超主场西汉姆4-1·第10球", score="终场阿4-1西汉姆｜模式:数据压场｜林越官方:+1球+0助", lisa="无", sms="无"),
    140: dict(contrib="公敌期：对面点名防他·改洗球倒边", score="—｜无正式比赛（公敌铺垫）", press="对手放话防旧招", lisa="无", sms="无"),
    141: dict(contrib="欧联半决赛主场马竞1-1·先闷", score="欧联半决赛主马竞进行中｜模式:命运战先闷", pre="可补：西蒙尼半句", lisa="无", sms="无"),
    142: dict(all=(1, 0, 0), contrib="主场马竞1-1胶着收场", score="终场阿1-1马竞｜模式:命运战闷平｜林越官方:+0", lisa="无", sms="无"),
    143: dict(all=(1, 0, 0), contrib="客场0-1出局；欧冠遗憾落地", score="终场马竞1-0阿｜模式:虽败犹荣淘汰｜总比分出局｜林越官方:+0", post="温格摘眼镜不演讲", fan="★马德里客场D类", lisa="无", sms="无"),
    144: dict(contrib="余波：想踢欧冠的念头写清仍不说走", score="—｜无正式比赛（欧联余波）", lisa="无", sms="无"),
    145: dict(contrib="丽莎不问战术问累不累", score="—｜无正式比赛（女主）", lisa="问累不累（学A190问人）", sms="无"),
    146: dict(contrib="英超客场曼联战前；桑切斯对面", score="—｜老特拉福德战前", pre="穆帅/桑切斯可嘴硬", fan="机场/酒店狗仔（C类）", lisa="无", sms="无"),
    147: dict(contrib="老特拉福德上半", score="曼联客场进行中｜尚未完赛｜禁斯坦福桥复读", lisa="无", sms="无"),
    148: dict(pl=(1, 0, 1), all=(1, 0, 1), contrib="下半2-1；1助打脸只会喂饼", score="终场阿2-1曼联｜模式:先丢再翻或对攻收胜｜林越官方:+0球+1助｜史实负改胜｜英超助攻→30", post="穆帅嘴硬", lisa="无", sms="无"),
    149: dict(contrib="曼联余波混合区短", score="—｜无正式比赛（余波）", press="混合区短", lisa="无", sms="无"),
    150: dict(pl=(1, 1, 0), all=(1, 1, 0), contrib="英超主场伯恩利5-0·第11球", score="终场阿5-0伯恩利｜模式:数据压场｜林越官方:+1球+0助｜英超11球到位", lisa="无", sms="无"),
    151: dict(contrib="积分榜：争冠能看见仍未锁", score="—｜无正式比赛（积分）", press="积分榜一闪禁封王", lisa="无", sms="无"),
    152: dict(pl=(1, 0, 0), all=(1, 0, 0), contrib="英超客场莱斯特可负", score="终场莱斯特3-1阿｜模式:虽败犹荣可负｜林越官方:+0｜不到最后不定", post="温格不骂人", lisa="无", sms="无"),
    153: dict(contrib="负场更衣室；一场一场拿", score="—｜无正式比赛（更衣室）", mate="温格：后面还得一场一场拿", lisa="无", sms="无"),
    154: dict(contrib="积分榜曼城还在赢；不是哈德斯当场", score="—｜无正式比赛（积分焦灼）", press="曼城同步赛果标题一闪", lisa="无", sms="无"),
    155: dict(contrib="训练短；默特萨克递战术板一句", score="—｜无正式比赛（训练）", mate="默特萨克战术板一句（不写口号）", lisa="无", sms="无"),
    156: dict(contrib="温格留任/退役传闻；他当没看见", score="—｜无正式比赛（传闻）", press="温格去留传闻", lisa="无", sms="无"),
    157: dict(contrib="皇马球探看台一眼", score="—｜无正式比赛（询价暗线）", press="学A94记者堆·禁本人谈判", lisa="无", sms="无"),
    158: dict(contrib="商务经理挡询价先踢完这个赛季", score="—｜无正式比赛（商务）", ad="商务经理挡询价", lisa="无", sms="无"),
    159: dict(contrib="丽莎带出门吃饭不看榜", score="—｜无正式比赛（约饭）", fan="★约会狗仔餐厅闪光灯（C1）", lisa="当面吃饭不看榜", sms="无"),
    160: dict(contrib="锁分奔跑过渡（禁发明额外联赛）", score="—｜无正式比赛（过渡）｜禁止发明第39场英超", lisa="无", sms="无"),
    161: dict(contrib="短刀：皇马询价见报一闪", score="—｜短刀换气", press="皇马询价标题一闪", lisa="无", sms="无"),
    162: dict(contrib="短刀：商务再挡一句", score="—｜短刀换气", ad="先踢完这个赛季", lisa="无", sms="无"),
    163: dict(contrib="锁分训练/看片·无新联赛", score="—｜无正式比赛（锁分）", lisa="无", sms="无"),
    164: dict(contrib="公敌余波：三人防他改倒边", score="—｜无正式比赛", lisa="无", sms="无"),
    165: dict(contrib="短刀换气：拉卡金靴配菜一句", score="—｜短刀换气", press="拉卡金靴配菜勿开会", lisa="无", sms="无"),
    166: dict(contrib="锁分：曼城同步赛果旁白", score="—｜无正式比赛", press="曼城赛果标题一闪", lisa="无", sms="无"),
    167: dict(contrib="训练。禁双核开会", score="—｜无正式比赛（训练）", lisa="无", sms="无"),
    168: dict(contrib="温格疲惫一眼再闪", score="—｜无正式比赛", mate="温格疲惫", lisa="无", sms="无"),
    169: dict(contrib="锁分过渡", score="—｜无正式比赛", lisa="无", sms="无"),
    170: dict(idn="助攻王", contrib="英超助攻王数学已在Ch148锁定；解说急他不急", score="—｜无新比赛｜助攻30已入账Ch148", press="学A200纪录焦虑归解说", lisa="无", sms="无"),
    171: dict(contrib="公敌：对面三人防他洗球倒边", score="—｜无正式比赛", lisa="无", sms="无"),
    172: dict(contrib="丽莎裙带审视一句；她软他嘴笨", score="—｜无正式比赛（裙带）", press="记者拍照裙带", lisa="裙带软压力不撕", sms="无"),
    173: dict(contrib="温格单独留下踢完这场再说以后", score="—｜无正式比赛", mate="温格：踢完这场再说以后", lisa="无", sms="无"),
    174: dict(idn="助攻王", contrib="助攻王回扣一句即可勿开会", score="—｜无新比赛", lisa="无", sms="无"),
    175: dict(contrib="积分未锁焦灼", score="—｜无正式比赛", press="积分榜一闪", lisa="无", sms="无"),
    176: dict(contrib="锁分训练", score="—｜无正式比赛", lisa="无", sms="无"),
    177: dict(contrib="短刀：华国世界杯预热勿写成参赛", score="—｜短刀｜华国未出线观赛预热", press="世界杯抽签/热身一闪", lisa="无", sms="无"),
    178: dict(contrib="锁分过渡", score="—｜无正式比赛", lisa="无", sms="无"),
    179: dict(contrib="温格去留再闪他当没看见", score="—｜无正式比赛", press="去留传闻", lisa="无", sms="无"),
    180: dict(contrib="短刀换气", score="—｜短刀换气", lisa="无", sms="无"),
    181: dict(contrib="为融合腾一场大战的战前气氛", score="—｜无正式比赛（战前气氛）", lisa="无", sms="无"),
    182: dict(contrib="锁分关键训练赛/看片", score="—｜无正式比赛", lisa="无", sms="无"),
    183: dict(contrib="融合前独处铺垫（尚未叮）", score="—｜无正式比赛", lisa="无", sms="无"),
    184: dict(
        ov=85,
        contrib="SSS法布雷加斯·全场导演融合直发",
        score="—｜硬仗赛后独处发卡｜无新官方场次（若并进锁分战则出场已在上场记）",
        skill="SSS「法布雷加斯·全场导演」",
        delta="SSS融合；直塞88→94；长传82→88；传中72→78；视野93→96；球商93→96；预判91→94",
        attrs={"直塞": 94, "长传": 88, "传中": 78, "视野": 96, "球商": 96, "预判": 94},
        lisa="无", sms="无",
    ),
    185: dict(contrib="下场联赛体感：球在该在的地方（若无剩余联赛则训练赛）", score="—｜融合后体感｜优先并进已有锁分场勿发明联赛", lisa="无", sms="无"),
    186: dict(contrib="对手放话过时；打脸用球不开会", score="—｜无正式比赛或并进上场", lisa="无", sms="无"),
    187: dict(contrib="温格赛后：这就是我看见的那个孩子", score="—｜无正式比赛", post="温格一句即可", lisa="无", sms="无"),
    188: dict(contrib="皇马询价见报；他不回", score="—｜无正式比赛", press="皇马询价见报", lisa="无", sms="无"),
    189: dict(contrib="丽莎：你走不走？踢完再说", score="—｜无正式比赛（女主）", lisa="问走不走；他答踢完再说", sms="无"),
    190: dict(contrib="大赛我行不行问丽莎不是问热图", score="—｜无正式比赛（学A190）", lisa="我行不行问人", sms="无"),
    191: dict(contrib="哈德斯前准备", score="—｜夺冠战前", lisa="无", sms="无"),
    192: dict(contrib="哈德斯前看片/训练", score="—｜夺冠战前", lisa="无", sms="无"),
    193: dict(contrib="大巴客场哈德斯", score="—｜夺冠战前大巴", lisa="无", sms="有｜客场回我"),
    194: dict(contrib="上场前：一场定乾坤", score="—｜夺冠战前更衣室", mate="温格不演讲只点名", lisa="无", sms="无"),
    195: dict(contrib="客场哈德斯开场沉闷0-0", score="哈德斯客场进行中｜模式:争冠先闷｜半场0-0", fan="客队看台沉默为主", lisa="摄像区无对白", sms="无"),
    196: dict(contrib="破局；林越最后一传或造点", score="哈德斯进行中｜破局1-0｜尚未哨响", lisa="无", sms="无"),
    197: dict(pl=(1, 0, 0), all=(1, 0, 0), laca=1, idn="英超冠军", contrib="终场1-0夺冠", score="终场哈德斯0-1阿｜模式:客场锁冠｜林越官方:+0（最后一传已在Ch196场面）｜英超35/11/30", post="温格不演讲", press="国内解说比他更急", lisa="无", sms="无"),
    198: dict(idn="英超冠军", contrib="更衣室；默特萨克：他终于可以放下了", score="—｜夺冠余波更衣室", mate="默特萨克看温格背影", lisa="无", sms="无"),
    199: dict(idn="英超冠军", contrib="发布会温格去留意向；★世界杯观赛半页", score="—｜无正式比赛（谢幕+世界杯观赛）", post="温格去留意向可露头", press="★华国未出线世界杯观赛半页", lisa="无", sms="无"),
    200: dict(
        ov=87, idn="英超冠军",
        contrib="独处随机属性大包；综合87；皇马钩子",
        score="—｜夺冠夜独处结算｜无新比赛",
        skill="随机属性提升（禁箱、禁抗压）",
        delta="随机大包；速度74→78；爆发74→78；力量67→72；身体对抗67→72；拦截61→66；恢复84→88；综合85→87",
        attrs={"速度": 78, "爆发": 78, "力量": 72, "身体对抗": 72, "拦截": 66, "恢复": 88},
        lisa="短信未读或已回·锁屏", sms="可有｜一句未说满",
    ),
}


def fmt_stat(app, g, a):
    return f"{app}/{g}/{a}"


def build_rows():
    pl = [19, 6, 23]
    al = [24, 6, 24]
    laca = 20
    ov = 80
    idn = "New Fabregas"
    attr = deepcopy(BASE_ATTR)
    rank = "第1"
    rows = []
    for ch in range(93, 201):
        spec = CHAPTERS.get(ch)
        if spec is None:
            raise SystemExit(f"缺章 {ch}")
        ov_before = ov
        attr_before = deepcopy(attr)
        if spec.get("idn"):
            idn = spec["idn"]
        if spec.get("attrs"):
            attr.update(spec["attrs"])
        if spec.get("ov") is not None:
            ov = spec["ov"]
        if spec.get("pl"):
            da, dg, dast = spec["pl"]
            pl[0] += da
            pl[1] += dg
            pl[2] += dast
        if spec.get("all"):
            da, dg, dast = spec["all"]
            al[0] += da
            al[1] += dg
            al[2] += dast
        if spec.get("laca"):
            laca += spec["laca"]
        if ch >= 170:
            rank = "第1·锁定"
        ov_cell = f"{ov_before}→{ov}" if ov != ov_before else str(ov)
        delta_bits = []
        for k in ATTR_KEYS:
            if attr[k] != attr_before[k]:
                delta_bits.append(f"{k}{attr_before[k]}→{attr[k]}")
        delta = spec.get("delta") or ("；".join(delta_bits) if delta_bits else "—")
        row = {
            "章": str(ch),
            "综合": ov_cell,
            "英超(场/进/助)": fmt_stat(*pl),
            "全赛事(场/进/助)": fmt_stat(*al),
            "助攻榜": rank,
            "拉卡英超进球": str(laca),
            "身份": idn,
            "本场贡献": spec["contrib"],
            "比分过程": spec["score"],
            "技能/奖励": spec.get("skill", "—"),
            "本章属性Δ": delta,
            "赛前发布会": spec.get("pre", ""),
            "赛后发布会": spec.get("post", ""),
            "记者采访": spec.get("press", ""),
            "广告代言": spec.get("ad", ""),
            "球迷场外": spec.get("fan", ""),
            "配角日常": spec.get("mate", ""),
            "女主互动": spec.get("lisa", "无"),
            "女主短信": spec.get("sms", "无"),
        }
        row.update({k: str(attr[k]) for k in ATTR_KEYS})
        rows.append([row[h] for h in HEADERS])
    # 终检
    last = dict(zip(HEADERS, rows[-1]))
    assert last["英超(场/进/助)"] == "35/11/30", last["英超(场/进/助)"]
    assert last["综合"] == "85→87", last["综合"]
    assert last["心理抗压"] == "81", last["心理抗压"]
    assert last["直塞"] == "94", last["直塞"]
    assert last["速度"] == "78", last["速度"]
    return rows


def write_csv(rows):
    with CSV_PATH.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(HEADERS)
        w.writerows(rows)


def append_vol1_ch91_92():
    """正文已写 Ch91–92，补进卷一表末，避免口令只读到 Ch90。"""
    if not VOL1_CSV.exists():
        return
    text = VOL1_CSV.read_text(encoding="utf-8-sig")
    if "\n91," in text or text.startswith("91,"):
        return
    # 沿用 Ch90 属性列，覆盖抗压81、综合78；Ch92 写入六跳与 19/6/23
    ch90 = None
    with VOL1_CSV.open(encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        vol1_headers = r.fieldnames
        for row in r:
            if row["章"] == "90":
                ch90 = row
    if not ch90 or not vol1_headers:
        return
    a91 = dict(ch90)
    a91.update({
        "章": "91",
        "综合": "78",
        "英超(场/进/助)": "19/6/23",
        "全赛事(场/进/助)": "24/6/24",
        "拉卡英超进球": "20",
        "身份": "New Fabregas",
        "本场贡献": "未来直塞助拉卡绝杀·3-2（终场哨未响）",
        "比分过程": "进行中｜阿3-2切尔西｜模式:绝杀反超｜林越本场第三助｜真账英超19/6/23待Ch92哨响入账",
        "技能/奖励": "—",
        "本章属性Δ": "—",
        "赛后发布会": "",
        "记者采访": "",
        "女主互动": "摄像区挥手无对白",
        "女主短信": "无",
        "心理抗压": "81",
        "配角日常": "拉卡绝杀庆祝",
    })
    a92 = dict(a91)
    a92.update({
        "章": "92",
        "综合": "78→80",
        "本场贡献": "终场3-2；New Fabregas；随机六项（禁抗压）",
        "比分过程": "终场阿3-2切尔西｜模式:五次易手对攻收绝杀｜林越官方本场+0球+3助｜真账英超19/6/23",
        "技能/奖励": "随机属性提升（禁箱）",
        "本章属性Δ": "头球46→48；抢断55→57；防守站位59→61；盘带67→69；体能73→76；直塞86→88；综合78→80",
        "赛后发布会": "温格认封号；孔蒂嘴硬",
        "记者采访": "周启明+艾米混合区",
        "广告代言": "商务经理：耐克加价意向",
        "球迷场外": "应援牌喊名字·不签名",
        "配角日常": "小法擦肩沉默（未写混合区离开）",
        "女主互动": "通道心疼一句",
        "女主短信": "无",
        "头球": "48",
        "抢断": "57",
        "防守站位": "61",
        "盘带": "69",
        "体能": "76",
        "直塞": "88",
        "心理抗压": "81",
    })
    with VOL1_CSV.open("a", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=vol1_headers, extrasaction="ignore")
        w.writerow(a91)
        w.writerow(a92)


def main():
    rows = build_rows()
    write_csv(rows)
    append_vol1_ch91_92()
    print(f"wrote {CSV_PATH} ({len(rows)} rows)")
    print("vol1 Ch91-92 appended if missing")


if __name__ == "__main__":
    main()

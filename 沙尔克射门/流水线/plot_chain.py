# -*- coding: utf-8 -*-
"""Continuous plot-function chain for the active off-pitch window.

Walks 《满级传球》 forward from the last borrowed line. A chapter with no
scene card is read from the novel. UNREAD is not an exclusion. Replacement
search runs one query per function that is actually in the source, then
checks Deep Scene Library cards and the other novels' text.

  py -3 流水线/plot_chain.py --self-test
  py -3 流水线/plot_chain.py --report 流水线/logs/回归_68-76_剧情链.txt

Does not write novel text or PART B.
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOVEL = ROOT / "参考文章" / "满级传球的我，梅西C罗馋哭了.txt"
sys.path.insert(0, str(ROOT / "流水线"))
import function_search  # noqa: E402

AFTER_LINE = 6824

# read: FULL means the cited span is the whole chapter.
# PARTIAL means only `evidence` was read; the rest stays open.
# UNREAD means the chapter was not used as evidence and is not excluded.
# book: READ_* requires read==FULL. PARTIAL_OPEN and UNREAD_NOT_EXCLUDED do not close the chapter.
RECORDS = [
    {
        "n": 32, "title": "进入主力！德丙第二轮袭来", "span": "L6859–L7067", "read": "FULL",
        "evidence": "L6859–L7067",
        "events": "黑笔记本点名；原来的人失去位置；他拿到首发背心；教练要求球从他脚下走；被换下的人嫉妒但不敢表现；另一边直播间搭好，解说担心他扛不住下黑脚。",
        "function": "选拔地位变了，下一场的踢法改成围绕他。",
        "interaction": "助手念名字，他上前领背心，教练连着布置边路和前锋。",
        "reading_chain": "叫停加练之后的下一个训练日，直接进入名单。",
        "carry": "后面整场球都从这次点名开始。",
        "book": "READ_DEFER_MATCH",
        "why": "会公布下一场名单并改踢法。第5场还没到，空窗不写。功能留着，不删。",
    },
    {
        "n": 33, "title": "炎国的第一次德丙转播！苏白要火？", "span": "L7068–L7278", "read": "FULL",
        "evidence": "L7068–L7278",
        "events": "赛日早晨不早练；食堂后只热身；教练强调对方凶；通道里对方队长瞪人，队友小声提醒；看台上人变多；国内直播间打开；人群里一个包上有曼联队徽的人在看他。",
        "function": "赛日收着练；对手还没开球就已经盯上他；外面有职业眼光的人到了现场。转播合同是已经发生的前提，不是这一章新签的。",
        "interaction": "队友劝他别把自己练脱力；对方队长和他对视；边前卫让他小心那个后腰。",
        "reading_chain": "紧接名单日的第二天，人已经在去球场的路上。",
        "carry": "这个看台上的人会在第35章以后一直记他。",
        "book": "READ_DEFER_MATCH",
        "why": "「别练脱力」和第70章叫停加练重复。看台上的人要有一场正在踢的球才站得住。不另写一份转播合同。",
    },
    {
        "n": 34, "title": "疯狂的比赛，欢迎来到德丙", "span": "L7281–L7467", "read": "FULL",
        "evidence": "L7281–L7467",
        "events": "开球，对方先走边路长传；他第一次拿球，被人从身后撞倒；裁判只吹犯规；对方队长说「欢迎来到德丙」。",
        "function": "新比赛的第一下触球就被身体和嘴一起针对。",
        "interaction": "撞倒、哨响、对方队长留一句，他捂着腰回头。",
        "reading_chain": "通道里的对视在开场变成犯规。",
        "carry": "第35章先写旁人的反应，再丢球。",
        "book": "READ_DEFER_MATCH",
        "why": "这是下一场的开场功能，不拆成训练对话。",
    },
    {
        "n": 35, "title": "技惊四座的油炸丸子", "span": "L7470–L7736", "read": "FULL",
        "evidence": "L7470–L7736",
        "events": "教练骂判罚，看台笑他身体；队友把他拉起来；第七分钟对方头球领先；他让队友改打地面并把球给他；第一次组织就被两人夹击，他从两人中间过掉；看台上那个人瞪大了眼。",
        "function": "落后之后他改要球的方式；外面的人从旁观变成被这一下震住。",
        "interaction": "队友问没事吧；他回头要地面球；解说担心他被夹击。",
        "reading_chain": "接第34章那一下撞人，先质疑，再丢球，再由他要球。",
        "carry": "第36章从这次过人直接写到助攻。",
        "book": "READ_DEFER_MATCH",
        "why": "比分、丢球和过人都属于下一场，不提前开赛。",
    },
    {
        "n": 36, "title": "疯狂的外脚背彩虹传球，苏白征服沙尔克", "span": "L7741–L7926", "read": "FULL",
        "evidence": "L7741–L7926",
        "events": "助攻扳平；队友围上来抱他；看台和直播重新估价，有人说一线队不拿会被别人挖走；背包上有曼联标记的人在笔记本写下技术、视野、传球，然后坐下继续看。",
        "function": "一场表现之后，职业眼光的人开始给他建档。还没有报价，俱乐部也还没反应，他自己还不知道。",
        "interaction": "进球者先跑向他；本凯希抱住他；看台上的人只写字，不跟他说话。",
        "reading_chain": "第35章瞪大眼之后，这一脚让他打开笔记本。",
        "carry": "第37章他会离开看台打电话。",
        "book": "READ_DEFER_MATCH",
        "why": "建档的前提是这场球。不把「会被挖走」写成转会。功能留在下一场之后。",
    },
    {
        "n": 37, "title": "真正的天才", "span": "L7930–L8167", "read": "FULL",
        "evidence": "L7930–L8167",
        "events": "对方后腰看了看时间，准备再找他；他又助攻反超；队友把他抱起来；看台上的人走到通道里打电话：视野和传球练不出来，十七岁，曼联需要他。",
        "function": "外界关注升级成「有俱乐部需要他」。电话打给别人，主角不在场，也还不用选择。",
        "interaction": "进球后的拥抱；电话只有来看球的人开口，没有俱乐部回电话。",
        "reading_chain": "笔记本记完，下一脚助攻之后才打电话。",
        "carry": "原俱乐部的反应要到第42章才出现。",
        "book": "READ_UNSUITABLE",
        "why": "电话里的曼联和「需要他」是未批准的报价方向。关注本身不删，但这一步还拴在这场球上。",
    },
    {
        "n": 38, "title": "疯狂的马格德堡！苏白单挑大梁？", "span": "L8171–L8444", "read": "FULL",
        "evidence": "L8171–L8444",
        "events": "半场对方教练下令盯死他、下脚狠一点；下半场连续犯规；配合他的人受伤被换下；主帅骂裁判吃到红牌；进攻都落到他一个人身上。",
        "function": "对手改成专门针对他；身边能配合的人和场边教练同时不在。",
        "interaction": "客队更衣室的布置是对着队员说的；场上推搡、两张黄牌、教练对第四官员喊。",
        "reading_chain": "领先之后对方才改盯人，不是开场就写好的。",
        "carry": "第39章他在没人信的情况下还要球。",
        "book": "READ_UNSUITABLE",
        "why": "主帅红牌不进本书，加列戈继续带队。受伤不进本书。针对可以留给以后的比赛，不在空窗单写。",
    },
    {
        "n": 39, "title": "疯狂的马格德堡，苏白的反击", "span": "L8448–L8687", "read": "FULL",
        "evidence": "L8448–L8687",
        "events": "球队一度没有进攻；对方扳平；他让前场只管跑，队友不信；他被铲倒后爬起来自己带球；跳过铲抢时用膝盖跪断对方队长的脚踝。",
        "function": "孤立时他还要球。后面那一下是故意重伤对手。",
        "interaction": "他喊三位队友，对方先铲他，裁判给黄牌，队友上前问，他摇头。",
        "reading_chain": "第38章人被换下、教练被罚下之后，比分才被扳平。",
        "carry": "第40章从担架和红牌接着写，并让球探把评价收到最高。",
        "book": "READ_UNSUITABLE",
        "why": "故意跪断脚踝不迁移，也不找一个「聪明犯规」来替换。要球这一下仍属于比赛。",
    },
    {
        "n": 40, "title": "曼联一定要得到他", "span": "L8691–L8884", "read": "FULL",
        "evidence": "L8691–L8884",
        "events": "对方队长发现他站了起来；红牌、担架；任意球助攻再领先；球探在笔记本写下大师级，提前离场，认定曼联一定要得到他。",
        "function": "关注收成一个决定，但决定发生在看台上，主角仍不知情。",
        "interaction": "队医按住伤者；他不跟球探讨价，只看见进球。",
        "reading_chain": "第39章两人都倒地之后，先处理伤和牌，再写进球，最后才是球探离场。",
        "carry": "俱乐部的电话在终场和医院之后。",
        "book": "READ_UNSUITABLE",
        "why": "曼联、红牌和重伤都不进书。看台上的决定不删，只是现在没有这场球，不能单独搬到第70章后面。",
    },
    {
        "n": 41, "title": "马加特急了，曼联球探也慌了", "span": "L8888–L9108", "read": "PARTIAL",
        "evidence": "L8888–L8926",
        "events": "已读：终场3比2；核心队友进医院；韧带两周；教练最急，因为新踢法只跟这个人合得来。L8927–L9108尚未读完。",
        "function": "已读部分是搭档短时间不能一起踢。标题里的球探慌了，落在还没读的后半章。",
        "interaction": "教练问医生，医生回答两周。",
        "reading_chain": "哨响之后先去医院，不是直接去谈转会。",
        "carry": "后半章未读，不能当成已经排除。",
        "book": "PARTIAL_OPEN",
        "why": "已读的伤病不进书。武磊征召是更后面、另一原因的「人暂时不在」，不能拿来填这半章没读的内容。",
    },
    {
        "n": 42, "title": "摊牌了，我是个天才球员", "span": "L9109–L9377", "read": "PARTIAL",
        "evidence": "L9109–L9293",
        "events": "已读：他正和球探坐在一起；青年队教练来电说一线队主帅要见他；他瞒着自己在和谁谈；助手抢过电话，说知道他在和曼联谈，先别下结论；球探说只有曼联配得上他；主帅问曼联给了什么，答案是加薪到三千、跟一线队训练、杯赛先上；主帅让他拒绝，并答应调入一线队。L9294–L9377尚未读完。",
        "function": "这一段同时有：外界已经当面来谈；原俱乐部立刻反应；他必须选择；对方给出了价码和上场承诺。",
        "interaction": "电话被抢走，办公室对视，主帅问承诺，他当即打电话拒绝。",
        "reading_chain": "看台上的决定落地之后，俱乐部才找他。",
        "carry": "第43章开头是球探接到拒绝。未读的章尾不排除。",
        "book": "PARTIAL_OPEN",
        "why": "价码、曼联、调上一线队都不进书。他已经在一线队。功能不删，见下面的替换检索。",
    },
    {
        "n": 43, "title": "一线队报道！这就要玩德甲了？", "span": "L9378–L9646", "read": "PARTIAL",
        "evidence": "L9378–L9455",
        "events": "已读：球探接到拒绝，咖啡还热，人呆住；旁白说他靠这次接触混进了一线队；转播的人回国做节目。L9456–L9646尚未读完。",
        "function": "选择完成。后续的一线队报到还没读完，不能整章排除。",
        "interaction": "电话拒绝，球探没有对上话，只有呆坐。",
        "reading_chain": "接第42章那通拒绝电话。",
        "carry": "未读部分可能还有报到和舆论，先开着。",
        "book": "PARTIAL_OPEN",
        "why": "拒绝豪门和靠报价混上一线队都不进书。",
    },
    {
        "n": 44, "title": "马加特的战术讲解", "span": "L9647–L9817", "read": "UNREAD",
        "evidence": "无",
        "events": "正文未读。场景卡不能代替这一章。",
        "function": "尚未阅读，不能排除。",
        "interaction": "未知。",
        "reading_chain": "紧接第43章，顺序还在，内容未核。",
        "carry": "不把场景卡里的进门当成已经核对过的换帅。",
        "book": "UNREAD_NOT_EXCLUDED",
        "why": "本书不换帅。未读不能用来证明这一章没有别的功能。",
    },
    {
        "n": 45, "title": "天下足球top10？这是嘛情况？", "span": "L9818–L10030", "read": "UNREAD",
        "evidence": "无", "events": "正文未读。", "function": "尚未阅读，不能排除。",
        "interaction": "未知。", "reading_chain": "顺序在第44章之后。", "carry": "不沿用旧结论。",
        "book": "UNREAD_NOT_EXCLUDED", "why": "没有逐行读过，不能写成已读不适合。",
    },
    {
        "n": 46, "title": "欺负三哥？苏白可不惯你这臭毛病", "span": "L10031–L10273", "read": "UNREAD",
        "evidence": "无", "events": "正文未读。", "function": "尚未阅读，不能排除。",
        "interaction": "未知。", "reading_chain": "顺序在第45章之后。", "carry": "不沿用旧结论。",
        "book": "UNREAD_NOT_EXCLUDED", "why": "没有逐行读过，不能写成已读不适合。",
    },
    {
        "n": 47, "title": "丹尼尔：谁能比我惨啊", "span": "L10274–L10522", "read": "UNREAD",
        "evidence": "无", "events": "正文未读。", "function": "尚未阅读，不能排除。",
        "interaction": "未知。", "reading_chain": "顺序在第46章之后。", "carry": "不沿用旧结论。",
        "book": "UNREAD_NOT_EXCLUDED", "why": "没有逐行读过，不能写成已读不适合。",
    },
    {
        "n": 48, "title": "处子秀即将到来？娇羞的三哥", "span": "L10523–L10743", "read": "UNREAD",
        "evidence": "无", "events": "正文未读。", "function": "尚未阅读，不能排除。",
        "interaction": "未知。", "reading_chain": "顺序在第47章之后。", "carry": "不沿用旧结论。",
        "book": "UNREAD_NOT_EXCLUDED", "why": "没有逐行读过，不能写成已读不适合。",
    },
    {
        "n": 49, "title": "炎国双子星时代降临？", "span": "L10744–L10942", "read": "UNREAD",
        "evidence": "无", "events": "正文未读。", "function": "尚未阅读，不能排除。",
        "interaction": "未知。", "reading_chain": "顺序在第48章之后。", "carry": "不沿用旧结论。",
        "book": "UNREAD_NOT_EXCLUDED", "why": "没有逐行读过，不能写成已读不适合。",
    },
    {
        "n": 50, "title": "夸张的完美搭档卡片", "span": "L10943–L11193", "read": "UNREAD",
        "evidence": "无", "events": "正文未读。场景库在这一章结束，不是阅读的永久边界。",
        "function": "尚未阅读，不能排除。",
        "interaction": "未知。", "reading_chain": "第49章之后。", "carry": "第51章开头已另读，系统比赛不推进本书。",
        "book": "UNREAD_NOT_EXCLUDED", "why": "库的边界不能当成后面没有剧情。",
    },
    {
        "n": 51, "title": "闪电战？开场29秒就进球？", "span": "L11194起", "read": "PARTIAL",
        "evidence": "L11194–L11232",
        "events": "已读开头是系统卡片加成后的比赛。后面尚未读完。",
        "function": "下一场仍是比赛。系统不进这几章。",
        "interaction": "对手上抢，切断传球路线。",
        "reading_chain": "第50章之后比赛还在继续。",
        "carry": "未读完，不排除，也不写进第71—76章。",
        "book": "PARTIAL_OPEN",
        "why": "只证明阅读没有停在第50章。没有作者确认，不往本书后面推。",
    },
]

CLOSED = {"READ_DEFER_MATCH", "READ_UNSUITABLE"}
QUERIES = ["球探", "广告", "代言", "经纪人"]
OTHER_NOVELS = [
    ("点满", ROOT / "参考文章" / "开局点满球王属性，梅西惊呆了.txt"),
    ("天才中场", ROOT / "参考文章" / "天才中场，我入西班牙带飞世界杯.txt"),
    ("球盲太子", ROOT / "参考文章" / "足球球盲太子开局梭哈长传.txt"),
    ("国足开除", ROOT / "参考文章" / "足球：国足开除，转身捧起欧洲杯.txt"),
]


def audit(records):
    errors = []
    numbers = [item["n"] for item in records]
    for expected in range(32, 52):
        if expected not in numbers:
            errors.append("missing C%d" % expected)
    for item in records:
        if item["read"] != "FULL" and item["book"] in CLOSED:
            errors.append("C%d %s cannot be closed" % (item["n"], item["read"]))
        if item["read"] == "UNREAD" and item["book"] != "UNREAD_NOT_EXCLUDED":
            errors.append("C%d unread has a verdict" % item["n"])
        if item["read"] == "UNREAD" and "尚未阅读" not in item["function"]:
            errors.append("C%d unread wording" % item["n"])
    return errors


def library_hits(query):
    rows = []
    for score, scene, matched, reasons in function_search.search(query, 6, ["女主", "父母"]):
        library = scene.get("_library")
        if library == "C":
            kind = "SOURCE"
        elif reasons:
            kind = "BLOCKED"
        else:
            kind = "CANDIDATE"
        start = scene.get("_start")
        span = "L%s" % start if start else "行号缺失"
        rows.append(
            "%s %s %s %s %s" % (kind, scene.get("scene_id"), library, span, scene.get("core_function") or "功能字段空")
        )
    return rows[:4]


def fulltext_hits(tokens, limit=2):
    found = {token: [] for token in tokens}
    for name, path in OTHER_NOVELS:
        if not path.exists():
            continue
        counts = {token: 0 for token in tokens}
        with path.open(encoding="utf-8") as handle:
            for index, line in enumerate(handle, 1):
                for token in tokens:
                    if counts[token] >= limit:
                        continue
                    if token in line:
                        counts[token] += 1
                        found[token].append("%s L%d" % (name, index))
                if all(counts[token] >= limit for token in tokens):
                    break
    return found


def render():
    lines = [
        "MAIN_REFERENCE 满级传球",
        "CURSOR_AFTER L%d 第31章队友叫停加练" % AFTER_LINE,
        "READ_FULL C32–C40。C41–C43、C51 只读了标明的行。C44–C50 尚未阅读，不能排除。",
        "第50章是场景库边界，不是阅读终点。第52章起这次没有打开，同样不是已排除。",
        "PLOT FUNCTION CHAIN",
        "本书不换帅。大卫·加列戈继续带队。不写马钦。",
        "顺序：主参考下一事件 → 功能 → 本书能否采用 → 替换 → 怎么接上一节 → 怎么接下一节。",
        "",
    ]
    for item in RECORDS:
        lines.append(
            "C%02d %s | %s | %s | %s" % (item["n"], item["span"], item["read"], item["book"], item["title"])
        )
        lines.append("  证据 %s" % item["evidence"])
        lines.append("  事件 %s" % item["events"])
        lines.append("  功能 %s" % item["function"])
        lines.append("  互动 %s" % item["interaction"])
        lines.append("  承接 %s → %s" % (item["reading_chain"], item["carry"]))
        lines.append("  本书 %s" % item["why"])
    lines.append("")
    lines.append("REPLACEMENT_SEARCH 按原文里真实出现的功能分头查，不是只查一个词。")
    lines.append("第42章已读部分拆开的功能：当面来谈；原俱乐部立刻反应；他必须选择；对方给了价码和上场承诺。")
    lines.append("第36—37章还没有这些。那里只有看台建档和一通主角不在场的电话。")
    text_hits = fulltext_hits(QUERIES)
    for query in QUERIES:
        lines.append("QUERY_RUN %s" % query)
        for row in library_hits(query):
            lines.append("  库 " + row)
        lines.append("  原文未审 " + "；".join(text_hits.get(query) or ["无"]))
    lines.extend([
        "核对过的候选，都不拼接。",
        "D33-S1 天才中场 L5754–L5804。实际功能是赛后又一场发布会，记者笑过之后，经纪人收到第一份代言。可迁移的只有「表现之后，外面开始用商业眼光看他」。不能迁移：发布会、华夏代言、经纪人文件、商业价值这句话。它接的是一场刚踢完的球，接不上第70章归队，也和第68—69章专访、第59—61章记者重复。",
        "E17-S2 球盲太子 L4683–L4701。实际功能是队友听说他下午请假去拍广告，拿女模特开玩笑。可迁移的只有更衣室里一句酸。不能迁移：已存在的广告合同、拍摄搭档、女模特。第70章后面没有这份广告，硬接就是另起一件事。",
        "球探检索里的 E38-S1、B47-S1、B07-S1 不采用：主角不在场、没有行号，或只是场上被第三人评价。C42-S1 是原节点，不是替换。",
        "D41-S2 天才中场 L7080–L7086 已核对：经纪人堵在浴室门外报香水高价。可迁移的只有「外面把一份商业要约送到他面前」。不能迁移：爱马仕、高价、香奈儿。它发生在代言已经找上门之后，接不上第70章归队，也不接第42章俱乐部抢电话。",
        "经纪人检索里的 B39-S1、B22-S1 功能字段里是租借和合同条款，不拼接。",
        "不拼接。转会不进书。外界关注留在链上，等下一场有了可看的球再落地。",
        "",
        "方案1 顺着第32—40章这场球。功能全部保留：名单、针对、落后后改打法、看台建档、电话、盯人、再领先后球探做决定。不替换成别的书。本书第71—76章不提前开赛，这段后移到已排的第5场。自然阅读量是一整场，不是六段日常。林浩的变化要到那场球里才发生。和第59—61章、第68—70章不重复，因为那些章没有这场球。不新增事实。第71—76章继续待规划。",
        "方案2 只把外界关注留在原位，不删。原文顺序是第33章人到看台，第35章瞪大眼，第36章写笔记本，第37章打电话，第40章认定要得到他，第42章俱乐部抢电话让他选择。价码和曼联不留。D33 和 E17 查到了，但都接不上第70章，所以不用它们填第73—75章。若作者批准「有人看过巴拉多利德之后向俱乐部问过他，俱乐部只让他留下、不报价」，才有一次谈话。那是新事实，现在不写。没有这场谈话时，关注功能停在下一场之后。",
        "方案3 使用已经授权的武磊征召、离开、看一个进球。它对应第38章和第41章「身边的人暂时不能一起练」，不对应第32章的下一件事。原文的原因是受伤和主帅红牌，本书只用征召，不写伤，不写罚下教练。林浩的变化是一起训练的人不在了。这和第59—61章的休息、领箱、看标题，以及第68—70章的专访、叫停加练，不是同一种回报。自然阅读是三处短场面，装不满六章。第73—75章没有新授权，不填。章号保留，不并。",
        "要作者批准才写：报价、广告、经纪人、新伤、下一场名单、新教练、系统，以及方案2那种「外面有人来问、俱乐部让他表态留下」。",
    ])
    return "\n".join(lines)


def self_test(text):
    errors = audit(RECORDS)
    for number in (34, 35, 36, 37, 38, 39):
        if "C%02d " % number not in text or "FULL" not in text.split("C%02d " % number, 1)[-1][:80]:
            errors.append("chapter %d not marked full" % number)
    if "尚未阅读，不能排除" not in text:
        errors.append("unread not marked open")
    if "C44 " in text and "UNREAD_NOT_EXCLUDED" not in text:
        errors.append("chapter 44 closed")
    for query in QUERIES:
        if "QUERY_RUN %s" % query not in text:
            errors.append("query not run " + query)
    if "D33-S1" not in text or "E17-S2" not in text or "不拼接" not in text:
        errors.append("reviewed replacements missing")
    if "不换帅" not in text or "转会不进书" not in text:
        errors.append("locks missing")
    if "方案1" not in text or "方案3" not in text:
        errors.append("schemes missing")
    if "PLOT FUNCTION CHAIN" not in text:
        errors.append("header missing")
    fake = [{"n": 44, "read": "UNREAD", "book": "READ_UNSUITABLE", "function": "尚未阅读"}]
    # range check needs 32-51; just test the close rule on one altered copy
    altered = [dict(item) for item in RECORDS]
    altered[12]["book"] = "READ_UNSUITABLE"
    if not any("cannot be closed" in err for err in audit(altered)):
        errors.append("audit missed a closed unread chapter")
    if fake and fake[0]["book"] in CLOSED and fake[0]["read"] != "FULL":
        pass
    return errors


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--report", default="")
    args = parser.parse_args()
    problems = audit(RECORDS)
    text = render()
    if args.report:
        Path(args.report).write_text(text, encoding="utf-8")
    print(text)
    if args.self_test:
        problems.extend(self_test(text))
        if problems:
            print("FAIL " + "; ".join(problems))
            return 1
        print("PASS plot_chain_self_test")
    elif problems:
        print("FAIL " + "; ".join(problems))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

import sys
raise SystemExit('RETIRED 2026-11-17: not a writing entry. Use 00_CONTROL/ACTIVE_MANIFEST.md')
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def scene(**kwargs):
    return kwargs


UPDATES = [
    scene(
        scene_id="R05-S002",
        book_id="R05",
        chapter_id="R05-C0004",
        verification="reread",
        location_ref="CHAPTER_MAP R05-C0004 L431-595",
        place="刚装完门的公寓，然后是台风里的快递点和一辆塞满的车",
        people="主角；装门的人；旧关系只在电话里；快递点拉住她的人及其孩子",
        function_tag="窗口在门装完的同一天被风截断",
        cause="她把进入空间的时间留到以后。门和玻璃约在这一天完工",
        action_chain="零点后发现停留时间可以累积；两小时内门和玻璃装完，她发红包压住噪音；旧关系叫她去生日聚会，她下楼却不停；短信把台风改到当晚九点；图书馆的书被她避开摄像头收走，然后拉黑来电；超市看了停车层但没买；租的车逾期退还，她留下现金；想起防寒货卡在快递点，共享单车顶风两公里，翻出包裹后被人拽住，坐上对方的车，孩子坐在她腿上。章末风把街上的人吹得抱住电线杆",
        interaction_chain="师傅担心打孔破坏房子，她坚持。来电温柔，她不进那一户。快递点说可以自取到六点。拉她的人问住哪，她提出付车费",
        conflict="门刚成为安全，预报就提前，真正救命的衣服还在两公里外",
        turn="打车三百人排队没人接。她必须自己去。风大到把人卷起来",
        result="衣服拿到了。天灾在这一章的最后一句才被写成正式开始",
        state_change="从还能在超市里逛，变成抱着包裹坐进陌生车",
        payoff="装门的轻松被当晚九点取消，又被一场两公里的车程救回来",
        reusable="防护完成和关键物资迟到放在同一天。让角色为了一件已经买过的东西重新出门",
        form="电钻、共享单车、堆积的快递、悍马里的孩子、抱住电线杆的人",
        function="把提前的灾难写成一次还没到家的奔波",
        beat="时间可累积、装门、拒绝聚会、预报提前、不在超市买、退车留现金、顶风取件、被拽住、搭车、街头拉开序幕",
        payload={"action": 3, "interaction": 2, "information": 2, "emotion": 2, "decision": 3, "world": 3, "duration": 3, "character": 2},
        chain_steps=[
            "凌晨计时器显示停留时间可以累积。她决定平时不进空间。",
            "她要在风来之前装完门，并取回已经买了但没送到的防寒衣。",
            "门和玻璃两小时装完。聚会电话她直接下楼离开。台风改到当晚九点。超市没有买。租车公司要求提前还车，她留着现金。快递点不送，她骑共享单车两公里，翻出包裹，出门被人卷起来，对方拽住后捎她回去。",
            "师傅提醒会破坏房子。拉她的人说抱着快递不安全，问她住哪。孩子被放到她腿上。",
            "衣服延误是物流弹窗才想起来的。三百人排队没有司机，是她刷新软件才知道。",
            "装门的轻松和预报提前接在一起。取件成功了，街上已经有人抱着杆子喊。",
            "兑现是衣服在手上，人还没回到自己的门。",
            "下一章从回到楼里开始。不要把这场奔波写成已经安全到家。",
        ],
    ),
    scene(
        scene_id="R05-S005",
        book_id="R05",
        chapter_id="R05-C0036",
        verification="reread",
        location_ref="CHAPTER_MAP R05-C0036 L5287-5423。交换条件在下一章开头",
        place="同层屋里。背包里是一叠已经不好花的钱",
        people="主角；劝她弃狗的朋友；沉默到最后才开口的邻居",
        function_tag="钱必须在作废前花掉，条件留到下一章",
        cause="限购和泡过水的米让一百万变得可笑",
        action_chain="她拒绝抛弃狗，当众打开背包；众人算出钱花不出去；她把方向引到过冬百货；邻居在她要进门时叫住，自报曾经的职业和训犬经验，章末停在她问条件",
        interaction_chain="朋友怕大型犬吃粮。她说物资没了可以再找，狗不扔。数钱的人郁闷。邻居的话比其他人少，眼神让她不安",
        conflict="留狗和存粮冲突。花钱的方向也冲突：买不安全的米，还是买还用不上的冬货",
        turn="一百万被口头换成大约五百斤高价米。她不买这五百斤",
        result="购买还没发生。条件还没说出口",
        state_change="钱被看成必须明天花掉的废纸",
        payoff="厚钞和买不到的米",
        reusable="议价的问句可以单独收在章末。答案放到下一章第一段，不要在同一章讲完",
        form="一盆狗粮、打开的背包、限购价",
        function="把采购从今天的口粮扭到下一场气候",
        beat="劝弃狗、拒绝、亮出一百万、换算、改去百货、邻居叫住、问条件",
        payload={"action": 1, "interaction": 3, "information": 3, "emotion": 2, "decision": 2, "world": 2, "duration": 2, "character": 2},
        chain_steps=[
            "朋友看着狗，劝她算清粮食。",
            "她要留下狗，并把一笔快作废的钱用掉。",
            "她当众打开背包。倒卖价把一百万说成几百斤泡过水的米。她提议去百货楼买过冬用品。邻居在门口叫住她，说自己会训这种犬，章末是她问有什么条件。",
            "朋友服软是因为怕狗看他。数钱的人说有钱也花不出。邻居大部分时间不说话。",
            "钱的来源是她说的写字楼。冬天会冷到什么程度，这段没有拿温度计。",
            "条件没有在本章出现。",
            "兑现是钱变成废纸，以及一个还没回答的问句。",
            "答案在下一章开头：训狗交换教孩子识字。不要把这笔交换写进第36章。",
        ],
    ),
    scene(
        scene_id="R03-S008",
        book_id="R03",
        chapter_id="R03-C0100",
        verification="reread",
        location_ref="CHAPTER_MAP R03-C0100 L24642-24904",
        place="光幕前，然后是一片被雷覆盖的湖",
        people="六名非凡者；留下祈祷的普通人",
        function_tag="两边都会死，死法也不是他们打出来的",
        cause="队长觉得帮助水妖更容易。主角怀疑题被改过",
        action_chain="他解析难的一边，资料写明选哪边水妖都会死；他仍说难的一边有生路；六人一起选了那边并讨论吃肉；传送到湖边后有人要抽水，有人要自己跳下去；天外金雷把整片湖变成雷池。人没有下水",
        interaction_chain="队长问恶意副本为何不管，回答是也许对方很忙。主角不信。跳水的人被队长用找水泵挡过一次玩笑，真正跳之前雷先到了",
        conflict="题面是两难。正文把两难和战斗都取消了",
        turn="意想不到的死法是他们还在岸上时，雷从天外落下",
        result="湖被金光吞没。他们没有猎杀，也没有帮助",
        state_change="从可能选错就团灭，变成观看一场已经写好的惩罚",
        payoff="雷池的场面。选择本身不再疼",
        reusable="阶段句号可以用外力收束。若每道题都这样，站队和动作都不再承担后果",
        form="光幕、湖边的争论、天外的金雷",
        function="把恶意题目收成角色没有动手的spectacle",
        beat="解析两边都会死、仍选难边、讨论吃肉、传送、准备下水、雷先落下",
        payload={"action": 2, "interaction": 2, "information": 3, "emotion": 2, "decision": 1, "world": 2, "duration": 2, "character": 2},
        chain_steps=[
            "题只让非凡者选。队长倾向去帮水妖打猎。",
            "主角要确认容易的一边是不是陷阱，并让队长继续信他的直觉。",
            "解析写明规则改过题，两边水妖都会死。他仍指定看起来更难的一边。六人一起选了。传到湖边后，有人提议抽水，有人脱衣要跳。雷从天外打下，湖变成雷池。",
            "队长说也许规则很忙。想跳的人没有被拦住，只是雷来得更快。留下的人为他们祈祷。",
            "金光闪过是他没把握的印象。雷的来源在落下时才看见。",
            "他们的选择没有变成战斗。死法替他们完成了。",
            "兑现是场面，不是谁砍中了谁。",
            "下一章若还要他们的动作有后果，不能再靠一道两边都已经判完的题。",
        ],
    ),
    scene(
        scene_id="R01-S009",
        book_id="R01",
        chapter_id="R01-C0101",
        verification="reread",
        location_ref="CHAPTER_MAP R01-C0101 L18082-18254",
        place="楼前的人群，然后是他坐在别人开的车后面",
        people="主角；刚才提议改时间的人；其余被枪口压住的邻居；开车的同伴",
        function_tag="质疑在下一章被枪决，裂缝没有留住",
        cause="上一章有人提出等到夜里，并让最能打的人留下",
        action_chain="他嘲他们的胆子是饭养出来的；掏枪打死提议的人；再问赞成还是反对；沉默后有人先举手，其余跟着；他微笑说是一家人，自己已经杀了十个，剩下的交给他们，并许诺晚上加餐；人冲进楼，他看表离开；对同伴谎称肋骨疼不能开车，自己坐后座；到了商业区，同伴捡孩子的衣服，他判断这段关系不深，打算以后替换",
        interaction_chain="没人再改时间。先举手的人给了其他人台阶。同伴被风吹得眯眼仍觉得出来痛快，并说出搭伙和暖被窝。主角用更露骨的许诺试他，对方嘴上拒绝、脸上在笑",
        conflict="上一章的安全建议对上枪。他不要自己的后背交给开车的人",
        turn="异议者死了，命令恢复成立刻进攻。受伤是假的",
        result="人群冲进去。他离开去搜别的地方，本章没有食物收获",
        state_change="从命令被嘀咕，变回枪口下的一致。政治裂缝只存在了一章的结尾",
        payoff="枪响和随后的笑。不是讨论",
        reusable="反例：若下一章就处死质疑者，前面的还价就不能变成长期矛盾。假伤可以用来占后座，这是位置而不是伤势",
        form="枪、举手、手表、后座、奢侈品店里的婴儿衣服",
        function="用一次死刑取消命令争议",
        beat="冷笑、点名、开枪、再问赞成、举手、许诺加餐、假伤、坐后座、试探关系",
        payload={"action": 3, "interaction": 3, "information": 2, "emotion": 2, "decision": 3, "world": 2, "duration": 2, "character": 3},
        chain_steps=[
            "上一章的嘀咕还在。他听到有人要改时间和留人。",
            "他要立刻进攻，并且不把车把交到别人前面。",
            "他骂饭把胆子养肥了，开枪打死提议的人，再问谁赞成。有人先举手，其余跟随。他许诺加餐，让他们冲进楼，自己看表离开。对同伴说肋骨疼，坐到后座。商业区没有食物，同伴在捡小孩衣服。",
            "死人之后没人再辩。同伴说出来痛快，并把同居说成暖被窝。主角用露骨的许诺试他，对方嘴硬脸笑。",
            "肋骨是假的，叙述直接写了。关系深浅是他单方面判断。",
            "第100章的裂缝没有进入谈判，进入了枪响。",
            "兑现是一致举手，以及他仍坐在看得见后背的位置。",
            "原创若想让还价活过下一章，不能照这章用死刑清场。",
        ],
    ),
    scene(
        scene_id="R02-S008",
        book_id="R02",
        chapter_id="R02-C0101",
        verification="reread",
        location_ref="CHAPTER_MAP R02-C0101 L12379-12515",
        place="安静下来的宿舍区，然后是空着的十三、十四号和一间还没开的商铺",
        people="主角；拍过桌的掌权者；三名新雇员；在背后小声议论的人",
        function_tag="服从之后才谈工价",
        cause="上一章的拍桌还没得到口头回答",
        action_chain="掌权者宣布这里不是做好人，问听明白没有，人群回答明白；主角感到忌惮，因为同一套强硬以后也可能对着自己；他把三个人安到空宿舍，开玩笑说色诱换床，对方承认是玩笑后摘下面罩；金融从业者问是不是全天绑在店里、收入只等于床位，若是就宁可自己付租金；他答应开业后再议工价，并说明廉价劳动力很多，价格不会高；离开时听见背后担心他图谋不轨，章末决定把最累的活给说这话的年轻人",
        interaction_chain="质疑者被吓退。雇员用玩笑试床位，又用自付租金试工时。他没有把价说死，只否掉高价。背后的话被他听见，他当时只说不在意",
        conflict="床是特权。工时如果等于床位，就和卖身一样。他需要人，也需要他们知道自己可以换",
        turn="口头服从发生在拍桌的下一章开头，不在拍桌那一章",
        result="人留下了。工价未定。商铺还没看完，章在楼梯上的嘀咕处结束",
        state_change="从当众的特权，变成一组还没发工资的雇员",
        payoff="明白两个字，以及一句价格别想太高",
        reusable="规矩的口头确认单独放一章开头。雇人时让对方自己说出卖身感，再把工资留到开业",
        form="拍过的桌子、空宿舍、摘下的面罩、楼梯上的小声话",
        function="让聚集地的压力从床位变成雇佣条件",
        beat="听明白了、忌惮、安排床、玩笑、摘面罩、追问工时、工价推迟、听见背后的话",
        payload={"action": 1, "interaction": 3, "information": 2, "emotion": 1, "decision": 2, "world": 2, "duration": 2, "character": 3},
        chain_steps=[
            "掌权者接上一章的安静，问都听明白没有。",
            "主角要把三个人安顿下来，并看他们能不能在店里干活。",
            "人群说明白。他带人去空着的二层。对方摘下面罩。金融从业者问如果全天只换一张床，是不是宁可自己付租金。他答应开业后再定工价，并说价格不会高。",
            "有人用色诱开玩笑，被他盯得改口。背后有人问要不要帮忙，被另一人拦住。他下楼后才转头说听见了。",
            "掌权者以后会不会对着他，是他自己的忌惮，没有发生。工价数字没有出现。",
            "卖身感是雇员说出来的，不是他先承认。",
            "兑现是人留下，价没定。章末他决定把累活给说闲话的年轻人，还没执行。",
            "下一章再写店怎么经营。不要在安顿章里把工资发完。",
        ],
    ),
    scene(
        scene_id="R06-S010",
        book_id="R06",
        chapter_id="R06-C0101",
        verification="reread_partial",
        location_ref="CHAPTER_MAP R06-C0101 L17180-17299，其后还有任务分流，已读到约 L17299",
        place="发布悬赏两分钟后的驾驶室，以及四百公里外被迫转述命令的城",
        people="主角；通讯员；被督战看着的敌方城主",
        function_tag="订单两分钟内换到坐标，敌人因此转向",
        cause="上一章的悬赏大到不可信，但仍有人愿意试",
        action_chain="敌方城主把总部命令说成狠狠干；督战员要求复述原文，原文是侦察、评估、等支援，不要轻举妄动；两分钟内十几座城申请入盟，其中一条是四百多公里外的实时坐标；主角下令出发；途中情报更新为对方已转向，大约三小时相遇；他把一场附属城的晋升人头留到战斗里",
        interaction_chain="城主想借联盟的历史壮胆，被要求删掉自己的情绪。主角把每笔赏金解释成和风险匹配，不是慈善",
        conflict="钱看起来像诈骗。跟踪一旦暴露就是灭城。他用每天的印钞能力把这笔钱说成零头",
        turn="不相信的人仍有人交坐标。被悬赏的队伍没有躲，而是朝他开来",
        result="相遇还没发生。侦察命令和出发命令已经对上",
        state_change="从一张没人接的告示，变成双方都在向同一个点移动",
        payoff="两分钟的申请列表，以及对方转向的第二份情报",
        reusable="悬赏的第一笔回音要快，但战斗不要在回音章里打完。让发布者解释为什么价高仍然不亏",
        form="耳机、申请列表、地图上的红点",
        function="证明订单能让别人动，同时把撞上的时间算出来",
        beat="怒吼、被要求复述、两分钟入盟、筛出坐标、出发、对方转向、给盟友留人头",
        payload={"action": 2, "interaction": 2, "information": 3, "emotion": 1, "decision": 2, "world": 3, "duration": 2, "character": 2},
        chain_steps=[
            "悬赏发出去之后，敌方城主对着广播发怒。",
            "主角要第一笔可用的坐标。对方被命令先看清他有多强。",
            "城主把命令说成去狠狠打。旁边的人让他复述原文：侦察、等待、不要轻举妄动，然后仍调头驶向坐标。主角这边两分钟内收到十几份入盟，其中一份锁住四百多公里外的实时位置。他出发。随后情报说对方已转向，大约三小时相遇。",
            "督战员删掉城主自己加的情绪。主角对内说明每笔钱都对应灭城风险，自己印得起。",
            "日产和账户数字是他的底气，不是这一章新获得的。三小时是测算。",
            "不可信的告示有人接。被悬赏者选择迎上来，而不是消失。",
            "兑现是两边都在动。炮还没响。",
            "下一章再写相遇。不要在回音章里把这支队伍消灭。",
        ],
    ),
]


def main() -> None:
    path = ROOT / "SCENE_DATABASE.jsonl"
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    by_id = {row["scene_id"]: row for row in rows}
    for row in UPDATES:
        by_id[row["scene_id"]] = row
    ordered = list(by_id.values())
    ordered.sort(key=lambda row: row["scene_id"])
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in ordered), encoding="utf-8")
    lines = [
        "# REFERENCE READING CHAINS",
        "",
        "每条八步都对应已读正文。reread_partial 只覆盖卡片里写明的行。",
        "第101章只抽样了四本的开头一章，不是第101章之后已经通读。",
        "",
    ]
    count = 0
    for row in ordered:
        steps = row.get("chain_steps")
        if not steps:
            continue
        lines.append(f"## {row['scene_id']}｜{row['chapter_id']}｜{row['function_tag']}")
        lines.append("")
        lines.append(f"证据：{row['verification']}。位置：{row['location_ref']}。")
        lines.append("")
        for i, step in enumerate(steps, 1):
            lines.append(f"{i}. {step}")
        lines.append("")
        lines.append("不可照搬：" + row["reusable"])
        lines.append("")
        count += 1
    (ROOT / "REFERENCE_READING_CHAINS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    from collections import Counter
    print("scenes", len(ordered), Counter(r["verification"] for r in ordered), "chains", count)


if __name__ == "__main__":
    raise SystemExit("historical patch disabled; use 02_SCENE_DATABASE/import_research.py")

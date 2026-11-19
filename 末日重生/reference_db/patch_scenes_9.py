import sys
raise SystemExit('RETIRED 2026-11-17: not a writing entry. Use 00_CONTROL/ACTIVE_MANIFEST.md')
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def scene(**kwargs):
    return kwargs


UPDATES = [
    scene(
        scene_id="R01-S011",
        book_id="R01",
        chapter_id="R01-C0103",
        verification="reread",
        location_ref="CHAPTER_MAP R01-C0103 L18422-18590",
        place="雪埋住的城外。地标只剩一座洗浴中心和远处的黑点",
        people="主角；带路的同伴。另一边是他不在场时撤退的邻居",
        function_tag="找到了位置，库还在雪下",
        cause="两小时车程后没有城市地标。同伴要用一件熟悉的建筑确认方向",
        action_chain="时速压到四五十，因为怕翻。同伴先指错成洗浴中心，再用它推出军营在北边的瞭望塔。到了只看见没被盖住的哨塔和办公楼，军火库在雪下。主角记住标志，说等雪化或以后再挖，当天往回走。同时，他派去的人死了十几个、只换到对方五六个，有人骂最能打的两个躲在后面",
        interaction_chain="同伴愧疚白跑。主角不怪。抱怨发生在他听不见的撤退路上，被另一个邻居骂回去，理由是没有他大家会饿死",
        conflict="位置找到了，东西拿不到。出气的进攻在人数上是亏的",
        turn="地标不是军营本身，是军营外面一家旧店。挖掘被留成以后",
        result="车往回开。弹药没有增加。楼里的人开始用伤亡记账",
        state_change="从马上能轰人，变成知道在哪、今天挖不开",
        payoff="黑色小点和一句没关系。不是坦克开回来",
        reusable="带路的回报先给一个能认的旧地标，再给一个当天用不上的库。他不在场时，让出力的人自己说亏了",
        form="十几米厚的雪、金色招牌、风里的黑点、掰手指算奖励的人",
        function="把新地图收成一次记位置的空跑，并让楼里的账开始记死人",
        beat="慢开、认错建筑、推出方向、看见塔、库被埋、决定回去、另一边清点伤亡和抱怨",
        payload={"action": 2, "interaction": 2, "information": 3, "emotion": 2, "decision": 2, "world": 3, "duration": 3, "character": 2},
        chain_steps=[
            "离开楼群之后没有地标。雪厚到十几米。",
            "他们要确认军营和军火库，并在天黑前回去。",
            "两小时后同伴先找到洗浴中心，再用它指向北边的瞭望塔。到了地方，塔和办公楼还露着，库被埋。主角记住标志，说以后再挖，往回走。同时楼里的人死了十几个，只换到对方五六个，有人骂两个最能打的没上。",
            "同伴先愧疚。主角不怪。抱怨被另一个邻居用食物压下去，主角不在场。",
            "军火库的具体门没打开。雪化以后能不能挖，只是一句。",
            "期待停在洗浴中心的招牌上。真正的库是白跑。",
            "兑现是位置记在心里，车往回开。",
            "下一章再写楼里的人怎么把伤亡说给他听。不要在这一章把雪挖开。",
        ],
    ),
    scene(
        scene_id="R02-S010",
        book_id="R02",
        chapter_id="R02-C0103",
        verification="reread",
        location_ref="CHAPTER_MAP R02-C0103 L12643-12775",
        place="聚集地入口。赌斗还没开始",
        people="掌权者；三拨来闹事的人；主角；被点名当筹码的女人；想冲上去的同伴",
        function_tag="不能全打，就改成三对三",
        cause="谈没有门。对方要一半，或者一起玩完",
        action_chain="掌权者提出各出三人、三局两胜，输了滚并且公开保证不再来；对方加上两千货币，再点名要身边的女人；她说自己是他的人、他同意就没意见；他把这句话接成挑衅已经落到自己身上，同意把她写进筹码，并把场地改到外面",
        interaction_chain="同伴想骂。他拦住，说可以问她。周围人把她的话听成关系已经定了。掌权者看他一眼，想起他以前不脏衣服就能解决人",
        conflict="全打会毁开业。不打就得把地和人拿去赌",
        turn="女人不是被他许出去的。她先把选择权交给他，他才把侮辱接过来",
        result="赌斗成立，场地在外面。第一场还没打",
        state_change="从不能动手变成只能用三个人动手",
        payoff="一句她是他的人。拳头留到下一章",
        reusable="开业日的冲突收成少量人的公开对决。被当成货物的人必须自己开口，主角再决定接不接",
        form="对峙的入口、点名的嘴、角落里本来在看的人",
        function="把一场会毁掉聚集地的乱斗改成有输赢条款的小规模赌",
        beat="说清打或谈都不妙、提出三局两胜、加钱、点名女人、她把选择交给他、他接过并改场地",
        payload={"action": 1, "interaction": 3, "information": 2, "emotion": 2, "decision": 3, "world": 2, "duration": 2, "character": 3},
        chain_steps=[
            "上一章的对峙还在。打会毁掉信任，谈对方不谈。",
            "掌权者要一个不全毁聚集地的解决。主角本来只在旁边看。",
            "掌权者提出三人赌斗、三局两胜，输了离开并公开保证不回来。对方要一半地、两千货币，再点名要女人。她说自己是他的人，他同意就没意见。他问对方还要不要把她写进筹码。对方重复。他同意，并把场地改到外面。",
            "同伴差点动手，被他拦住。周围把她的话听成关系。掌权者没问他为什么敢接。",
            "他以前不脏衣服打赢的事，只在掌权者的记忆里，本章不重演。",
            "看戏的人被点名之后不能再看。",
            "兑现是条款写完。人还没上场。",
            "下一章再打。不要在谈条款的章里把三场打完。",
        ],
    ),
    scene(
        scene_id="R04-S009",
        book_id="R04",
        chapter_id="R04-C0103",
        verification="reread",
        location_ref="CHAPTER_MAP R04-C0103 L20666-20858。其后是作者求赞，不是剧情",
        place="车内看得见外面每一个人。炮只响了一发警告",
        people="主角；三名车上的同伴；带头讲道理的散人",
        function_tag="警告之后，道德帽子扣上来",
        cause="残骸被当成无主。他还没宣布归属",
        action_chain="车壁单向透明，他先看完抢的嘴脸；同伴要开枪或放人出去咬；他只要一发擦头皮的点射；扩音器说放下、滚；有人改口物归原主、抛开事实、九牛一毛、救世主；车内的人气笑；他笑过之后把耐心用完，章末停在不滚就死，枪还没扫",
        interaction_chain="三名同伴给三种清场。外面的人轮流换理由，后一个人比前一个更占道德。他不跟每一顶帽子辩论",
        conflict="人数用做法不责众。他用一发炮证明责得了",
        turn="警告没有让手松开。理由从我的东西变成你应该分给弱者",
        result="人僵住，没有滚。杀戮不在这一章的正文里",
        state_change="从看他们抢，变成已经警告过",
        payoff="脸盆大的洞和暂停键。不是清场完成",
        reusable="先给一发打在东西上的警告，再让对方把道德帽子一顶顶扣满。真的扫射留到下一章开头",
        form="咖啡、单向车壁、擦过头皮的一发、扩音器",
        function="把哄抢收成一次已经听见的最后警告",
        beat="看完丑态、点射、下令滚、物归原主、抛开事实、同胞和救世主、笑完、停在死",
        payload={"action": 2, "interaction": 3, "information": 1, "emotion": 2, "decision": 2, "world": 2, "duration": 2, "character": 3},
        chain_steps=[
            "他坐在二十六度的车里，隔着单向车壁看人搬箱子。",
            "同伴要清场。他要先警告一次。",
            "一发点射擦过带头的人，打穿前面的废车。扩音器说放下然后滚。对方改口这是被抢走的、抛开事实、你一个人用不完、你是救世主所以必须分。车里的人气笑。他摇头，停在不滚就死。",
            "三名同伴分别要枪、要放人出去。外面换了年轻人、老人和大妈。他不对着每一句解释。",
            "法不责众是他们没说出口的判断。扫射还没发生。",
            "警告被听见了，手没有松开。",
            "兑现是全场暂停，以及帽子扣满。",
            "下一章再写死。不要在警告章里把人群已经扫空。",
        ],
    ),
    scene(
        scene_id="R05-S011",
        book_id="R05",
        chapter_id="R05-C0103",
        verification="reread",
        location_ref="CHAPTER_MAP R05-C0103 L16612-16766",
        place="空间出来之后的楼，再到被警戒的小区和裙楼",
        people="主角；同伴。执法的人在他们藏身处外面说话",
        function_tag="听见两封信，不问",
        cause="他们在空间里待了五个小时，必须在搜捕结束前离开",
        action_chain="先确认房间没人，再发现一楼有人把守；从二楼窗户绳降；听见十多万斤粮要被拉走，以及两封写到哨点和通行证的举报信对不上任何骨干笔迹；子弹被认定来自体系内部但不是这座城；她猜到同伴，把问题按回去；翻裙楼时被灯光照到，她跳下去被接住，两人跑",
        interaction_chain="出去前的玩笑停在彼此都说错话。跑的时候没有解释信。她告诉自己末世不能好奇",
        conflict="信如果问出口，躲藏用的信任就会变成审讯。外面的人已经把窝端了，仍找不到写信的人",
        turn="武器从哪来、信是谁写的，执法者自己对不上。她对得上，选择不说",
        result="人跑出去了。信的答案没有交换",
        state_change="从只有两个人的空间，回到会被追的街上。秘密仍是单方面的猜测",
        payoff="接住的一跳。不是对质",
        reusable="角色可以听见足以解释同伴的话，然后把好奇心写成会要命。追逃接在听完之后，不要插一段坦白",
        form="警戒线、对讲机、裙楼、跳下来的人",
        function="让秘密被听见但不被问",
        beat="确认外面安静、绳降、听见粮和两封信、按住问题、灯光、跳、被拽着跑",
        payload={"action": 3, "interaction": 2, "information": 3, "emotion": 2, "decision": 2, "world": 2, "duration": 2, "character": 2},
        chain_steps=[
            "空间里待了五个小时。她先出去看黑房间里有没有人。",
            "他们要离开这栋还在被搜的楼，并且不把刚听见的事说破。",
            "一楼有警戒。他们从二楼窗户下去。对讲机说十几万斤粮，两封举报信对不上骨干笔迹，爆头的子弹来自体系内部但不是本城。她想到同伴，不问。翻墙时被照到，她跳下去被接住，然后被拽着跑。",
            "出去前两人拿彼此的衣服开玩笑，说完都停。跑的时候没有问答。",
            "信的内容执法者都觉得矛盾。她的猜测不出口。",
            "安静被一束光打断。信任用在接人，不用在坦白。",
            "兑现是人还在跑。秘密还在。",
            "下一章再写甩掉没有。不要补一段她问你是不是写的。",
        ],
    ),
    scene(
        scene_id="R06-S012",
        book_id="R06",
        chapter_id="R06-C0103",
        verification="reread",
        location_ref="CHAPTER_MAP R06-C0103 L17528-17684",
        place="旗舰城的会客室。箱子里是内部货币和没被翻开的说明",
        people="来访城主；接待的副手；后来听汇报的主角",
        function_tag="钱换成对方看不懂也不敢问的内部币",
        cause="来的人不敢提七百万。主人这边准备了二十万锚定能源的币和使用说明",
        action_chain="搜身进城，茶被面板标成少见的二级作物；客人客套但不提赏金；箱子打开，顶上是说明书，下面是二十万；他合上箱子说不用清点；主人不再解释，送客；回去后副手抱怨对方当废纸，主角说怕比贪好，等他们冷静会看见说明；摧毁的城里没有图纸，只有能拆的成品，下一站继续",
        interaction_chain="客人把每一句都放低。主人等他拿起说明书，他没有拿。主角不准备追去解释",
        conflict="公开价是金币。实际给付是只有他们自己的体系能花的纸。问出口在客人看来会要命",
        turn="说明书就在最上面。害怕让它没被看见",
        result="人带着箱子跑了。误会成立。主角接受被当成虎",
        state_change="从悬赏成交变成一笔对方以为被骗、其实没读规则的付款",
        payoff="整整齐齐的纸和合上的盖。不是点清七百万",
        reusable="给付可以换成对方暂时不认识的内部单位，但说明必须放在他能看见的地方。他不看，是怕，不是作者藏规则",
        form="搜身、一杯茶的面板、打开的银色箱子、合上的盖",
        function="让交易完成，同时留下一个会在冷静后才读懂的价",
        beat="检查进城、茶、不提钱、推过箱子、合盖、送客、接受被怕、图纸不在残骸上",
        payload={"action": 1, "interaction": 3, "information": 3, "emotion": 2, "decision": 2, "world": 2, "duration": 2, "character": 2},
        chain_steps=[
            "三辆车在旗舰下方被搜过，才允许上去。",
            "客人要活着离开。主人要把情报的钱给出去，但不打算追着解释。",
            "茶被他的面板认成二级。他夸实力，不提七百万。箱子打开，二十万内部币，说明书在最上面。他合盖说不用清点。对方送客。主角听说后，认为怕比被当成肥羊好，说明书等他们冷静再看。残骸上没有图纸。",
            "副手想等对方露出疑问再讲。对方没有给这个机会。客人把纸当成废纸，脸上仍笑。",
            "币怎么锚定能源，写在没被翻开的说明里。城被推着来冒险，是事后一句，客人自己没说。",
            "七百万没有以金币出现。二十万先看起来像赖账。",
            "兑现是人跑了，箱子在他们手里，规则还没被读。",
            "下一章再写他们打开说明书。不要在送客章里把兑换讲完。",
        ],
    ),
    scene(
        scene_id="R03-S011",
        book_id="R03",
        chapter_id="R03-C0103",
        verification="reread",
        location_ref="CHAPTER_MAP R03-C0103 L25441-25727",
        place="刚洗完澡，下一道没有惩罚的题亮在所有人面前",
        people="主角；队长；唯一选不信的人；跟着选信的队伍",
        function_tag="假身份遇到真问题，他不敢用解析",
        cause="题目问信不信命运，并写明没有惩罚、按内心",
        action_chain="他出汗，因为自己是冒充的信徒；别人问他怎么选；他想解析又停住，怕解析本身就是冒犯；当众把命运夸成无所不能，第一个选相信；队长说不要欺骗，也选相信，这次是真的；唯一的反对者选不信；结果写明相信的人得随机恩赐，不信的人无事；反对者还想骂，被队长踹开，主角跟着说再诋毁就把嘴缝上，用来试这层马甲能不能穿到底",
        interaction_chain="同伴以为恩主来了。他无法说不认识。队长把遵循内心收成不要骗。不信者后悔，因为遵循了内心却没有奖",
        conflict="无惩罚让他更不能赌。解析会暴露他不是真的在回答",
        turn="恩赐给相信的人，不给按内心选了不信的人。公平被他私下记成这个存在不大度",
        result="具体恩赐不在本章。身份没有被拆穿，也没有被确认",
        state_change="从可以用解析代替判断，变成这道题上他必须自己选",
        payoff="第一人选择之后的跟随，以及一脚把辱骂踢开",
        reusable="有的题必须禁止主角使用信息能力。奖励可以不对称，但要让选了另一边的人后悔得说得出口",
        form="没有惩罚的光幕、第一个举手的选择、被踹出去的人",
        function="让冒充的信仰碰到一道不能作弊的题",
        beat="出汗、拒绝解析、当众赞美、第一个选信、多数跟随、不信无奖、踹人、试探马甲",
        payload={"action": 1, "interaction": 3, "information": 2, "emotion": 2, "decision": 3, "world": 1, "duration": 2, "character": 3},
        chain_steps=[
            "澡刚洗完，题问信不信命运，并写没有惩罚。",
            "他要活过这道可能来自他冒充的名字的题，而且不能用解析。",
            "别人问他怎么选。他停住解析，先把命运夸成无所不能，第一个选相信。队长说不要欺骗，也选相信。多数人跟随。一个人选不信。结果是相信的人有随机恩赐，不信的人没有事。那个人还想骂，被踹开。他也补上一句再诋毁就把嘴缝上。",
            "同伴以为这是他的恩主。队长这次不是为了站队而站队。不信者说自己遵循了内心。",
            "恩赐是什么，本章不打开展示。他不知道这算不算被默认。",
            "没有惩罚比有惩罚更让他出汗。奖给了随大流的一边。",
            "兑现是选择完成，马甲还在。东西还没发。",
            "下一章再写随机恩赐长什么样。不要在这一章把奖品发完。",
        ],
    ),
]


def main() -> None:
    path = ROOT / "SCENE_DATABASE.jsonl"
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    by_id = {row["scene_id"]: row for row in rows}
    for row in UPDATES:
        by_id[row["scene_id"]] = row
    ordered = sorted(by_id.values(), key=lambda row: row["scene_id"])
    missing = [row["scene_id"] for row in ordered if not row.get("chain_steps")]
    if missing:
        raise SystemExit(",".join(missing))
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in ordered), encoding="utf-8")
    lines = ["# REFERENCE READING CHAINS", "", "八步按已读正文。第104章没有写入。", ""]
    for row in ordered:
        lines.append(f"## {row['scene_id']}｜{row['chapter_id']}｜{row['function_tag']}")
        lines.append("")
        lines.append(f"证据：{row['verification']}。位置：{row['location_ref']}。")
        lines.append("")
        for i, step in enumerate(row["chain_steps"], 1):
            lines.append(f"{i}. {step}")
        lines.append("")
        lines.append("不可照搬：" + row["reusable"])
        lines.append("")
    (ROOT / "REFERENCE_READING_CHAINS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    from collections import Counter
    print(len(ordered), Counter(r["verification"] for r in ordered))


if __name__ == "__main__":
    raise SystemExit("historical patch disabled; use 02_SCENE_DATABASE/import_research.py")

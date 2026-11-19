import sys
raise SystemExit('RETIRED 2026-11-17: not a writing entry. Use 00_CONTROL/ACTIVE_MANIFEST.md')
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def scene(**kwargs):
    return kwargs


UPDATES = [
    scene(
        scene_id="R01-S010",
        book_id="R01",
        chapter_id="R01-C0102",
        verification="reread",
        location_ref="CHAPTER_MAP R01-C0102 L18255-18421",
        place="雪地摩托上。目的地改成一百多公里外的军营",
        people="主角；开车、背对着他说话的同伴",
        function_tag="把弹药说少，换到一条新路线",
        cause="别的楼在组联盟压他。一个被打怕的人想用中立换食物和防寒",
        action_chain="同伴转述求和与联盟；主角嘴上说只能保护摩托和自己，眼睛不害怕；同伴问子弹够不够；他叹气说不多、小规模还能应付；同伴因此说出当过兵、知道城区西北一百多公里的营地，但雪可能埋住、也不好找方向；主角把挖掘说成以后的办法，两人立刻出发",
        interaction_chain="同伴看不见他的表情。崇拜枪法的话被他接住。距离和埋雪是同伴自己补上的限制，不是他先承认的",
        conflict="他库存很多，对方以为出门那天身上很干净就是子弹快没了",
        turn="示弱换来军营位置。真限制是一百多公里和没有挖掘手段，不是枪本身",
        result="本章没有到达。车已经朝西北开",
        state_change="从小区里的枪，变成一条还没验证的远程补给",
        payoff="眼睛亮和马上要走。挖不挖得到留在后面",
        reusable="对同伴把库存说小，换他主动交出只有他知道的地点。地点必须自带找不到或挖不出的代价",
        form="后脑勺、一百多公里、雪下的农村、立刻上路的摩托",
        function="用一次假短缺打开新地图",
        beat="转述联盟、示弱、问子弹、叹气、说出军营、补上距离和埋雪、仍决定去",
        payload={"action": 2, "interaction": 3, "information": 3, "emotion": 1, "decision": 2, "world": 2, "duration": 2, "character": 2},
        chain_steps=[
            "两人在外面闲逛，话题落到谁想抢雪地摩托。",
            "同伴要知道他还打不打得下去。他要一条能补弹药的路。",
            "同伴说有人想用中立换物资，还有人在组联盟。他嘴上说走一步看一步。同伴问武器够不够。他叹子弹不多。同伴才说自己当过兵，知道西北一百多公里的营地，但雪可能埋住。他仍拍板出发。",
            "同伴背对着他，看不见眼神。崇拜是对方先说的。挖掘被他用一句以后有办法带过。",
            "联盟和求和是转述。军营是否还在，两人都没看见。",
            "示弱没有暴露空间里的库存。真困难被同伴自己说出来。",
            "兑现是车头转向西北，不是枪已经到手。",
            "下一章再写找不找得到。不要在出发章里把营地挖开。",
        ],
    ),
    scene(
        scene_id="R02-S009",
        book_id="R02",
        chapter_id="R02-C0102",
        verification="reread",
        location_ref="CHAPTER_MAP R02-C0102 L12516-12642",
        place="聚集地开放第一天的入口",
        people="主角；掌权者；门口已有的自己人；三处城镇来的闹事者，其中能看出天赋的至少七人",
        function_tag="能打赢也不能在开业日打",
        cause="入口一声巨响。来人说刚到就被偷了五百货币，要以此买下半个聚集地",
        action_chain="主角和掌权者同时赶去；地上已经有人捂着肚子；先到的三人露出天赋；掌权者拒绝瞎编的理由，给出住处或滚；对方不让；随后外面又进来两拨人，凑成三处势力；同伴问为什么不靠人数直接打；主角说开业第一天乱斗会把信任打没，而且杀不干净",
        interaction_chain="掌权者问想怎么办，对方把价说死。后来的人用夸张的口气帮腔。主角把话压低，只对同伴说",
        conflict="实力够压一头。时机被对方卡在聚集地最不能见血的一天",
        turn="底气不是门口这三个人，是后面陆续走进来的另外两处头目",
        result="本章停在掌权者脸色难看。打或不打还没出口",
        state_change="从床位规矩变成第一天就被人掐开业",
        payoff="人越走越多。不是一场胜仗",
        reusable="闹事要卡在名声还没立住的时刻。角色可以更强，仍必须说出为什么现在不能打",
        form="入口的吆喝、倒地的人、分批走进来的气势",
        function="把战力优势写成不能使用的优势",
        beat="巨响、赶去、开价、天赋亮相、给住处、后援出现、压低声音解释不能打",
        payload={"action": 1, "interaction": 3, "information": 2, "emotion": 2, "decision": 2, "world": 2, "duration": 2, "character": 3},
        chain_steps=[
            "他们刚走到街上，入口方向传来巨响。",
            "掌权者要问清楚。主角要判断这是不是冲着开业来的。",
            "来人喊被偷了五百，要买半个聚集地。先露出三名有天赋的人。掌权者说可以给住处，闹事就别怪不客气。对方不退。外面又走进两拨人。同伴问为什么不打。主角说今天一乱，聚集地就废了，而且杀不光。",
            "后来的人用开玩笑的口气站队。主角不替掌权者开口。",
            "三处城镇的身份是主角认出来的，不是对方自报。打不打，本章没有决定。",
            "人数优势被他自己否掉。理由是时机和杀不干净。",
            "兑现是对峙停在爆发前。",
            "下一章再写让不让。不要在解释章里把人打散。",
        ],
    ),
    scene(
        scene_id="R04-S008",
        book_id="R04",
        chapter_id="R04-C0102",
        verification="reread",
        location_ref="CHAPTER_MAP R04-C0102 L20501-20665",
        place="刚空出来的入口。满地残骸还在，黑色房车也还停着",
        people="主角不在画面中心；刚交过路费的散人；其他入口还在收税的人",
        function_tag="解放的下一拍是抢残骸",
        cause="过路的六成和关卡上的人，在半小时前还有效",
        action_chain="散人先确认没有人再收费，欢呼传进频道；其他入口的收税者还没反应，被踩着的人先暴起；东入口狂欢过后，有人盯上两千辆车留下的箱子、轮胎和引擎；第一个人跳下车分解，人群像抢一样涌上去，故意不看还停在中间的房车",
        interaction_chain="没有人和主角对话。亏了的人把残骸说成自己交出去的血汗。跟着抢的人互相推开地盘",
        conflict="自由是真的。贪婪立刻把自由变成另一场争夺，而且抢的是还没有宣布归属的战场",
        turn="视线从房车移到地上。忽略主人是故意的",
        result="本章停在房车还停着。他没有出面",
        state_change="从被收税的人变成哄抢的人",
        payoff="欢呼和随后的红眼。枪还没响",
        reusable="解除压迫之后，先给一小段自由，再让同一群人抢胜利者还没收的东西。主人先不要下车",
        form="置顶消息、螺丝刀、满地物资箱、仍停着的车",
        function="把社会尺度从过路费改成无人认领的战利品",
        beat="确认免费、其他入口暴动、亏本的人盯上残骸、第一个动手、人群涌上、车还在",
        payload={"action": 2, "interaction": 2, "information": 2, "emotion": 3, "decision": 1, "world": 3, "duration": 2, "character": 2},
        chain_steps=[
            "车队退走后，散人从掩体里出来，看着满地残骸和中间的房车。",
            "他们要确认过路费是不是真的没了，然后有人要把交出去的损失抢回来。",
            "有人问东门是不是不收六成了。欢呼传进频道。别的入口还在踩人的小头目被暴起。东入口随后安静下来，一个人把残骸说成自己的血汗，跳下车分解。人群涌上去抢。",
            "没有指挥。推搡是为了占一块区域。没人跟房车说话。",
            "两千辆车还剩多少能用，是抢的人自己估计的。主人还没表态。",
            "自由的欢呼刚完，视线就从车上落到地上。",
            "兑现是哄抢开始。房车一尘不染地停在原处。",
            "下一章再写他收不收。不要在哄抢开始前就让他宣布归属。",
        ],
    ),
    scene(
        scene_id="R05-S010",
        book_id="R05",
        chapter_id="R05-C0102",
        verification="reread",
        location_ref="CHAPTER_MAP R05-C0102 L16423-16611",
        place="躲在空间里的豪宅。外面的人还在搜",
        people="主角；被她带进来的同伴",
        function_tag="空间吞掉别人要的东西，时间比金子疼",
        cause="保险柜是同伴要的。她刚把客厅的贵重物收进空间",
        action_chain="五个柜子前四个是空的，她才承认灵物会被吞掉换成面积，大约多出两百平方和二楼一间；第五个柜子有枪和两千发子弹，对方平分并说自己不是为那些来的；她说出每天只新增两小时，积累用完会被踹出；对方问同层的人知不知道，她说只有他知道；等待被估计要五到十小时，她心疼；拔草时他把苗当草拔了，改去砍柴，柴垒得很齐，手起泡也不说；红提要留给孩子",
        interaction_chain="她先提议一人一半，被拒绝。空柜让她尴尬到解释。枪她推辞两次才收。信任被她说成需要时间，不是这一晚能给的。砍柴和留果是他拒绝吃的方式",
        conflict="她的能力帮了退路，也吞了他要打开的东西。躲藏吃掉她最缺的停留时间",
        turn="柜子空不是被提前搬空，是她自己的规则。面积变大因此被他看见",
        result="枪和子弹分开了。秘密仍只有两个人。他们还不能出去",
        state_change="从只展示空大厅，变成对方看见空间会长大，并知道每天只有两小时",
        payoff="空柜和第五柜的子弹。不是财富展览",
        reusable="曝光之后用一次误吞制造亏欠，再用劳动把两个人放在同一块地里。不要顺便把信任写满",
        form="五个柜子、计时器、被拔掉的苗、码齐的柴",
        function="让能力的副作用落到同伴要的东西上，并把隐藏的成本说成时间",
        beat="收马桶、空柜、承认吞物、分枪、说出两小时、拔错苗、改砍柴、果子留给孩子",
        payload={"action": 2, "interaction": 3, "information": 3, "emotion": 2, "decision": 2, "world": 1, "duration": 3, "character": 3},
        chain_steps=[
            "她把马桶收进空间，发现同伴的眼神复杂。",
            "他要保险柜里的东西。她要解释为什么客厅里的东西不见了，并且少耗停留时间。",
            "前四个柜子是空的。她说灵物会被吞掉换成面积。第五个有枪和两千发子弹。他平分，并说不是为那些来的。她说出每天两小时、用完会被踢出，以及除了他没人知道。等待要五到十小时。拔草失败后他去砍柴。",
            "她两次推辞枪。他问是不是在她心里不值得信任。她把多疑说成以前的经历。红提他不收，要留给孩子。",
            "面积变大和二楼多房间，是她自己量到的。柜子里原本有什么，只能从空和变大推断。",
            "大方的空间吞的是他的目标。劳动把他留在地里，没有变成表白。",
            "兑现是子弹到手，时间在走，人还出不去。",
            "下一章再写外面走没走。不要在这一章把两小时的规则再解释一遍。",
        ],
    ),
    scene(
        scene_id="R06-S011",
        book_id="R06",
        chapter_id="R06-C0102",
        verification="reread",
        location_ref="CHAPTER_MAP R06-C0102 L17383-17527",
        place="一分钟前还是整座城的残骸旁边。来人只带了三辆车",
        people="来访的城主和两名书记；生活城在他们眼里，主角还没出场",
        function_tag="余力被做成一座看起来不能打的城",
        cause="他们贪七百万来报坐标，语气后来变得催促。现在要亲自去解释",
        action_chain="猎狗不敢动，晋升补刀完成；报信的城停在解除警戒之后仍不动，最后只派三辆车；穿过两座布满武器的城，先看见正在晋升的城，再看见爬满植物、几乎没有炮的玻璃城；底部倒悬的塔被认成随时能亮的拦截；周围每座城都有；来人用前期、中期、后期、巅峰给自己和对方划级，划到不敢往下想",
        interaction_chain="三人争论这是观赏还是绝对自信。没有主人出来解释。巡逻的人只是站住看他们通过",
        conflict="他们的二级中期足够在旧地图里活。眼前的生活城把防御做成不需要解释的多余",
        turn="看起来最没攻击性的结构，被底下的塔推翻",
        result="本章停在车还没进旗舰。主人没有说话",
        state_change="从害怕被一分钟火力打没，变成不知道对方算不算已经超出巅峰",
        payoff="玻璃后面的灯，和倒悬的塔",
        reusable="实力展示交给来人的误读。先给一座不像战争的城，再让懂行的人自己看见底部",
        form="三辆小车、梯田和玻璃、倒悬的塔、低空的直升机",
        function="用一座生活城把刚结束的火力变成持续的等级差",
        beat="残骸还在烧、三辆车出发、后悔措辞、看见植物城、认出塔、给自己划级、不敢下结论",
        payload={"action": 1, "interaction": 2, "information": 3, "emotion": 2, "decision": 1, "world": 3, "duration": 2, "character": 2},
        chain_steps=[
            "两座城还在烧。报信的城接到了解除，仍不敢动。",
            "来人要把坐标的钱拿到，同时活着回去。读者要看出火力之后还剩什么。",
            "他们只开三辆车。穿过武器阵列，看见一座几乎全是植物和玻璃的二级城。一人说这是浪费，另一人指出底部倒悬的塔正在闪。周围每座城底部都有。他们把自己划成中期，把对方划到不敢命名的位置。",
            "没有城主出来说话。巡逻队只是目送。",
            "塔叫什么、是不是二级巅峰，是来人的猜测。官方没有更细的等级。",
            "最不像要塞的城，变成信心的证据。",
            "兑现是他们还没进门就已经不敢想。",
            "下一章再写检查和见面。不要在观光章里开战。",
        ],
    ),
    scene(
        scene_id="R03-S010",
        book_id="R03",
        chapter_id="R03-C0102",
        verification="reread",
        location_ref="CHAPTER_MAP R03-C0102 L25176-25440",
        place="回归后的公路，然后是一间两小时的浴室",
        people="主角；队长；把奇迹算到他头上的人；五个回来的幸存者；整支因此去洗澡的队伍",
        function_tag="名字排到队长前面，奖励是一次澡",
        cause="五个本该死的人跟着回来。众人需要一个说法",
        action_chain="有人喊他的名字排在队长前面，并把归来说成他能把规则收走的人救回；他立刻把功劳推回队长；光幕发放全员一次热水澡，限在副本中使用两小时；普通人半年没洗，非凡者因为体质反而不臭，仍都要洗；洗完回来衣服也干了，麻木的人重新觉得能活；下一道题立刻出现",
        interaction_chain="队长听见排序，不想说话。主角出汗，怕再说下去就容不下。女人跟着把万岁喊回队长。洗澡时没人抢，因为人人都有",
        conflict="声望在移动。他必须让回去。奖励不解决食物，只解决人还愿不愿意把自己当人",
        turn="他心里把澡解释成规则的抵扣，场上没人听到这套逻辑。下一道题紧挨着干净的身体出现",
        result="队伍香了，精神变了。题已经在章末亮起，内容未进入",
        state_change="从神罚后的震惊变成一批洗过的人。队长的位置被叫法碰了一下",
        payoff="热水和香气。不是物资清单",
        reusable="大事件之后用一件人人分到、但不能吃的奖励把队伍从麻木里拉出来。叫法的变化让队长自己听见",
        form="回来的五个人、金瓷砖的浴室、两小时后的干衣服、紧接着出现的光幕",
        function="让虚假的死亡变成一次全队的清洁，并留下地位的裂缝",
        beat="名字排反、把万岁喊回去、发放洗澡、全员消失、两小时后回来、下一道题出现",
        payload={"action": 1, "interaction": 3, "information": 2, "emotion": 2, "decision": 1, "world": 2, "duration": 2, "character": 3},
        chain_steps=[
            "六个人和五个本该死的人一起回来。幸存者先愣住。",
            "主角要把功劳从自己身上移开。队长要确认自己还是队长。",
            "有人喊林先生在前，并把归来说成奇迹。他马上改口多亏队长。光幕给所有人一次两小时热水澡。半年没洗的人消失去洗。回来后衣服是干的，脸上有希望。第三道题跟着出现。",
            "队长听见排序，叹了口气不说话。女人跟着把万岁喊回他。洗澡没有分配冲突。",
            "他心里的抵扣逻辑没有说出口。下一道题的内容不在本章。",
            "死而复生被收成一次清洁。地位的句子比澡更让队长停住。",
            "兑现是香气和重新想活。题已经亮了。",
            "下一章再写第三道题。不要再洗第二次。",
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
    lines = ["# REFERENCE READING CHAINS", "", "八步均按已读正文。第103章没有写入。", ""]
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

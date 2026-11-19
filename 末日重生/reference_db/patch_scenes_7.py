import sys
raise SystemExit('RETIRED 2026-11-17: not a writing entry. Use 00_CONTROL/ACTIVE_MANIFEST.md')
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def scene(**kwargs):
    return kwargs


UPDATES = [
    scene(
        scene_id="R06-S010",
        book_id="R06",
        chapter_id="R06-C0101",
        verification="reread",
        location_ref="CHAPTER_MAP R06-C0101 L17180-17382",
        place="悬赏发出后的驾驶室，以及被包进同一张火力网的报信城",
        people="主角；被督战盯着的敌方城主；卖出坐标、以为自己在网外的城",
        function_tag="订单换到坐标，报信者也在清除范围内",
        cause="悬赏大到像假的，但仍有人交实时坐标",
        action_chain="敌方把总部命令说成狠狠打，被要求改回侦察和等待；两分钟内收到入盟和一份四百多公里外的坐标；主角出发；对方转向，约三小时相遇；报信的城觉得汇合时间过了，威胁不再提供坐标；警报响起时直升机已经从他们头顶飞过，猎人、猎犬和报信城都在网里；广播只说友方原地不动；一分钟火力之后宣布解除",
        interaction_chain="督战员删掉城主自己加的话。报信城的人互相埋怨被耍。他们来不及问自己为什么会被找到",
        conflict="钱换来了位置，也把合作者算进了战场",
        turn="隐形到连猎物都找不到的城，躲不过买方的包围",
        result="一分钟后安静。解除警戒的句子比战斗过程长",
        state_change="从一张告示变成双方对进，再变成报信者看见火力盖过自己",
        payoff="头顶飞过去的直升机，和一分钟后的安静",
        reusable="悬赏的第一笔回音要快。若合作者会误入清除圈，必须先写一句让他们停住的话，否则下一章只剩误会",
        form="耳机、红点、五公里警报、夜空里的导弹和随后的安静",
        function="证明订单能让人动，并让报信的人付出几乎被打到的风险",
        beat="复述命令、两分钟坐标、出发、对方转向、报信者等不及、头顶出现直升机、原地不动、一分钟、解除",
        payload={"action": 3, "interaction": 2, "information": 3, "emotion": 2, "decision": 2, "world": 3, "duration": 2, "character": 2},
        chain_steps=[
            "敌方城主对着悬赏发怒，旁边的人让他联系总部。",
            "主角要坐标。报信的城要确认钱是真的，而且自己不要被打到。",
            "命令原文是侦察和等待。两分钟内筛出实时坐标，主角出发。对方转向。报信城觉得早该汇合，威胁停止提供位置。警报响起时，直升机已经越过他们头顶，三面合围把猎人和他们自己都包进去。广播只让友方别动。一分钟后解除。",
            "督战员不许添情绪。报信城的高层在拍桌子。他们没有来得及得到解释。",
            "买方怎么看见隐形的合作者，本章没有解释。",
            "等待被写成被耍。下一秒火力从自己头顶过去。",
            "兑现是安静，不是一场写清胜负的战斗。",
            "下一章再写误伤没有发生，以及生活城要人头。不要在这一章把合作者写成已经被炸死。",
        ],
    ),
    scene(
        scene_id="R04-S007",
        book_id="R04",
        chapter_id="R04-C0101",
        verification="reread",
        location_ref="CHAPTER_MAP R04-C0101 L20280-20500",
        place="战场已经安静。绑着的人被扔到车前一百米外",
        people="主角；倒戈后请求离开的强者；被送来的败者；远处看不懂的围观者",
        function_tag="活已经由别人干完，他只补最后一枪",
        cause="他的期限是第二天早上的进城任务，不是这场围杀",
        action_chain="倒戈者把败者五花大绑送上，自己停在一百米外，问能不能走；沉默几秒后他说没有别的事，对方连残骸都不敢捡，车队比来时更快离开；围观者用旁白解释这是不战；车开到绑着的人面前，车上的人补了一枪",
        interaction_chain="对方把自己说成正道，语气从邀功变成讨好。主角不解释为什么放过他。围观者各自补原因，没有人问到车里",
        conflict="胜负已经结束。剩下的是谁有资格离开，以及绑着的人还要不要活",
        turn="他本来可以再开火。他选择放走已经服软的人，只处死送到面前的人",
        result="一支公会成为过去。残骸留在地上，离开的人没拿",
        state_change="从准备硬仗变成被人称呼为大佬，并且还要赶路",
        payoff="远去的车队和一声枪响。大战没有发生",
        reusable="可以让强者把敌人送上门再求走。主角的理由应是下一个期限，不是再证明一次自己能打",
        form="一百米的距离、没人敢碰的残骸、车的阴影、一枪",
        function="把决战的余波写成送礼和离开",
        beat="绑人送来、问能不能走、沉默、放行、不敢捡、围观解释、补枪",
        payload={"action": 2, "interaction": 3, "information": 1, "emotion": 2, "decision": 2, "world": 2, "duration": 2, "character": 2},
        chain_steps=[
            "败者还想知道自己为什么被盟友打。坦克停在一百米外。",
            "倒戈者要活命并离开。主角要赶上第二天早上的进城期限。",
            "败者被绑好扔到车前。对方问没我事了吧。沉默之后他说没有别的事，走吧。车队连残骸都不捡。围观者用各种说法解释。车开到绑着的人面前，补一枪。",
            "对方把屠城说成正义。主角不接这句。围观者没有得到车里的回答。",
            "怀表只是温热，说明危险在对方感觉里已经过去。进城任务的钟点是他不恋战的原因。",
            "伸手不打笑脸人被他自己想过。枪响是对送来的人，不是对离开的人。",
            "兑现是人走了，地上多一具尸体，大战仍没有由他打。",
            "下一章再写谁来捡残骸。不要让他下车解释自己为什么强。",
        ],
    ),
    scene(
        scene_id="R03-S009",
        book_id="R03",
        chapter_id="R03-C0101",
        verification="reread",
        location_ref="CHAPTER_MAP R03-C0101 L24905-25175",
        place="雷还在湖上。随后五个本该死去的人浮出来",
        people="主角；队长；把雷当成自己恩主的人；五个从上一道题里回来的人",
        function_tag="死亡再次被取消，而且被人误会成因",
        cause="雷已经落下。光幕宣布水妖已死。他不能露出自己早就知道",
        action_chain="他先把雷说成雷电途径的恩主；对方真的相信并开始赞美；另一个人把功劳分给命运；他让所有可能的名字都赞美一遍；五个被献祭的人游上岸，说雷之后就浮起来了；队长猜是违规操作受罚，并害怕是主角刚才的问题导致惩罚；他提出可以抓着手腕回去，也可以留在这个世界；思考数秒后五人选择回去，因为陌生世界没有勇气",
        interaction_chain="赞美是一层层加上去的，用来掩盖他知道答案。队长的恐惧没有说破。五人先以为众人也被献祭。留下的选项由队长主动给出，利益和善意被叙述拆开",
        conflict="他需要隐藏解析。队长开始把他的话当成言出法随。五个活人打乱了刚才的死亡",
        turn="上一道题的死者也被送回。惩罚和救援叠在同一发雷上",
        result="众人回归。章末是另一边的疑问：为什么也在注视我的信徒。他们没有听见",
        state_change="从看完一场神罚，变成队里多了五个本不该活的人，队长多了一层怕",
        payoff="人浮上来。不是他们救的",
        reusable="已知答案之后，用错误归因把功劳推给别人。被取消的死亡如果接连发生，减员就更不可信",
        form="还在跳的雷、光幕的完成句、水面上的五个人、抓着的手腕",
        function="让规则替他们收场，并让队长误读原因",
        beat="宣布完成、把雷推给别人、赞美、人浮起、队长害怕提问、给出留下或回去、选择回去、听不见的疑问",
        payload={"action": 1, "interaction": 3, "information": 3, "emotion": 2, "decision": 2, "world": 2, "duration": 2, "character": 3},
        chain_steps=[
            "雷还在湖上。众人以为是雷劫。",
            "主角要让完成看起来像意外，而不能表现成他事先知道。",
            "光幕写水妖已死。他把雷说成同伴的恩主。赞美从雷电、命运、选择一路加到他自己的途径，最后一句只在心里。五个本该献祭死去的人游上岸。队长猜是违规受罚，并想起出发前的问题。他让五人抓手腕回归，也说可以留下。数秒后他们选择回去。",
            "同伴真的高兴自己被注视。队长没有质问。五人以为这边也被献祭。",
            "雷是谁打的，他猜到了但不说。章末另一边的疑问，场内没人听见。",
            "死亡名单又短了一截。提问被队长当成可能的原因。",
            "兑现是人回来了，以及一句他们听不见的注视。",
            "下一章不要再让同一批人死而复生。队长的怕可以留下，不必马上说破。",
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
    missing = [row["scene_id"] for row in ordered if not row.get("chain_steps")]
    if missing:
        raise SystemExit("no steps " + ",".join(missing))
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in ordered), encoding="utf-8")
    lines = [
        "# REFERENCE READING CHAINS",
        "",
        "每条八步对应已读正文。第102章之后没有写入。",
        "",
    ]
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

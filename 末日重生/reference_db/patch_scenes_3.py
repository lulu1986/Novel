import sys
raise SystemExit('RETIRED 2026-11-17: not a writing entry. Use 00_CONTROL/ACTIVE_MANIFEST.md')
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

UPDATES = [
    {
        "scene_id": "R06-S007",
        "book_id": "R06",
        "chapter_id": "R06-C0078",
        "verification": "reread",
        "location_ref": "CHAPTER_MAP R06-C0078 L13581-13749",
        "place": "附属城的熔炼间，然后是主角自己的房间",
        "people": "被派去投料的人；主角；来汇报亲属名额的随从",
        "function_tag": "能源可以熔成更多能源",
        "cause": "他要验证高密度能量块能不能再变成能量块，而且把可能的爆炸交给别人",
        "action_chain": "投料的人抱头蹲在掩体后；第一块被拆成光点后进度停在百分之九十九，出口没有东西；按指令投入第二块，立刻吐出一块新的；主角远程得知后说发电多了也没处用；亲属名额只占九百七十，因为很多人不知道家人还在不在，他下令去找；午夜对新块做到一百倍；随从扑上来阻止他用锤和刀切块；切下去变成细沙",
        "interaction_chain": "执行者哭着完成第二次投料。随从解释人口为什么比预想少。切块时随从抱住他的手，他把人支开，自己仍要试",
        "conflict": "能源闭环和能用的人口都不够按想象扩张。块本身切不开",
        "turn": "熔炼成功。一百倍也成功。物理分割失败，变成不能当整块用的沙",
        "result": "能源稀缺被他说成结束。亲属接送变成一项还要出门的任务。货币化的切割没有完成",
        "state_change": "从试验可能炸，变成确认可以循环，但块不能随便切开",
        "payoff": "出口吐出新块，以及一百个方块堆在面前。沙是章末的意外",
        "reusable": "闭环可以成立，但必须留下一种切不开、花不掉或找不到人用的残渣。不要让试验者的恐惧只换来毫无损失的成功",
        "form": "抱头蹲防、像素化的方块、晶蓝新块、锤子和一地细沙",
        "function": "把能量变成可复制的库存，同时让分割失败",
        "beat": "他人投料、第一次无输出、第二次吐出、宣布没处用、亲属名额少于预期、一百倍、切块崩成沙",
        "payload": {"action": 3, "interaction": 2, "information": 3, "emotion": 2, "decision": 2, "world": 2, "duration": 2, "character": 2},
        "chain_steps": [
            "熔炼间里，执行者把一块能量立方投进炉，然后抱头蹲到掩体后。",
            "主角要证明能量可以再生，并且不自己站在炉前。",
            "第一块分解成光点，进度停在最后一步，出口是空的。按事先的指令投入第二块，新块被吐出来。午夜他把新块复制成一百块，再用刀和锤去切。",
            "执行者哭着做完。随从说直系亲属只占九百七十个名额，因为许多人不知道家人是否还活着。切的时候随从扑上来拦。",
            "空输出要不要继续投，是他提前说的。切开会变成沙，是刀落下之后才知道。",
            "爆炸没有发生。闭环成立。分割失败。",
            "兑现是一百块，以及一地蓝色细沙。",
            "下一场若还写缺电，就和这章冲突。缺的应改成找得到的人和切得开的份额。",
        ],
    },
    {
        "scene_id": "R06-S009",
        "book_id": "R06",
        "chapter_id": "R06-C0100",
        "verification": "reread",
        "location_ref": "CHAPTER_MAP R06-C0100 L17047-17179",
        "place": "五座刚造出的二级城旁边，以及四百公里外一座准备动身的黑城",
        "people": "主角；管行政的随从；另一座城里争论要不要接悬赏的高层",
        "function_tag": "悬赏把敌人的位置变成别人的订单",
        "cause": "五座新城若按满编造武器，二级材料会立刻空。合格的驾驶员也不够",
        "action_chain": "城先用代号，正式名字推迟；元老当城主，行政小组派下去；他拒绝一次造满，只按现有战斗人员生产；三天后不论活化金属是否产出都要公开通缉；悬赏写明坐标、猎狗、猎人和整队的价，并声明每天主动通报自己的位置、三倍收购材料；远处的城从害怕追踪到投票出发",
        "interaction_chain": "随从交出缺口报告。他不惊讶。黑城里有人说钱可能是陷阱，有人说不交押金就去赌。城主在过半赞同后下令出发",
        "conflict": "装备缺口是真的。悬赏数字大到第一反应是不信",
        "turn": "他自己把位置报出去，让情报来找他，而不是他去找牧猎队",
        "result": "本章没有打响。一艘擅长隐蔽的城已经朝可见的红点移动",
        "state_change": "从资源不够武装五座城，变成用订单让别的城承担追踪",
        "payoff": "价目本身，以及远处投票通过的那一下",
        "reusable": "先写出造不满的人员和材料，再把悬赏做成不交押金的赌。发布者要每天暴露自己的位置，否则订单没有风险",
        "form": "五座新城、一份造不满的清单、一条被远处读到的悬赏、夜里启动的黑城",
        "function": "用钱把战争外包，同时留下人不够的限制",
        "beat": "暂不命名、按人数生产、宣布三日后扬名、写出价目和每日自报位置、远处争论、过半出发",
        "payload": {"action": 1, "interaction": 3, "information": 3, "emotion": 1, "decision": 3, "world": 3, "duration": 2, "character": 2},
        "chain_steps": [
            "五座二级城刚有代号。随从把军备缺口放到桌上。",
            "他要让区域知道联盟存在，同时不能造出没有人开的装备。",
            "只按现有战斗人员生产。三天后发布通缉：报固定基地、报实时坐标、杀猎狗或猎人、全歼一队，价格从数百万到一亿。每天零点通报自己的位置，材料三倍收购。",
            "远处的高层分成怕暴露和想赌一把。没有押金成为赞成的理由。过半之后城主才挥手。",
            "活化金属没有进度。牧猎队不隐藏，所以雷达看得到，这是出发一方知道的。",
            "数字大到不可信，仍有人出发。他这边还没见到情报。",
            "兑现是订单发出去，以及一艘城在夜里启动。",
            "下一章再写情报到没到、钱给没给。不要在发布章里把目标打完。",
        ],
    },
]


def main() -> None:
    path = ROOT / "SCENE_DATABASE.jsonl"
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    by_id = {row["scene_id"]: row for row in rows}
    for row in UPDATES:
        if row["scene_id"] not in by_id:
            raise SystemExit(row["scene_id"])
        by_id[row["scene_id"]] = row
    ordered = list(by_id.values())
    ordered.sort(key=lambda row: (not row.get("chain_steps"), row["scene_id"]))
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in ordered), encoding="utf-8")
    lines = [
        "# REFERENCE READING CHAINS",
        "",
        "只收已经按正文写了八步的场景。没有八步的不放进这份链。",
        "reread_partial 只覆盖位置行写明的范围。",
        "",
    ]
    count = 0
    for row in ordered:
        if not row.get("chain_steps"):
            continue
        lines.append(f"## {row['scene_id']}｜{row['chapter_id']}｜{row['function_tag']}")
        lines.append("")
        lines.append(f"证据：{row['verification']}。位置：{row['location_ref']}。")
        lines.append("")
        for i, step in enumerate(row["chain_steps"], 1):
            lines.append(f"{i}. {step}")
        lines.append("")
        lines.append("不可照搬：" + row["reusable"])
        lines.append("")
        count += 1
    (ROOT / "REFERENCE_READING_CHAINS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    from collections import Counter
    print(Counter(r["verification"] for r in ordered), "chains", count)


if __name__ == "__main__":
    raise SystemExit("historical patch disabled; use 02_SCENE_DATABASE/import_research.py")

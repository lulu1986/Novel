# -*- coding: utf-8 -*-
from pathlib import Path
import csv

base = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了")

# Update CSV Ch43-46 true ledger + attrs
csv_path = base / "Ch1-100_执行总表.csv"
with csv_path.open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.reader(f))
h = rows[0]

def setf(r, name, val):
    i = h.index(name)
    while len(r) <= i:
        r.append("")
    r[i] = val

for r in rows[1:]:
    if not r or not r[0].isdigit():
        continue
    ch = int(r[0])
    if ch == 43:
        setf(r, "英超(场/进/助)", "13/4/15")
        setf(r, "全赛事(场/进/助)", "17/4/16")
        setf(r, "助攻榜", "~3")
        setf(r, "女主短信", "无")
        setf(r, "女主互动", "无")
    elif ch == 44:
        setf(r, "英超(场/进/助)", "13/4/15")
        setf(r, "全赛事(场/进/助)", "17/4/16")
        setf(r, "本场贡献", "阶段目标助攻榜前三+加练①混练")
        setf(r, "比分过程", "无赛｜加练日")
        setf(r, "本章属性Δ", "加练；停球79→80；平衡77→78")
        setf(r, "配角日常", "扎卡劝别跑废；队医喊停")
        setf(r, "女主互动", "当面问加练｜嘴笨说盯榜")
        setf(r, "女主短信", "无")
        setf(r, "停球", "80")
        setf(r, "平衡", "78")
        setf(r, "身体对抗", "67")
    elif ch == 45:
        setf(r, "英超(场/进/助)", "14/4/16")
        setf(r, "全赛事(场/进/助)", "18/4/17")
        setf(r, "助攻榜", "~2")
        setf(r, "拉卡英超进球", "11")
        setf(r, "本场贡献", "斯旺西客场·喂饼中卫身后1助")
        setf(r, "比分过程", "终场阿1-0斯旺西｜模式:嘴炮中卫社死·本方@18′拉卡←林越｜林越官方:+0球+1助｜真账助攻15→16")
        setf(r, "赛前发布会", "费尔南德斯赛前放话✓")
        setf(r, "赛后发布会", "混合区原话回放社死✓")
        setf(r, "记者采访", "周启明一问故意？细节留给回放✓")
        setf(r, "球迷场外", "客队席红白硬撑")
        setf(r, "配角日常", "更衣室学嘴炮；拉卡请客功能饮料")
        setf(r, "女主互动", "无")
        setf(r, "女主短信", "无")
        setf(r, "停球", "80")
        setf(r, "平衡", "78")
        setf(r, "身体对抗", "67")
    elif ch == 46:
        setf(r, "英超(场/进/助)", "15/4/19")
        setf(r, "全赛事(场/进/助)", "19/4/20")
        setf(r, "助攻榜", "~2")
        setf(r, "拉卡英超进球", "12")
        setf(r, "本场贡献", "哈德斯客场3助爽局")
        setf(r, "比分过程", "终场阿3-0哈德斯｜吉鲁←林；桑切斯←林；拉卡←林｜林越官方:+0球+3助｜真账16→19｜禁半程封顶假账")
        setf(r, "本章属性Δ", "直塞84→86；球商91→92")
        setf(r, "赛后发布会", "对方主帅认栽✓")
        setf(r, "记者采访", "艾米问三助手感✓")
        setf(r, "球迷场外", "客队席数据压场")
        setf(r, "配角日常", "三助庆祝")
        setf(r, "女主互动", "无")
        setf(r, "女主短信", "无")
        setf(r, "直塞", "86")
        setf(r, "球商", "92")
        setf(r, "停球", "80")
        setf(r, "平衡", "78")
        setf(r, "身体对抗", "67")

with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
    csv.writer(f).writerows(rows)

# PASS table
pass_path = base / "参考模块数据库" / "传球菜式_已用章.md"
pt = pass_path.read_text(encoding="utf-8")
# update PASS-09, PASS-14, PASS-15
def bump_pass(text, pid, ch, name_hint=""):
    lines = text.splitlines()
    out = []
    for line in lines:
        if line.startswith("| %s "%pid) or line.startswith("|%s "%pid):
            parts = [x.strip() for x in line.strip("|").split("|")]
            # id, name, used, count, max, status
            if len(parts) >= 6:
                used = parts[2]
                if used in ("—", "-", ""):
                    parts[2] = str(ch)
                    parts[3] = "1"
                else:
                    if str(ch) not in used:
                        parts[2] = used + ";" + str(ch)
                        parts[3] = str(int(parts[3]) + 1)
                cnt = int(parts[3]); mx = int(parts[4])
                parts[5] = "**已满·禁再用**" if cnt >= mx else ("可再用 %d 次" % (mx - cnt))
                line = "| " + " | ".join(parts) + " |"
        out.append(line)
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")

pt = bump_pass(pt, "PASS-09", 45)
pt = bump_pass(pt, "PASS-14", 46)
pt = bump_pass(pt, "PASS-15", 46)
# third assist outer foot - use PASS-20 style 中卫身前
pt = bump_pass(pt, "PASS-20", 46)
if "Ch44" not in pt:
    pt += "\n| Ch44 | 加练无关键传球 | — | 阶段目标+混练 |\n"
if "Ch45 斯旺西" not in pt:
    pt += "| Ch45 斯旺西 | 拉卡←林身后 | PASS-09 | 嘴炮中卫社死 |\n"
if "Ch46 哈德斯" not in pt:
    pt += "| Ch46 哈德斯 | 吉鲁←任意球搓 | PASS-14 |\n| Ch46 哈德斯 | 桑切斯←撞墙回敲 | PASS-15 |\n| Ch46 哈德斯 | 拉卡←外脚背 | PASS-20 |\n"
pass_path.write_text(pt, encoding="utf-8")

# 章节选用记录 append
rec = base / "参考模块数据库" / "章节选用记录.md"
rt = rec.read_text(encoding="utf-8")
if "### Ch44" not in rt:
    rt += """

### Ch44　助攻榜前三
- 命中：`SYS-001`、`SOL`、`TALK-010`类、`M03/LISA`当面（无短信）、加练①混练　【已用】
- 女主短信：无
- 属性：停球79→80；平衡77→78

### Ch45　喂饼社死
- 命中：`TUN`、`M01`、`M09`、`M10`、`M13`、`PASS-09`、`TMK`请客功能饮料　【已用】
- 女主短信：无
- 真账助攻：15→16

### Ch46　哈德斯三助
- 命中：`M01`、`M09`、`M13`、`PASS-14`、`PASS-15`、`PASS-20`、`SYS-002`　【已用】
- 女主短信：无
- 真账助攻：16→19；直塞84→86；球商91→92
"""
    rec.write_text(rt, encoding="utf-8")

print("csv+pass+record updated")

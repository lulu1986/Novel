# -*- coding: utf-8 -*-
"""Pass3: write 本书已用章 into CSV + quickref usage file."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Quick-ref IDs used in body Ch1-36 (after 4-pass review). Format: id -> chapters
USED = {
    "TALK-001": "",  # 腿酸对话已从5200后清空；旧章若有另计
    "TALK-003": "21",  # 肋部直塞回放
    "TALK-005": "21",  # 普利斯脸黑
    "TALK-007": "2;19",  # 功能饮料请客；Ch23仅公寓灌饮料非请客
    "TALK-008": "10;13;16;21",
    "TALK-010": "19;20",  # 铁桶话题（Ch21已减）
    "REC-001": "20",
    "REC-002": "20;35",
    "REC-003": "18;20",
    "REC-005": "18",  # 压缩腿套仅Ch18保留
    "REC-006": "",  # 蛋白粉已清空连用
    "REC-007": "23;35",  # 湿毛巾
    "REC-010": "21;32",
    "REC-011": "32",  # 肩背拉伸带
    "REC-016": "10;11",  # 真伤/吉鲁
    "SMS-002": "14",
    "SMS-003": "23",  # 热图当面/带走
    "SMS-004": "10;18;24",
    "SMS-007": "21",  # 剪好了来拿
    "SMS-009": "21;32",  # 热图抽段
    "BUS-001": "20;22;24;26;29;31;35",
    "LISA-LOOK-LECTURE": "13",  # 全书仅Ch13保留完整「上场看一眼」嘱托；其后已删套话
    "SYS-001": "多章",
    "COM-002": "比赛章",
    "COM-003": "比赛章",
}

# Write dedicated tracking CSV for quick-ref
out_csv = ROOT / "速查_本书已用章.csv"
with out_csv.open("w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(["条目ID", "模块速查", "本书已用章", "备注"])
    rows = [
        ("TALK-001", "队友闲聊", "（5200后已清空）", "勿再写腿酸不酸开场"),
        ("TALK-003", "队友闲聊", "21", "肋部直塞回放"),
        ("TALK-005", "队友闲聊", "21", "普利斯脸黑"),
        ("TALK-007", "队友闲聊", "2;19", "功能饮料请客；Ch23公寓灌饮料≠请客"),
        ("TALK-008", "队友闲聊", "10;13;16;21", "请吃饭"),
        ("TALK-010", "队友闲聊", "19;20", "铁桶话题Ch21已改掉复读"),
        ("REC-001", "恢复", "20", "按摩师"),
        ("REC-002", "恢复", "20;35", "香蕉/电解质"),
        ("REC-003", "恢复", "18;20", "地毯拉伸"),
        ("REC-005", "恢复", "18", "压缩腿套——Ch23/33已换掉"),
        ("REC-007", "恢复", "23;35", "湿毛巾"),
        ("REC-010", "恢复", "21;32", "肌贴"),
        ("REC-011", "恢复", "32", "肩背拉伸"),
        ("REC-016", "恢复", "10;11", "仅真伤/吉鲁"),
        ("SMS-007", "女友短信", "21", "热图课后来拿——非看一眼套话"),
        ("SMS-009", "女友短信", "21;32", "热图抽段"),
        ("LISA-LOOK", "恋爱/摄像区", "13", "完整嘱托仅Ch13；Ch16/21/23/29/32已改为战术/交片"),
        ("BAN-抬手回了一下算听见", "通道", "已清空", "改应话/扬下巴/比心"),
        ("BAN-腿比嗓子", "对白", "已清空", "原Ch20"),
    ]
    w.writerows(rows)

# Patch 用量对账.csv 本书已用章 for M-level if empty and we have mapping — skip heavy; append summary sheet note
usage_note = ROOT / "用量对账_速查补充说明.md"
usage_note.write_text(
    """# 用量对账 · 速查补充

主文件 `用量对账.csv` 管 M01—M19 章级精读条。

**速查编号（TALK/REC/SMS/BUS…）的「本书已用章」** 以本目录为准：

- [`速查_本书已用章.csv`](速查_本书已用章.csv)
- [`章节选用记录.md`](章节选用记录.md)
- [`审查_5200起_第1遍.md`](审查_5200起_第1遍.md)（扫描底稿；改文后数字会变）

写 Ch37+ 前：打开 `速查_本书已用章.csv`，已填章号的条目勿连场复用。
""",
    encoding="utf-8",
)

# Update 速查 header markers
talk = ROOT / "速查_队友闲聊与恢复池.md"
text = talk.read_text(encoding="utf-8")
old_marker = None
# replace the Ch1-36 已用标记 block
import re

new_block = """> **Ch1—36 已用标记（四遍审查后 · 写新章先看 `速查_本书已用章.csv`）**：  
> TALK-003【已用】Ch21｜TALK-005【已用】Ch21｜TALK-007【已用】Ch2,19｜TALK-008【已用】Ch10,13,16,21｜TALK-010【已用】Ch19–20｜  
> TALK-001腿酸开场【5200后已清空·禁再写】｜  
> REC-001【已用】Ch20｜REC-002【已用】Ch20,35｜REC-003【已用】Ch18,20｜REC-005压缩腿套【已用】仅Ch18｜REC-007【已用】Ch23,35｜REC-010【已用】Ch21,32｜REC-011【已用】Ch32｜REC-016【已用】仅Ch10真伤+Ch11吉鲁｜  
> 丽莎「上场看一眼/盯球」完整嘱托【已用】仅Ch13｜其后章改为交片/热图/对手战术，禁复读套话
"""

text2 = re.sub(
    r"> \*\*Ch1—36 已用标记.*?(?=\n---)",
    new_block + "\n",
    text,
    count=1,
    flags=re.S,
)
if text2 == text:
    # insert after hard constraint paragraph
    text2 = text.replace(
        "硬约束：禁「你还首发／老板多半让你上」；十七岁主角禁请喝酒（用吃饭/功能饮料）；冰袋仅真伤。\n",
        "硬约束：禁「你还首发／老板多半让你上」；十七岁主角禁请喝酒（用吃饭/功能饮料）；冰袋仅真伤。\n\n"
        + new_block
        + "\n",
        1,
    )
talk.write_text(text2, encoding="utf-8")
print("wrote", out_csv)
print("updated", talk.name)

# -*- coding: utf-8 -*-
"""Fail an instruction file that submits a two-line event as a finished chapter.

Canonical codes (MASTER_TABLES / Manifest). Diagnostic names are aliases only.

  py -3 流水线/capacity_gate.py 流水线/logs/指令_xxx.md
Exit 0 pass, 1 fail. Does not rewrite the novel.
"""
import re
import sys
from pathlib import Path

HAN = re.compile(r"[\u4e00-\u9fff]")


def hanzi(text):
    return len(HAN.findall(text))


def chinese_number(token):
    if token.isdigit():
        return int(token)
    digit = {"零": 0, "一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}
    if token == "十":
        return 10
    if token.startswith("十"):
        return 10 + digit[token[1]]
    if "十" in token:
        left, right = token.split("十", 1)
        return digit[left] * 10 + (digit[right] if right else 0)
    return digit[token]


def chapters(text):
    parts = re.split(r"\n(?=# 第)", text)
    out = []
    for part in parts:
        match = re.match(r"# 第([0-9]+|[一二三四五六七八九十]+)章", part)
        if match:
            out.append((chinese_number(match.group(1)), part))
    return out


def write_blocks(chapter):
    blocks = []
    for match in re.finditer(r"\*\*写：\*\*(.*?)(?=\*\*STOP：\*\*|\n## |\n# 第|\Z)", chapter, re.S):
        blocks.append(match.group(1))
    return blocks


def judge(number, body):
    """Return a list of (canonical, alias, detail). Empty means this chapter passes."""
    if "本章不写正文" in body and not write_blocks(body):
        return []
    blocks = write_blocks(body)
    total = sum(hanzi(block) for block in blocks)
    stops_early = "即停" in body or "写短" in body
    no_source = "无对应原文" in body or "本书自己的" in body and "REFERENCE MAP" in body and "参考书：无对应原文" in body
    searched = "检索候选" in body or "scene_id:" in body and "CANDIDATE" in body
    fails = []
    if blocks and total < 180 and stops_early:
        fails.append((
            "CAPACITY_GATE_HOLD",
            "PART_B_OVERCOMPRESSION",
            f"第{number}章写段汉字{total}，并要求即停，边界前没有可执行的阅读过程",
        ))
    if blocks and total < 180 and ("通知" in body or "应了一声" in body or "应一声" in body):
        fails.append((
            "LOGISTICS_ONLY_SCENE",
            "LOGISTICS_ONLY_SCENE",
            f"第{number}章只剩通知、应答或离开",
        ))
    if blocks and ("无可用连续段" in body or "容量结论：不足" in body or "借用功能：无" in body):
        fails.append((
            "CAPACITY_GATE_HOLD",
            "UNCOMPENSATED_FUNCTION_LOSS",
            f"第{number}章没有补上连续阅读过程，仍提交了写段",
        ))
    if "参考书：无对应原文" in body and not searched:
        fails.append((
            "NARRATIVE_MAP_MISSING",
            "NO_VALID_REFERENCE_REPLACEMENT",
            f"第{number}章写了无对应原文，文件里没有检索候选",
        ))
    if "只借一部分" in body and "参考 Beat" in body:
        beat = ""
        match = re.search(r"参考 Beat：(.*)", body)
        if match:
            beat = match.group(1)
        turns = beat.count("→") + beat.count("。")
        if turns <= 1 and total < 180:
            fails.append((
                "TURN_COLLAPSE",
                "INSUFFICIENT_READING_CHAIN",
                f"第{number}章参考 Beat 不足两个转折，写段汉字{total}",
            ))
    return fails


def cancelled_core_plot(text):
    """A cancelled core event must go back to upstream planning.

    Historical maps may remain. They must not still be mapped onto a live chapter,
    and the file must contain an upstream plan before PART B is treated as ready.
    """
    if "核心事件已取消" not in text and "GAP STATUS：CANCEL" not in text:
        return []
    fails = []
    if "上游规划" not in text:
        fails.append((
            "CAPACITY_GATE_HOLD",
            "PLOT_CANCELLED_RETURN_UPSTREAM",
            "核心事件已取消，文件里没有上游规划，不能进入可执行 PART B",
        ))
    for part in re.split(r"\n(?=RM\d+)", text):
        if not part.startswith("RM"):
            continue
        part = part.split("\n# ", 1)[0]
        if "映射段落：第" not in part:
            continue
        if "已撤销" in part:
            continue
        if any(word in part for word in ("换帅通知", "马钦", "加列戈离任", "新教练进门")):
            fails.append((
                "CAPACITY_GATE_HOLD",
                "PLOT_CANCELLED_RETURN_UPSTREAM",
                "已取消的换帅地图仍映射在可执行 RM 上",
            ))
    for match in re.finditer(r"\*\*写：\*\*(.{0,500})", text, re.S):
        chunk = match.group(1)
        if any(word in chunk for word in ("马钦", "不再担任", "换帅")):
            fails.append((
                "CAPACITY_GATE_HOLD",
                "PLOT_CANCELLED_RETURN_UPSTREAM",
                "已取消的换帅事件仍写在 PART B 的写段里",
            ))
            break
    return fails


def maps_by_chapter(text):
    grouped = {}
    for part in re.split(r"\n(?=RM\d+)", text):
        part = part.split("\n# ", 1)[0]
        for number in re.findall(r"映射段落：第(\d+)章", part):
            grouped[int(number)] = grouped.get(int(number), "") + "\n" + part
    return grouped


def audit_block(text, found):
    """New instructions must show the audit. Old files before chapter 71 stay as they are."""
    if not found or min(number for number, _body in found) < 71:
        return []
    missing = []
    if "REFERENCE MAP" not in text:
        missing.append("REFERENCE MAP")
    if "原文行号" not in text and "L" not in text:
        missing.append("原文行号")
    if "删除内容" not in text and "删除" not in text:
        missing.append("删除")
    if "本书改成什么" not in text and "替换" not in text:
        missing.append("替换")
    if "2500" not in text:
        missing.append("2500字审查")
    if "执行记录" not in text:
        missing.append("执行记录")
    if not any(word in text for word in ("VERIFIED", "PARTIAL", "ADAPT", "ORIGINAL", "DROP")):
        missing.append("来源状态")
    if not any(word in text for word in ("TODO", "IN_PROGRESS", "DONE", "PASS", "REVISE", "BLOCKED")):
        missing.append("步骤状态")
    if not missing:
        return []
    return [(
        "CAPACITY_GATE_HOLD",
        "AUDIT_BLOCK_MISSING",
        "第71章起的指令缺审计：" + "、".join(missing) + "。不能当定稿",
    )]


def chain_before_write(text):
    """Unread source chapters are not exclusions. A gap write needs the chain first."""
    fails = []
    if "尚未阅读" in text and "已排除" in text:
        fails.append((
            "CAPACITY_GATE_HOLD",
            "UNREAD_TREATED_AS_EXCLUDED",
            "尚未阅读的章节不能写成已排除",
        ))
    if "**写：**" in text and "空窗剧情链" in text and "PLOT FUNCTION CHAIN" not in text:
        fails.append((
            "CAPACITY_GATE_HOLD",
            "CHAIN_BEFORE_CAPACITY",
            "空窗先要有剧情功能链，再进入写段",
        ))
    return fails


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        print("usage: capacity_gate.py <instruction.md>")
        return 2
    path = Path(sys.argv[1])
    text = path.read_text(encoding="utf-8")
    found = chapters(text)
    if not found:
        print("NO_CHAPTERS", path)
        return 1
    linked = maps_by_chapter(text)
    failed = False
    for code, alias, detail in chain_before_write(text) + cancelled_core_plot(text) + audit_block(text, found):
        failed = True
        print(f"FAIL\t{code}\t{alias}\t{detail}")
    for number, body in found:
        if "｜审计" in body.split("\n", 1)[0]:
            continue
        rows = judge(number, body + linked.get(number, ""))
        total = sum(hanzi(block) for block in write_blocks(body))
        if not rows:
            mark = "WARN_SHORT" if 0 < total < 150 else "PASS"
            print(f"{mark}\t第{number}章\t写段汉字{total}")
            continue
        failed = True
        for code, alias, detail in rows:
            print(f"FAIL\t{code}\t{alias}\t{detail}")
    print("RESULT", "FAIL" if failed else "PASS", path.name, "chapters", len(found))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

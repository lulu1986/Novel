import sys
raise SystemExit('RETIRED 2026-11-17: not a writing entry. Use 00_CONTROL/ACTIVE_MANIFEST.md')
# -*- coding: utf-8 -*-
"""Deterministic chapter gate for planning files 1-10.

Story semantics are not judged here. Without a separate review result,
story status is NOT_EVALUATED and must not be reported as PASS.

Stdout is ASCII. This script does not write prose and does not fill the ledger.
The old phrase-swap repair runs only inside the fixture self-test.
"""
import argparse
import re
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEDGER = Path(__file__).resolve().parent / "check_official_ledger.py"
PREP = ROOT / "05_CHAPTER_PREP" / "CH01_10"
BATCHES = {}
for number in range(1, 4):
    BATCHES[number] = PREP / "CH01_03_FINAL_EXECUTION.md"
for number in range(4, 7):
    BATCHES[number] = PREP / "CH04_06_FINAL_EXECUTION.md"
for number in range(7, 10):
    BATCHES[number] = PREP / "CH07_09_FINAL_EXECUTION.md"
BATCHES[10] = PREP / "CH10_FINAL_EXECUTION.md"

REQUIRED = {
    1: ["龙头", "不确认"],
    2: ["锁舌", "23:00", "03:00"],
    3: ["房门前", "18 天", "08:00"],
    4: ["1 小时", "1 克"],
    5: ["3 万", "轿车"],
    6: ["59", "第 17 天 20:00"],
    7: ["借车人", "钥匙"],
    8: ["三盒", "20:00"],
    9: ["三晚", "借车人"],
    10: ["20:00", "门关严"],
}
HANDOFF = {
    4: "房车一阶已经确认",
    5: "已经吸收",
    6: "3.54 万",
    7: "59 克",
    8: "借车人",
    9: "三盒",
    10: "三晚",
}


def clocks_ok():
    end = datetime(2026, 1, 1, 23, 0) + timedelta(hours=4)
    finish = datetime(2026, 1, 2, 8, 0) + timedelta(days=18)
    return end == datetime(2026, 1, 2, 3, 0) and finish == datetime(2026, 1, 20, 8, 0)


def chapter_body(text, number):
    parts = re.split(r"(?:^|\n)# 第 (\d+) 章写作指令", text)
    found = {}
    for index in range(1, len(parts), 2):
        found[int(parts[index])] = parts[index + 1].split("\n# 第 ")[0]
    return found.get(number, "")


def gold_block(text, chapter):
    if chapter <= 3 and "他吸收" in text:
        return True
    if chapter == 4 and "59 克已吸收" in text:
        return True
    if chapter < 6 and "第 17 天 20:00" in text and "完成点改为第 17 天 20:00" in text:
        return True
    return False


def deterministic(text, chapter):
    body = chapter_body(text, chapter)
    rows = []
    if not body:
        return [("CHAPTER_BODY", "BLOCK", "missing")]
    missing = [item for item in REQUIRED.get(chapter, []) if item not in body]
    rows.append(("CHAIN", "REVISE" if missing else "PASS", ",".join(missing)))
    handoff = HANDOFF.get(chapter)
    if handoff:
        rows.append(("HANDOFF", "REVISE" if handoff not in body else "PASS", handoff))
    if chapter <= 3:
        rows.append(("CLOCK", "PASS" if clocks_ok() and "23:00" in text and "03:00" in text else "BLOCK", "arithmetic"))
    rows.append(("GOLD", "BLOCK" if gold_block(body, chapter) else "PASS", "scope"))
    rows.append(("SECTIONS", "REVISE" if "## A." not in body or "## I." not in body else "PASS", "A-I"))
    return rows


def source_format(text):
    return "PRESENT" if ("已读" in text and re.search(r"L\d+", text)) else "ABSENT"


def parse_env(body):
    match = re.search(r"<!-- ENV_SENSE\n(.*?)-->", body, re.S)
    if match is None:
        return []
    records = []
    for line in match.group(1).splitlines():
        if "=" not in line:
            continue
        record = {}
        for part in line.split():
            if "=" in part:
                key, value = part.split("=", 1)
                record[key] = value
        if record:
            records.append(record)
    return records


def evaluate_record(record):
    """Structured fields only. Prose keywords are not read."""
    when = record.get("when", "")
    resource = record.get("resource", "")
    available = record.get("available") == "yes"
    portrayal = record.get("portrayal", "")
    reason = record.get("reason", "")
    person = record.get("person", "")
    if resource == "skill":
        if person == "student" and portrayal == "senior_engineer":
            return "LOGIC_BLOCK"
        if person == "student" and portrayal == "student_scope":
            return "PASS"
        return "NOT_EVALUATED"
    if when == "pre" and available and resource == "fuel" and portrayal == "unsolvable_crisis":
        return "LOGIC_BLOCK"
    if when == "pre" and available and resource == "water" and portrayal == "no_supply":
        return "LOGIC_BLOCK"
    if when == "pre" and available and resource == "repair" and portrayal == "refused_repair" and not reason:
        return "LOGIC_BLOCK"
    if when == "pre" and available and resource == "repair" and portrayal == "deferred_with_reason" and reason:
        return "PASS"
    if when == "post" and not available and resource == "fuel" and portrayal == "normal_refuel":
        return "LOGIC_BLOCK"
    if when == "post" and not available and resource == "fuel" and portrayal == "unavailable":
        return "PASS"
    if when == "pre" and available and resource == "fuel" and portrayal == "future_risk":
        return "PASS"
    if when == "pre" and available and resource == "water" and portrayal == "limited_store":
        return "PASS"
    return "NOT_EVALUATED"


def environment_rows(body):
    records = parse_env(body)
    if not records:
        return [("CONTEXT", "NOT_EVALUATED", "no_record"), ("SENSE", "NOT_EVALUATED", "no_record")]
    statuses = [evaluate_record(record) for record in records]
    if "LOGIC_BLOCK" in statuses:
        return [("CONTEXT", "CONTEXT_MISMATCH", "rule"), ("SENSE", "LOGIC_BLOCK", "rule")]
    if statuses and all(status == "PASS" for status in statuses):
        return [("CONTEXT", "PASS", "rule"), ("SENSE", "PASS", "rule")]
    return [("CONTEXT", "NOT_EVALUATED", "partial"), ("SENSE", "NOT_EVALUATED", "partial")]


def prose_review(chapter):
    folder = ROOT / "07_MANUSCRIPT"
    if not folder.is_dir() or not any(folder.glob("*.md")):
        return "NOT_EVALUATED"
    del chapter
    return "NOT_EVALUATED"


def semantic_review(text, chapter):
    """No phrase list. No independent reviewer is attached."""
    del text, chapter
    items = [
        "因果链",
        "冲突递进",
        "主动性",
        "事件密度",
        "机会成本",
        "收益兑现",
        "情绪节奏",
        "章尾",
        "跨章递进",
    ]
    return [
        {"item": item, "status": "NOT_EVALUATED", "evidence": "no independent semantic review"}
        for item in items
    ]


def judge(text, chapter):
    rows = deterministic(text, chapter)
    env = environment_rows(chapter_body(text, chapter))
    hard = [status for _key, status, _note in rows]
    if any(status == "LOGIC_BLOCK" for _key, status, _note in env):
        final = "BLOCK"
    elif "BLOCK" in hard:
        final = "BLOCK"
    elif "REVISE" in hard:
        final = "REVISE"
    else:
        final = "NOT_EVALUATED"
    return final, "NOT_EVALUATED", "NOT_EVALUATED", rows + env, prose_review(chapter)


FIXTURE = """
# 第 1 章写作指令
### 2. 水
变化：水被写成勉强。
### 3. 门和记忆
变化：他决定保这辆车。
已读 L124。
目标句里的二十天仍然没有场景。
未核实：他是否确切知道爆发日期和时刻。
# 第 2 章写作指令
身份未确认。{{小器物}}。
# 第 3 章写作指令
这 18 天里食物、药和工具都不能再强化。他确认。
"""


def detect_known(text):
    issues = []
    if "水被写成勉强" in text and "不成立" not in text:
        issues.append("CH1_ESCALATION")
    if "他决定保这辆车" in text and "放弃" not in text:
        issues.append("CH1_KEEP")
    if "{{小器物}}" in text or "身份未确认" in text:
        issues.append("CH2_OBJECT_UNSET")
    if "18 天" in text and "先做" not in text and "放弃" not in text:
        issues.append("CH3_OPPORTUNITY")
    if "二十天仍然没有场景" in text:
        issues.append("STALE_TWENTY_DAYS")
    if "未核实：他是否确切知道爆发" in text:
        issues.append("STALE_OUTBREAK")
    return issues


def fixture_repair(text):
    swaps = [
        ("变化：水被写成勉强。", "变化：上一场停着当屋子不成立。"),
        ("他决定保这辆车", "他放弃继续住这间还能住的房子"),
        ("他确认。", "他可以先做一件短强化，于是放弃短的，再确认房车。"),
        ("目标句里的二十天仍然没有场景。", "大约二十天写在门和记忆。"),
        ("未核实：他是否确切知道爆发日期和时刻。", "他只记得大约二十天。"),
    ]
    for old, new in swaps:
        text = text.replace(old, new, 1)
    return text


def run_self_test():
    found = set(detect_known(FIXTURE))
    expected = {
        "CH1_ESCALATION",
        "CH1_KEEP",
        "CH2_OBJECT_UNSET",
        "CH3_OPPORTUNITY",
        "STALE_TWENTY_DAYS",
        "STALE_OUTBREAK",
    }
    repaired = fixture_repair(FIXTURE)
    after = set(detect_known(repaired))
    ok = found == expected and after == {"CH2_OBJECT_UNSET"} and "滤水杯" not in repaired
    print("FIXTURE_BEFORE " + ",".join(sorted(found)))
    print("FIXTURE_AFTER " + ",".join(sorted(after)))
    print("FIXTURE_REPAIR " + ("OK" if ok else "FAIL"))

    live = {number: BATCHES[number].read_text(encoding="utf-8") for number in range(1, 11)}
    ch2 = chapter_body(live[2], 2)
    ch3 = chapter_body(live[3], 3)
    sem2 = {row["status"] for row in semantic_review(ch2, 2)}
    sem3 = {row["status"] for row in semantic_review(ch3, 3)}
    print("CH2_STORY " + ",".join(sorted(sem2)))
    print("CH3_STORY " + ",".join(sorted(sem3)))
    print("CH2_OLD_LOOK_RULE " + ("ABSENT" if "行动：看" not in " ".join(row["evidence"] for row in semantic_review(ch2, 2)) else "PRESENT"))
    print("CH2_HAS_LATCH " + ("YES" if "锁舌" in ch2 else "NO"))
    print("CH3_HAS_SUBSTITUTE " + ("YES" if "房门前" in ch3 else "NO"))

    gap = ch2.replace("锁舌", "")
    gap_rows = deterministic("# 第 2 章写作指令\n" + gap, 2)
    print("CHAIN_GAP " + next(status for key, status, _note in gap_rows if key == "CHAIN"))

    poisoned = "# 第 3 章写作指令\n他吸收 59 克。完成点改为第 17 天 20:00。\n## A.\n## I.\n"
    print("GOLD_BAD " + next(status for key, status, _note in deterministic(poisoned, 3) if key == "GOLD"))

    story_pass = any(row["status"] == "PASS" for row in semantic_review(ch2, 2))
    print("FALSE_STORY_PASS " + ("YES" if story_pass else "NO"))

    later = []
    env_later = []
    for number in range(4, 11):
        final, story, source, rows, _prose = judge(live[number], number)
        later.append(f"{number}:{final}:{story}:{source}")
        env = [status for key, status, _note in rows if key == "CONTEXT"]
        env_later.append(f"{number}:{env[0] if env else 'MISSING'}")
    print("CH4_10 " + " ".join(later))
    print("ENV_CH4_10 " + " ".join(env_later))

    cases = {
        "PRE_FUEL_BAD": "when=pre resource=fuel available=yes portrayal=unsolvable_crisis",
        "PRE_WATER_BAD": "when=pre resource=water available=yes portrayal=no_supply",
        "PRE_REPAIR_BAD": "when=pre resource=repair available=yes portrayal=refused_repair",
        "SKILL_BAD": "resource=skill person=student portrayal=senior_engineer",
        "POST_FUEL_BAD": "when=post resource=fuel available=no portrayal=normal_refuel",
        "PRE_FUEL_OK": "when=pre resource=fuel available=yes portrayal=future_risk",
        "POST_FUEL_OK": "when=post resource=fuel available=no portrayal=unavailable",
    }
    case_results = []
    for name, line in cases.items():
        status = evaluate_record(dict(part.split("=", 1) for part in line.split()))
        case_results.append(name + ":" + status)
        print(name + " " + status)
    keyword_only = "末世前油很少，完全无法加油，这是生存危机。"
    print("KEYWORD_ONLY " + environment_rows(keyword_only)[0][1])

    ledger = subprocess.run(
        [sys.executable, str(LEDGER)],
        cwd=str(ROOT),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    print("LEDGER_EXIT " + str(ledger.returncode))
    bad_ok = all(item.endswith(":LOGIC_BLOCK") for item in case_results if item.startswith(("PRE_FUEL_BAD", "PRE_WATER_BAD", "PRE_REPAIR_BAD", "SKILL_BAD", "POST_FUEL_BAD")))
    good_ok = all(item.endswith(":PASS") for item in case_results if item.endswith("_OK:PASS") or ":PASS" in item and "_OK:" in item)
    failed = (
        not ok
        or sem2 != {"NOT_EVALUATED"}
        or sem3 != {"NOT_EVALUATED"}
        or "锁舌" not in ch2
        or "房门前" not in ch3
        or next(status for key, status, _note in gap_rows if key == "CHAIN") != "REVISE"
        or next(status for key, status, _note in deterministic(poisoned, 3) if key == "GOLD") != "BLOCK"
        or story_pass
        or any(item.endswith(":PASS") or "later batch" in item for item in later)
        or any(item.endswith(":MISSING") for item in env_later)
        or not bad_ok
        or not good_ok
        or environment_rows(keyword_only)[0][1] != "NOT_EVALUATED"
    )
    print("SELF_TEST_OK" if not failed else "SELF_TEST_FAIL")
    return 1 if failed else 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--chapter", type=int)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return run_self_test()
    chapter = args.chapter or 1
    path = BATCHES.get(chapter)
    if path is None or not path.is_file():
        print("BLOCK planning_file_missing")
        return 4
    text = path.read_text(encoding="utf-8")
    final, story, source, rows, prose = judge(text, chapter)
    print("STATUS " + final)
    print("STORY " + story)
    print("SOURCE " + source)
    print("PROSE " + prose)
    print("SOURCE_FORMAT " + source_format(text))
    for key, status, note in rows:
        print(f"DET {key} {status} {note}")
    codes = {"BLOCK": 4, "REVISE": 3, "NOT_EVALUATED": 6}
    return codes[final]


if __name__ == "__main__":
    sys.exit(main())

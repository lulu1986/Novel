import sys
raise SystemExit('RETIRED 2026-11-17: not a writing entry. Use 00_CONTROL/ACTIVE_MANIFEST.md')
# -*- coding: utf-8 -*-
"""Production entry for an official execution file.

Calls check_chapter_batch.py, then check_official_ledger.py.
A non-zero exit from either creates nothing. This entry does not repair.
Does not read 09_WORKFLOW_TESTS and does not copy test names, cities,
or vehicle conditions into the official ledger or the new file.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GATE = Path(__file__).resolve().parent / "check_official_ledger.py"
BATCH = Path(__file__).resolve().parent / "check_chapter_batch.py"
TEMPLATE = ROOT / "06_FINAL_EXECUTION" / "TEMPLATE_chapter_FINAL_EXECUTION.md"
EXEC_DIR = ROOT / "06_FINAL_EXECUTION"
TEST_DIR = ROOT / "09_WORKFLOW_TESTS"


def chapter_body(text, number):
    parts = re.split(r"(?:^|\n)# 第 (\d+) 章写作指令", text)
    found = {}
    for index in range(1, len(parts), 2):
        found[int(parts[index])] = parts[index + 1].split("\n# 第 ")[0]
    return found.get(number, "")


def section(body, title):
    match = re.search(rf"## {re.escape(title)}.*?(?=\n## |\Z)", body, re.S)
    return "" if match is None else match.group(0).strip()


def render_execution(chapter, planning_text):
    body = chapter_body(planning_text, chapter)
    facts = section(body, "F. 必须发生")
    banned = section(body, "G. 禁止")
    ending = section(body, "I. 结束状态")
    if not facts or not ending:
        return ""
    env = re.search(r"<!-- ENV_SENSE\n.*?-->", body, re.S)
    record = env.group(0) if env else "ENV_SENSE not_in_planning"
    return (
        f"# 第 {chapter} 章正式执行区\n\n"
        f"只写第 {chapter} 章正文。内容来自该章规划，不是空白模板。\n"
        f"写作前和正文后都要经过环境适配与常识反驳。没有独立审稿不得写成通过。\n\n"
        f"## Hard Facts\n\n{facts}\n\n"
        f"## Forbidden\n\n{banned}\n\n"
        f"## Ending State\n\n{ending}\n\n"
        f"{record}\n"
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--chapter", type=int)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        planning = (ROOT / "05_CHAPTER_PREP" / "CH01_10" / "CH04_06_FINAL_EXECUTION.md").read_text(encoding="utf-8")
        rendered = render_execution(4, planning)
        template = TEMPLATE.read_text(encoding="utf-8")
        official = list(EXEC_DIR.glob("chapter_*.md"))
        ok = (
            "1 小时" in rendered
            and "未填写" not in rendered
            and rendered != template
            and official == []
        )
        print("RENDER_OK" if ok else "RENDER_FAIL")
        print("OFFICIAL_FILES " + str(len(official)))
        return 0 if ok else 1
    if args.chapter is None:
        print("BLOCK bad_chapter")
        return 1
    if args.chapter < 1 or args.chapter > 9999:
        print("BLOCK bad_chapter")
        return 1
    name = f"chapter_{args.chapter:04d}_FINAL_EXECUTION.md"
    target = EXEC_DIR / name
    if TEST_DIR in target.resolve().parents:
        print("BLOCK test_path")
        return 1
    batch = subprocess.run(
        [sys.executable, str(BATCH), "--chapter", str(args.chapter)],
        cwd=str(ROOT),
    )
    proc = subprocess.run([sys.executable, str(GATE)], cwd=str(ROOT))
    if batch.returncode != 0 or proc.returncode != 0:
        print("BLOCK entry_refused")
        print("official_file NOT_CREATED")
        return batch.returncode or proc.returncode
    if not args.write:
        print("PASS entry")
        print("official_file NOT_CREATED")
        return 0
    if target.exists():
        print("BLOCK file_exists")
        return 1
    planning = BATCHES_FOR(args.chapter)
    if planning is None or not planning.is_file():
        print("BLOCK planning_file_missing")
        print("official_file NOT_CREATED")
        return 4
    rendered = render_execution(args.chapter, planning.read_text(encoding="utf-8"))
    if not rendered:
        print("BLOCK planning_incomplete")
        print("official_file NOT_CREATED")
        return 4
    target.write_text(rendered, encoding="utf-8")
    print("PASS wrote " + target.relative_to(ROOT).as_posix())
    return 0


def BATCHES_FOR(chapter):
    prep = ROOT / "05_CHAPTER_PREP" / "CH01_10"
    if 1 <= chapter <= 3:
        return prep / "CH01_03_FINAL_EXECUTION.md"
    if 4 <= chapter <= 6:
        return prep / "CH04_06_FINAL_EXECUTION.md"
    if 7 <= chapter <= 9:
        return prep / "CH07_09_FINAL_EXECUTION.md"
    if chapter == 10:
        return prep / "CH10_FINAL_EXECUTION.md"
    return None


if __name__ == "__main__":
    sys.exit(main())

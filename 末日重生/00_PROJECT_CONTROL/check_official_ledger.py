import sys
raise SystemExit('RETIRED 2026-11-17: not a writing entry. Use 00_CONTROL/ACTIVE_MANIFEST.md')
# -*- coding: utf-8 -*-
"""Block official Final Execution while the four opening facts are unset.

Does not read isolated test ledgers and does not fill missing facts.
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "03_WORLD_BIBLE" / "STATE_LEDGERS.md"
EXEC_DIR = ROOT / "06_FINAL_EXECUTION"
REPORT = ROOT / "09_WORKFLOW_TESTS" / "LEDGER_GATE.md"
KEYS = ("CHARACTER", "LOCATION", "TIME", "VEHICLE_STATE")
DENY = ("陈予", "江北市", "周屿")


def parse_gate(text):
    values = {}
    in_gate = False
    for raw in text.splitlines():
        line = raw.strip()
        if line == "## OFFICIAL_GATE":
            in_gate = True
            continue
        if in_gate and line.startswith("## "):
            break
        if not in_gate or not line.startswith("- "):
            continue
        body = line[2:]
        if ":" not in body:
            continue
        key, value = body.split(":", 1)
        key = key.strip()
        if key in KEYS:
            values[key] = value.strip()
    return values


def judge(values):
    missing = []
    denied = []
    for key in KEYS:
        value = values.get(key)
        if not value or value == "未设定" or not value.startswith("已确认"):
            missing.append(key)
            continue
        content = value[len("已确认"):].lstrip("：: ").strip()
        if not content or content == "未设定":
            missing.append(key)
            continue
        hit = [name for name in DENY if name in content]
        if hit:
            denied.append((key, hit))
    return missing, denied


def official_files():
    if not EXEC_DIR.is_dir():
        return []
    found = []
    for path in sorted(EXEC_DIR.glob("*.md")):
        if path.name.startswith("TEMPLATE_"):
            continue
        found.append(path.relative_to(ROOT).as_posix())
    return found


def write_report(status, missing, denied, files):
    lines = ["# 正式账闸门", "", f"状态：{status}", ""]
    if missing:
        lines.append("未通过：")
        for key in missing:
            lines.append(f"- {key} 不是已确认的开篇事实。")
        lines.append("")
    if denied:
        lines.append("拒绝把隔离测试或已退出方案写进正式账：")
        for key, names in denied:
            lines.append(f"- {key} 含有「{'、'.join(names)}」。")
        lines.append("")
    if files:
        lines.append("闸门未通过时，下列文件不能当作正式执行区：")
        for name in files:
            lines.append(f"- `{name}`")
        lines.append("")
    lines.append("不得用隔离测试目录里的人物、城市或车况填这四项，也不得为了通过而编造。")
    lines.append("`--isolated` 只表示本次不写正式执行区。")
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")


def self_test():
    blocked, _ = judge({key: "未设定" for key in KEYS})
    ok_missing, _ = judge({"CHARACTER": "已确认：某人", "LOCATION": "已确认：某地", "TIME": "已确认：故事日0", "VEHICLE_STATE": "已确认：车停在住处，胎有磨损"})
    bad_name, denied = judge({"CHARACTER": "已确认：陈予", "LOCATION": "已确认：某地", "TIME": "已确认：故事日0", "VEHICLE_STATE": "已确认：车停在住处"})
    empty, _ = judge({key: "已确认" for key in KEYS})
    if blocked != list(KEYS) or ok_missing or empty != list(KEYS) or not denied or bad_name:
        print("SELF_TEST_FAIL")
        return 2
    print("SELF_TEST_OK")
    return 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--isolated", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if args.isolated:
        print("ALLOW isolated")
        print("official_execution NOT_AUTHORIZED")
        return 0
    if not LEDGER.is_file():
        write_report("BLOCK", list(KEYS), [], [])
        print("BLOCK ledger_missing")
        return 1
    values = parse_gate(LEDGER.read_text(encoding="utf-8"))
    missing, denied = judge(values)
    files = official_files()
    if missing or denied:
        write_report("BLOCK", missing, denied, files)
        print("BLOCK " + ",".join(missing + [key for key, _ in denied]))
        return 1
    write_report("PASS", [], [], files)
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())

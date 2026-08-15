# -*- coding: utf-8 -*-
"""批量审查脚本：轮0（禁词）+ 轮5（主题复读）机扫。

用法：
  py -3 流水线/review_batch.py --from-ch 50 --to-ch 54
  py -3 流水线/review_batch.py --from-ch 50 --to-ch 54 --rounds 0,5

轮1～4 仍须按 审查_轮N_*.txt 人工/Agent 改正文；本脚本只跑可机扫门禁。
退出码：禁词命中则 1；主题超标打印警告仍返回 0（主题软上限）。
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BAN = ROOT / "流水线" / "scan_ban_list.py"
THEME = ROOT / "参考模块数据库" / "scan_theme_repeat.py"
OUT = ROOT / "流水线" / "logs" / "review_batch_latest.md"


def run(cmd: list[str]) -> int:
    print(">", " ".join(cmd))
    p = subprocess.run(cmd, cwd=str(ROOT))
    return p.returncode


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-ch", type=int, required=True)
    ap.add_argument("--to-ch", type=int, required=True)
    ap.add_argument("--rounds", default="0,5", help="comma: 0 and/or 5")
    args = ap.parse_args()
    rounds = {x.strip() for x in args.rounds.split(",") if x.strip()}

    lines = [
        f"# review_batch Ch{args.from_ch}–{args.to_ch}",
        "",
    ]
    code = 0

    if "0" in rounds:
        c = run(
            [
                sys.executable,
                str(BAN),
                "--from-ch",
                str(args.from_ch),
                "--to-ch",
                str(args.to_ch),
                "--diff-only",
            ]
        )
        lines.append(f"- 轮0 禁词机扫 exit={c}（0=通过）")
        if c != 0:
            code = 1
            lines.append("  - 见 `流水线/logs/ban_scan_latest.md`，必须改正文至 0")

    if "5" in rounds:
        c = run(
            [
                sys.executable,
                str(THEME),
                "--from-ch",
                str(args.from_ch),
                "--to-ch",
                str(args.to_ch),
            ]
        )
        lines.append(f"- 轮5 主题复读 exit={c}")
        lines.append("  - 见 `参考模块数据库/logs/theme_repeat_latest.md`")

    lines.append("")
    lines.append("人工轮次（须按口令改正文）：")
    lines.append("- 轮1 `流水线/审查_轮1_结构设定.txt`")
    lines.append("- 轮2 `流水线/审查_轮2_AI对白.txt`")
    lines.append("- 轮3 `流水线/审查_轮3_人物暧昧.txt`")
    lines.append("- 轮4 `流水线/审查_轮4_参考对照.txt`")
    lines.append("- 全部改完后再跑：`py -3 流水线/review_batch.py --from-ch N --to-ch M --rounds 0`")

    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    return code


if __name__ == "__main__":
    sys.exit(main())

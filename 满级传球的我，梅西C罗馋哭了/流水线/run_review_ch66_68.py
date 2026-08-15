# -*- coding: utf-8 -*-
"""Ch66-68 审查三轮：每轮 禁词(0) → 主题复读 → 禁词(0)。"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BAN = ROOT / "流水线" / "scan_ban_list.py"
THEME = ROOT / "参考模块数据库" / "scan_theme_repeat.py"
OUT = ROOT / "流水线" / "logs" / "review_ch66_68.md"

FROM_CH, TO_CH = 66, 68
CYCLES = 3


def run(cmd: list[str]) -> int:
    print(">", " ".join(cmd))
    return subprocess.run(cmd, cwd=str(ROOT)).returncode


def main() -> int:
    lines = [f"# Ch{FROM_CH}–{TO_CH} 审查 ×{CYCLES}", ""]
    final = 0
    for i in range(1, CYCLES + 1):
        lines.append(f"## 第 {i} 轮")
        c0 = run(
            [
                sys.executable,
                str(BAN),
                "--from-ch",
                str(FROM_CH),
                "--to-ch",
                str(TO_CH),
            ]
        )
        lines.append(f"- 轮0 禁词 exit={c0}")
        ct = run(
            [
                sys.executable,
                str(THEME),
                "--from-ch",
                str(FROM_CH - 5),
                "--to-ch",
                str(TO_CH),
            ]
        )
        lines.append(f"- 主题复读 exit={ct}")
        c0b = run(
            [
                sys.executable,
                str(BAN),
                "--from-ch",
                str(FROM_CH),
                "--to-ch",
                str(TO_CH),
            ]
        )
        lines.append(f"- 轮0 复检 exit={c0b}")
        lines.append("")
        if c0 != 0 or c0b != 0:
            final = 1
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"written {OUT}")
    return final


if __name__ == "__main__":
    raise SystemExit(main())

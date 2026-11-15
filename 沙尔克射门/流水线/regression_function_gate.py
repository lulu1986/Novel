# -*- coding: utf-8 -*-
"""Regression for function search, replacement rejection, and the capacity gate.

  py -3 流水线/regression_function_gate.py

Writes 流水线/logs/回归_71-76_功能检索.txt. Exit 1 if a required check fails.
Does not rewrite novel chapters.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIPE = ROOT / "流水线"
LOG = PIPE / "logs" / "回归_71-76_功能检索.txt"
PY = sys.executable

sys.path.insert(0, str(PIPE))
import function_search  # noqa: E402
import capacity_gate  # noqa: E402


def run(args):
    completed = subprocess.run(
        [PY, *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return completed.returncode, (completed.stdout or "") + (completed.stderr or "")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    lines = []
    failed = False

    def check(name, ok, detail):
        nonlocal failed
        if not ok:
            failed = True
        lines.append(("PASS " if ok else "FAIL ") + name)
        lines.append(detail.rstrip())
        lines.append("")

    code, out = run(["流水线/function_search.py", "--stats"])
    check("function_search_stats", code == 0 and "with_core_function 148" in out and "searchable_by_function\": 0" in out, out)

    code, out = run(["流水线/function_search.py", "--query", "征召 离队", "--top", "5", "--forbid", "女主,父母"])
    check("search_callup", code == 0 and "D38-S2" in out and "C03-S1" in out, out)

    code, out = run(["流水线/function_search.py", "--query", "下课", "--top", "3"])
    check("search_sack", code == 0 and "C43-S2" in out and "L9500" in out, out)

    code, out = run(["流水线/function_search.py", "--query", "教练 训练", "--top", "4"])
    check("search_coach", code == 0 and "B11-S1" in out and "L2088" in out, out)

    gap = function_search.reading_chain_gap(8, 1)
    short = function_search.reading_chain_gap(2, 1)
    check(
        "reading_chain",
        gap == "TURN_COLLAPSE" and short == "",
        f"eight exchanges claimed as one turn -> {gap}; two exchanges -> '{short}'",
    )

    samples = [
        ("capacity_18_21", "流水线/logs/指令_第18至21章_最终执行区.md", 0),
        ("capacity_71_backup_must_fail", "流水线/backups/v1.17_function_gate_20261109/指令_2019-10-02至10-10_换帅与世预赛.md", 1),
    ]
    live_oct = ROOT / "流水线/logs/指令_2019-10-02至10-10_换帅与世预赛.md"
    if live_oct.exists() and live_oct.read_text(encoding="utf-8").strip():
        samples.append(("capacity_71_hold_passes", "流水线/logs/指令_2019-10-02至10-10_换帅与世预赛.md", 0))
    else:
        check("capacity_71_live_empty_not_a_plan", True, "空文件没有写段，不交给正文模型，也不当成容量通过")
    for name, path, expect in samples:
        code, out = run(["流水线/capacity_gate.py", path])
        check(name, code == expect, out)

    code, out = run(["流水线/capacity_gate.py", "流水线/logs/指令_第51至57章_最终执行区.md"])
    check(
        "capacity_51_57_records_old_short_unit",
        "第54章" in out and "FAIL" in out and "PASS\t第56章" in out,
        out,
    )

    code, out = run(["流水线/function_search.py", "--category", "COACH"])
    check(
        "category_coach_field",
        code == 0 and "MATCH_MODE category_field" in out and "B36-S1" in out and "C49-S1" in out and "FUNCTION_FIELD_MISSING" in out,
        out[:1500],
    )

    import capacity_gate
    blocked = capacity_gate.judge(73, "检索候选\n无可用连续段\n容量结论：不足\n**写：** 通知一声。")
    check(
        "uncompensated_write_is_blocked",
        any(row[0] == "CAPACITY_GATE_HOLD" for row in blocked),
        str(blocked),
    )
    sent_back = capacity_gate.cancelled_core_plot("GAP STATUS：CANCEL\nRM03\n映射段落：第73章\n换帅通知\n")
    check(
        "cancelled_plot_returns_upstream",
        any(row[1] == "PLOT_CANCELLED_RETURN_UPSTREAM" for row in sent_back),
        str(sent_back),
    )

    hold_path = PIPE / "logs" / "指令_2019-10-02至10-10_换帅与世预赛.md"
    hold = hold_path.read_text(encoding="utf-8") if hold_path.exists() else ""
    if not hold.strip():
        check("part_b_not_submitted", True, "指令文件是空的，没有写段可交给正文模型")
    else:
        part_b = hold.split("PART B", 1)[-1]
        check(
            "part_b_not_submitted",
            part_b.count("本章不写正文") >= 6 and "**写：**" not in part_b,
            f"本章不写正文={part_b.count('本章不写正文')} 写标记={'**写：**' in part_b}",
        )
    chain_log = PIPE / "logs" / "回归_68-76_剧情链.txt"
    code, out = run(["流水线/plot_chain.py", "--self-test", "--report", str(chain_log)])
    check("plot_chain_after_C31", code == 0 and "PASS plot_chain_self_test" in out, out)
    chain_text = chain_log.read_text(encoding="utf-8") if chain_log.exists() else ""
    check(
        "plot_chain_has_three_schemes",
        "方案1" in chain_text and "方案3" in chain_text and "不换帅" in chain_text
        and "QUERY_RUN 广告" in chain_text and "尚未阅读，不能排除" in chain_text
        and "D33-S1" in chain_text and "FULL" in chain_text,
        "见剧情链日志",
    )
    unread = capacity_gate.chain_before_write("功能尚未阅读。\n这一章已排除。\n")
    early = capacity_gate.chain_before_write("空窗剧情链\n**写：**\n他点了点头。\n")
    check(
        "unread_cannot_be_excluded",
        any(row[1] == "UNREAD_TREATED_AS_EXCLUDED" for row in unread)
        and any(row[1] == "CHAIN_BEFORE_CAPACITY" for row in early),
        str(unread) + str(early),
    )

    text = "\n".join(lines)
    LOG.write_text(text, encoding="utf-8")
    print(text)
    print("LOG", LOG)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

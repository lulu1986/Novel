# -*- coding: utf-8 -*-
"""写作流水线 — Cursor SDK 本地跑

改动默认自动落盘，无需在 IDE 里点「接受」。

流程：
  1) 用提示词连续生成接下来 N 章（默认 3）
  2) 审查大循环重复 R 次（默认 3），每次包含：
       轮1 结构设定 → 轮2 AI对白 → 轮3 人物暧昧 → 审查官2 → 轮4 参考对照

用法：
  cd 到本小说目录
  set CURSOR_API_KEY=你的key
  pip install -r 流水线/requirements.txt
  py -3 流水线/run_pipeline.py
  py -3 流水线/run_pipeline.py --chapters 3 --cycles 3
  py -3 流水线/run_pipeline.py --skip-generate
  py -3 流水线/run_pipeline.py --from-chapter 16
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PIPELINE = Path(__file__).resolve().parent
LOG_DIR = PIPELINE / "logs"

FILES = {
    "prompt": ROOT / "提示词.txt",
    "map": ROOT / "章节功能Map.md",
    "outline": ROOT / "系统文设定方案_阿森纳国足开除流.md",
    "csv": ROOT / "Ch1-100_执行总表.csv",
    "body": ROOT / "正文.txt",
    "reviewer": ROOT / "审查提示词_reviewer.txt",
    "reviewer2": ROOT / "审查官2",
    "r1": PIPELINE / "审查_轮1_结构设定.txt",
    "r2": PIPELINE / "审查_轮2_AI对白.txt",
    "r3": PIPELINE / "审查_轮3_人物暧昧.txt",
    "r4": PIPELINE / "审查_轮4_参考对照.txt",
}


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


CN_NUM = {
    "零": 0,
    "〇": 0,
    "一": 1,
    "二": 2,
    "两": 2,
    "三": 3,
    "四": 4,
    "五": 5,
    "六": 6,
    "七": 7,
    "八": 8,
    "九": 9,
    "十": 10,
}


def cn_to_int(s: str) -> int:
    s = s.strip()
    if s.isdigit():
        return int(s)
    if s == "十":
        return 10
    if s.startswith("十"):
        return 10 + CN_NUM.get(s[1:], 0)
    if "十" in s:
        left, _, right = s.partition("十")
        return CN_NUM.get(left, 0) * 10 + (CN_NUM.get(right, 0) if right else 0)
    return CN_NUM.get(s, 0)


def int_to_cn(n: int) -> str:
    digits = "零一二三四五六七八九"
    if n <= 0:
        return str(n)
    if n < 10:
        return digits[n]
    if n == 10:
        return "十"
    if n < 20:
        return "十" + digits[n - 10]
    tens, ones = divmod(n, 10)
    return digits[tens] + "十" + (digits[ones] if ones else "")


def detect_next_chapter() -> int:
    text = _read(FILES["body"])
    nums: list[int] = []
    for m in re.finditer(r"^第([一二三四五六七八九十两〇零\d]+)章", text, flags=re.M):
        nums.append(cn_to_int(m.group(1)))
    return (max(nums) + 1) if nums else 1


def build_generate_prompt(chapter_no: int) -> str:
    cn = int_to_cn(chapter_no)
    return f"""你是本书写作引擎。严格按 `提示词.txt` 的六步流程，只写第{chapter_no}章（标题写成：第{cn}章）。

硬要求：
1. 先读：提示词.txt、章节功能Map.md、系统文设定方案_阿森纳国足开除流.md、Ch1-100_执行总表.csv、正文.txt 末尾衔接。
2. 必须走完六步（可在内心完成；正文里不要输出六步标题）。
3. 把新章追加到 `正文.txt` 末尾：先空一行，再写分隔线 `----------------------------------------`，再写 `第{cn}章　标题`，再写正文。
4. 约2500字；国名只用华国；引号用英文双引号 ""；直接改正文文件，不要只输出到聊天。
5. 写完自查提示词禁止事项后再结束。

Map 中 **Ch{chapter_no}** 的核心功能必须完成。
"""


def build_review_prompt(round_file: Path, chapters: list[int], cycle: int, label: str) -> str:
    chs = "、".join(f"第{int_to_cn(c)}章" for c in chapters)
    body = _read(round_file)
    return f"""{body}

---

【流水线】审查大循环第 {cycle} 次 / 本步：{label}
指定章节：{chs}

规则：
- 只改 `正文.txt` 里上述章节相关段落（可微调衔接）。
- 发现问题直接改正文，不要只提建议。
- 不写新章。
- 需要时读 `提示词.txt`、`章节功能Map.md`、`Ch1-100_执行总表.csv`、参考文章目录。
- 结束后按该轮提示词要求的「轮次结束」标记收尾。
"""


def _make_agent(model: str):
    """兼容 cursor_sdk 不同版本的构造方式。"""
    from cursor_sdk import Agent, AgentOptions, LocalAgentOptions

    api_key = os.environ["CURSOR_API_KEY"]
    local = LocalAgentOptions(cwd=str(ROOT))

    # 优先：关键字参数
    try:
        return Agent.create(model=model, api_key=api_key, local=local)
    except TypeError:
        pass

    # 其次：AgentOptions 对象
    return Agent.create(
        AgentOptions(model=model, api_key=api_key, local=local)
    )


def run_agent(prompt: str, model: str, log_fp, step_name: str) -> None:
    from cursor_sdk import CursorAgentError

    log_fp.write(f"\n===== {step_name} @ {datetime.now().isoformat(timespec='seconds')} =====\n")
    log_fp.flush()
    print(f"\n>>> {step_name}")

    # 本地 headless：写文件等工具默认自动执行，无需 IDE 点「接受」
    try:
        with _make_agent(model) as agent:
            run = agent.send(prompt)
            try:
                if hasattr(run, "iter_text"):
                    for chunk in run.iter_text():
                        sys.stdout.write(chunk)
                        sys.stdout.flush()
                        log_fp.write(chunk)
                elif hasattr(run, "messages"):
                    for message in run.messages():
                        if getattr(message, "type", None) == "assistant":
                            msg = getattr(message, "message", None)
                            blocks = getattr(msg, "content", None) if msg else None
                            if blocks:
                                for block in blocks:
                                    if getattr(block, "type", None) == "text":
                                        text = getattr(block, "text", "") or ""
                                        sys.stdout.write(text)
                                        sys.stdout.flush()
                                        log_fp.write(text)
                result = run.wait()
            except CursorAgentError:
                raise
    except CursorAgentError as e:
        log_fp.write(f"\n[CursorAgentError] {e}\n")
        raise

    status = getattr(result, "status", result)
    log_fp.write(f"\n[status] {status}\n")
    log_fp.flush()
    status_s = str(status).lower()
    if status_s in {"error", "failed"} or getattr(result, "status", None) == "error":
        raise RuntimeError(f"步骤失败: {step_name} status={status}")


def main() -> int:
    parser = argparse.ArgumentParser(description="小说写作+分轮审查流水线")
    parser.add_argument("--chapters", type=int, default=3, help="连续新写几章")
    parser.add_argument("--cycles", type=int, default=3, help="审查大循环次数")
    parser.add_argument("--from-chapter", type=int, default=0, help="强制起始章号；0=自动检测")
    parser.add_argument("--skip-generate", action="store_true", help="跳过写作，只审查")
    parser.add_argument(
        "--model",
        default=os.environ.get("CURSOR_MODEL", "composer-2.5"),
        help="模型 id，可用环境变量 CURSOR_MODEL",
    )
    parser.add_argument(
        "--only-review-chapters",
        default="",
        help="只审这些章，逗号分隔，如 16,17,18；空=本轮新写的章",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="只打印将执行的步骤，不调用 Agent",
    )
    args = parser.parse_args()

    for _key, path in FILES.items():
        if not path.exists():
            print(f"缺少文件: {path}", file=sys.stderr)
            return 1

    start_ch = args.from_chapter or detect_next_chapter()
    new_chapters = list(range(start_ch, start_ch + args.chapters))

    if args.only_review_chapters.strip():
        review_chapters = [int(x) for x in args.only_review_chapters.split(",") if x.strip()]
    else:
        review_chapters = list(new_chapters)

    print(f"工作目录: {ROOT}")
    print(f"新写章节: {new_chapters if not args.skip_generate else '(跳过)'}")
    print(f"审查章节: {review_chapters}")
    print(f"审查大循环: {args.cycles} 次")
    print(f"模型: {args.model}")
    print(
        f"预估步骤数: "
        f"{(0 if args.skip_generate else len(new_chapters)) + args.cycles * 5}"
        f"（生成{0 if args.skip_generate else len(new_chapters)} + 循环{args.cycles}×5轮审查）"
    )
    print("说明: 本地 SDK 写文件默认自动生效，无需在 Cursor 里点接受。")

    review_steps = [
        (FILES["r1"], "结构设定轮"),
        (FILES["r2"], "AI对白轮"),
        (FILES["r3"], "人物暧昧轮"),
        (FILES["reviewer2"], "审查官2"),
        (FILES["r4"], "参考对照轮"),
    ]

    if args.dry_run:
        print("\n[dry-run] 将执行：")
        if not args.skip_generate:
            for ch in new_chapters:
                print(f"  - 生成第{ch}章")
        for cycle in range(1, args.cycles + 1):
            for _path, label in review_steps:
                print(f"  - 循环{cycle}-{label} → 章节 {review_chapters}")
        print("dry-run 结束（未调用 Agent）")
        return 0

    if not os.environ.get("CURSOR_API_KEY"):
        print("请先设置环境变量 CURSOR_API_KEY（Dashboard → Integrations）", file=sys.stderr)
        return 1

    try:
        import cursor_sdk  # noqa: F401
    except ImportError:
        print("未安装 cursor-sdk。请执行: pip install -r 流水线/requirements.txt", file=sys.stderr)
        print("若 pip SSL 失败，可改用：打开 Cursor Agent，粘贴 流水线/编排口令_粘贴到Agent运行.txt", file=sys.stderr)
        return 1

    LOG_DIR.mkdir(parents=True, exist_ok=True)
    log_path = LOG_DIR / f"run_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    print(f"日志: {log_path}")

    with log_path.open("w", encoding="utf-8") as log_fp:
        log_fp.write(
            f"ROOT={ROOT}\nnew={new_chapters}\nreview={review_chapters}\ncycles={args.cycles}\n"
        )

        if not args.skip_generate:
            for ch in new_chapters:
                run_agent(
                    build_generate_prompt(ch),
                    args.model,
                    log_fp,
                    f"生成第{ch}章",
                )
                time.sleep(2)

        for cycle in range(1, args.cycles + 1):
            print(f"\n======== 审查大循环 {cycle}/{args.cycles} ========")
            for path, label in review_steps:
                prompt = build_review_prompt(path, review_chapters, cycle, label)
                run_agent(prompt, args.model, log_fp, f"循环{cycle}-{label}")
                time.sleep(2)

    print(f"\n全部完成。日志: {log_path}")
    print(f"请打开正文.txt 检查章节: {review_chapters}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\n已中断", file=sys.stderr)
        raise SystemExit(130)

# -*- coding: utf-8 -*-
"""Scan 正文.txt for measurable quality signals. Does not edit the novel.

Usage (from the novel folder):
  py -3 足球网文写作研究/scan_zhengwen.py

Writes:
  足球网文写作研究/_scan_out/chapter_stats.json
  足球网文写作研究/_scan_out/chapter_stats.md
"""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOVEL = ROOT / "正文.txt"
OUT = Path(__file__).resolve().parent / "_scan_out"
HAN = re.compile(r"[\u4e00-\u9fff]")
CHAP = re.compile(r"^第(\d+)章")
TICKS = ("卧槽", "好家伙", "下一秒", "居然", "顿时", "忍不住")
SCORE = re.compile(r"(\d+)\s*比\s*(\d+)|(\d+)比(\d+)")
ATTR = re.compile(r"(控球|射门|体力|综合|跑位|盘带|平衡|对抗|停球|头球|抢断|传中|爆发|速度|力量)[^\n]{0,12}(\d{2})")


def chapters(text):
    lines = text.splitlines()
    starts = []
    for i, line in enumerate(lines):
        m = CHAP.match(line.strip())
        if m:
            starts.append((int(m.group(1)), line.strip(), i))
    blocks = []
    for idx, (num, title, start) in enumerate(starts):
        end = starts[idx + 1][2] if idx + 1 < len(starts) else len(lines)
        body = lines[start:end]
        blocks.append((num, title, start + 1, end, body))
    return blocks


def short_runs(paras):
    """Count runs of 4+ paragraphs that are each under 12 hanzi, excluding dialogue."""
    run = 0
    hits = []
    start = None
    for i, p in enumerate(paras):
        t = p.strip()
        if not t or t.startswith("第"):
            run = 0
            continue
        n = len(HAN.findall(t))
        is_talk = t.startswith(("“", '"', "「"))
        if n > 0 and n < 12 and not is_talk:
            if run == 0:
                start = i
            run += 1
        else:
            if run >= 4:
                hits.append((start, run))
            run = 0
    if run >= 4:
        hits.append((start, run))
    return hits


def near_dupes(paras):
    """Candidate repeats: same 8+ hanzi chunk within 6 paragraphs."""
    cands = []
    cleaned = []
    for p in paras:
        s = "".join(HAN.findall(p))
        cleaned.append(s)
    for i, s in enumerate(cleaned):
        if len(s) < 8:
            continue
        key = s[:8]
        for j in range(i + 1, min(i + 7, len(cleaned))):
            if key and key in cleaned[j] and cleaned[j] != s:
                cands.append((i, j, key))
                break
            if cleaned[j] == s and len(s) >= 8:
                cands.append((i, j, s[:12]))
                break
    return cands[:8]


def main():
    text = NOVEL.read_text(encoding="utf-8")
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for num, title, start, end, body in chapters(text):
        blob = "\n".join(body)
        han = len(HAN.findall(blob))
        bangs = blob.count("！") + blob.count("!")
        ticks = {k: blob.count(k) for k in TICKS}
        paras = [ln for ln in body if ln.strip()]
        runs = short_runs(paras)
        scores = []
        for m in SCORE.finditer(blob):
            a, b = m.group(1) or m.group(3), m.group(2) or m.group(4)
            scores.append(f"{a}比{b}")
        attrs = []
        for m in ATTR.finditer(blob):
            attrs.append(f"{m.group(1)}{m.group(2)}")
        cards = re.findall(r"【[^】]{2,40}】", blob)
        rows.append({
            "ch": num,
            "title": title,
            "start_line": start,
            "end_line": end,
            "hanzi": han,
            "exclaim": bangs,
            "exclaim_per_k": round(bangs / max(han, 1) * 1000, 2),
            "ticks": ticks,
            "tick_sum": sum(ticks.values()),
            "short_runs_4": len(runs),
            "short_run_detail": runs[:5],
            "dupe_candidates": near_dupes(paras),
            "scores": scores,
            "attrs": attrs[:20],
            "card_count": len(cards),
            "jinle": blob.count("进了"),
        })
    (OUT / "chapter_stats.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    lines = ["# 扫描结果", "", "感叹号密度是每千字。口头禅合计含卧槽、好家伙、下一秒、居然、顿时、忍不住。出现多不等于必须删。", ""]
    lines.append("| 章 | 字 | 叹号/千字 | 口头禅 | 短段串 | 进了 | 比分字样 |")
    lines.append("|---:|---:|---:|---:|---:|---:|---|")
    for r in rows:
        sc = "、".join(r["scores"][:6])
        lines.append(
            f"| {r['ch']} | {r['hanzi']} | {r['exclaim_per_k']} | {r['tick_sum']} | {r['short_runs_4']} | {r['jinle']} | {sc} |"
        )
    (OUT / "chapter_stats.md").write_text("\n".join(lines), encoding="utf-8")
    print("chapters", len(rows), "hanzi", sum(r["hanzi"] for r in rows))


if __name__ == "__main__":
    main()

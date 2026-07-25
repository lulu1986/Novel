# -*- coding: utf-8 -*-
"""快速抄袭扫描：n-gram 集合交集（O(n)）"""
from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了")
BODY = ROOT / "正文.txt"
OUT = ROOT / "流水线" / "logs" / "scan_抄袭风险_全文_20260723.md"

REFS = [
    ("A_国足开除", ROOT / "参考文章/足球球盲太子开局梭哈长传/足球：国足开除，转身捧起欧洲杯.txt"),
    ("球盲太子", ROOT / "参考文章/足球球盲太子开局梭哈长传/足球球盲太子开局梭哈长传.txt"),
    ("B_满级传球", ROOT / "参考文章/满级传球的我，梅西C罗馋哭了.txt"),
    ("C_点满球王", ROOT / "参考文章/开局点满球王属性，梅西惊呆了.txt"),
    ("D_必进球路线", ROOT / "参考文章/足球：我能看到每场必进球路线！.txt"),
]

RISK_PHRASES = [
    "有人靠上来，我就想站稳",
    "皮糙肉厚的后卫",
    "背靠背",
    "夹住这颗球",
    "修球专家",
    "瓶子专家",
    "晚了十分钟，但够用",
    "像极了欧洲神话里的精灵",
    "美艳不可方物",
    "天选之子",
    "上帝扣球",
    "请你吃饭是我的荣幸",
    "边吃边看伤胃",
    "落荒而逃的逃兵",
    "欧洲神话里的精灵",
]

# 公共足球/叙述套话：命中后降级，不进严重列表
GENERIC_PREFIX = (
    "比分变成",
    "主场歌声",
    "客队席",
    "国内直播间",
    "虎扑",
    "詹俊",
    "张路",
)


def read_text(path: Path) -> str:
    raw = path.read_bytes()
    for enc in ("utf-8", "gbk", "gb18030"):
        try:
            return raw.decode(enc)
        except Exception:
            continue
    return raw.decode("utf-8", errors="ignore")


def compact_cn(s: str) -> str:
    return re.sub(r"[^\u4e00-\u9fff0-9]", "", s)


def build_ngram_hash_set(text_c: str, n: int, step: int = 1) -> set[int]:
    """存 hash，省内存；命中后再用明文在参考中确认。"""
    s: set[int] = set()
    if len(text_c) < n:
        return s
    for i in range(0, len(text_c) - n + 1, step):
        s.add(hash(text_c[i : i + n]))
    return s


def context_around(body: str, needle: str, radius: int = 40) -> str:
    # needle is compact; search approximate in original by progressive shrink
    # fallback: show compact only
    i = body.find(needle[:8]) if len(needle) >= 8 else -1
    if i < 0:
        return needle
    a = max(0, i - radius)
    b = min(len(body), i + len(needle) + radius)
    return re.sub(r"\s+", " ", body[a:b])[:120]


def main() -> None:
    body_raw = read_text(BODY)
    body_c = compact_cn(body_raw)
    print("body compact", len(body_c))

    # body ngrams we care about
    N_SEV = 24
    N_MED = 18
    body_sev = []
    for i in range(0, len(body_c) - N_SEV + 1, 3):
        body_sev.append((i, body_c[i : i + N_SEV]))
    body_med = []
    for i in range(0, len(body_c) - N_MED + 1, 4):
        body_med.append((i, body_c[i : i + N_MED]))

    phrase_lines = []
    for ph in RISK_PHRASES:
        if ph in body_raw:
            refs_hit = []
            phrase_lines.append((ph, body_raw.count(ph)))

    report = []
    report.append("# 全文抄袭风险扫描报告（2026-07-23）")
    report.append("")
    report.append("方法：正文与参考书压缩为汉字+数字后，做 **24字 / 18字** n-gram 集合交集；辅以高风险桥词表。")
    report.append("判定：≥24字连续同文 = 严重嫌疑（需人工改）；18–23字 = 中等（多为套话则降级）。")
    report.append("")

    # risk phrases vs each ref later
    report.append("## 一、高风险桥词表（正文是否还在）")
    if not phrase_lines:
        report.append("词表均未在正文出现（含已改掉的夹球/站稳等）。")
    else:
        for ph, cnt in phrase_lines:
            report.append(f"- `{ph}` ×{cnt}")
    report.append("")

    all_severe = []
    all_medium = []

    for name, path in REFS:
        print("loading", name)
        ref_raw = read_text(path)
        ref_c = compact_cn(ref_raw)
        print(" ", name, "compact", len(ref_c))
        # 参考侧用 step=1 建 24/18 集合（内存可接受）
        set24 = build_ngram_hash_set(ref_c, N_SEV, step=1)
        set18 = build_ngram_hash_set(ref_c, N_MED, step=2)
        print(" ", name, "set24", len(set24), "set18", len(set18))

        sev_hits = []
        seen = set()
        for pos, gram in body_sev:
            if hash(gram) in set24 and gram not in seen:
                if gram not in ref_c:
                    continue
                seen.add(gram)
                sev_hits.append((pos, gram))
        med_hits = []
        seen2 = set()
        for pos, gram in body_med:
            if hash(gram) in set18 and gram not in seen2:
                if gram not in ref_c:
                    continue
                seen2.add(gram)
                med_hits.append((pos, gram))
        # 合并相邻严重命中成更长串（简单）
        merged = []
        for pos, gram in sorted(sev_hits):
            if merged and pos <= merged[-1][0] + 6:
                # extend
                prev_pos, prev_g = merged[-1]
                ext = body_c[prev_pos : pos + N_SEV]
                merged[-1] = (prev_pos, ext)
            else:
                merged.append([pos, gram])

        report.append(f"## 二、对照 `{name}`（{path.name}）")
        report.append(f"- 参考压缩字数：{len(ref_c)}")
        report.append(f"- 严重命中（去重24字窗）：{len(sev_hits)}；合并段：{len(merged)}")
        report.append(f"- 中等命中（去重18字窗，抽样）：{min(len(med_hits), 80)} / {len(med_hits)}")
        report.append("")
        report.append("### 严重（合并后）")
        if not merged:
            report.append("无 ≥24 字连续同文。")
        else:
            for pos, g in merged[:40]:
                # 在参考中定位一句
                j = ref_c.find(g[:20] if len(g) >= 20 else g)
                ref_snip = ref_c[j : j + min(60, len(g) + 20)] if j >= 0 else ""
                body_snip = body_c[pos : pos + min(60, len(g) + 10)]
                report.append(f"- 长={len(g)} 正文:`{body_snip}`")
                report.append(f"  参考:`{ref_snip}`")
                all_severe.append((name, len(g), body_snip))
        report.append("")
        report.append("### 中等抽样（18字）")
        # filter generics lightly
        shown = 0
        for pos, g in med_hits:
            if shown >= 25:
                break
            if any(g.startswith(compact_cn(p)) for p in GENERIC_PREFIX):
                continue
            report.append(f"- `{g}`")
            all_medium.append((name, g))
            shown += 1
        if shown == 0:
            report.append("无显著中等命中（或均为套话过滤）。")
        report.append("")

        # phrase in this ref
        ph_ref = [ph for ph, _ in phrase_lines if ph in ref_raw]
        if ph_ref:
            report.append(f"### 词表同时出现在该参考：{', '.join(ph_ref)}")
            report.append("")

    report.append("## 三、总判")
    report.append(f"- 严重条目合计：{len(all_severe)}")
    report.append(f"- 中等抽样合计：{len(all_medium)}")
    if not all_severe:
        report.append("- **字面抄袭（≥24字连续）未检出。**")
        report.append("- 仍可能存在「借层过近」的功能桥（广告出糗、女主请吃饭等），需人工看结构，不算字面粘贴。")
    else:
        report.append("- **存在严重连续同文，见上表，建议优先改写。**")
    report.append("")
    report.append("## 四、人工复核清单（脚本之外）")
    report.append("1. 耐克棚拍：是否仍接近球盲太子「夹球顶开」桥（已改递瓶则风险下降）")
    report.append("2. 丽莎请吃饭/要号：是否原句搬丽娜（应只借得意+请吃饭层）")
    report.append("3. 系统叮/面板：公共系统文格式，不算抄袭")
    report.append("4. 书名同名参考 B：注意勿整段同步")

    OUT.write_text("\n".join(report), encoding="utf-8")
    print("wrote", OUT)
    print("severe total", len(all_severe))


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""Audit Ch1-36 body against module quick-ref templates."""
import re
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BODY = ROOT / "正文.txt"
OUT_MD = Path(__file__).resolve().parent / "全量审查_Ch1-36.md"
OUT_JSON = Path(__file__).resolve().parent / "全量审查_Ch1-36.json"

CN = {"零": 0, "一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}


def cn2int(s: str) -> int:
    s = s.strip()
    if s.isdigit():
        return int(s)
    if s == "十":
        return 10
    if s.startswith("十"):
        return 10 + CN.get(s[1:], 0)
    if "十" in s:
        a, b = s.split("十", 1)
        return CN[a] * 10 + (CN.get(b, 0) if b else 0)
    return CN.get(s, 0)


# phrase -> (module_id, severity: overuse|ban|note)
PHRASES = [
    # REC / recovery
    ("冰袋", "REC-016", "overuse_if_not_injury"),
    ("香蕉", "REC-002", "track"),
    ("电解质", "REC-002", "track"),
    ("按摩师", "REC-001", "track"),
    ("按摩", "REC-001", "track"),
    ("泡沫轴", "REC-004", "track"),
    ("压缩腿套", "REC-005", "track"),
    ("蛋白粉", "REC-006", "track"),
    ("湿毛巾", "REC-007", "track"),
    ("肌贴", "REC-010", "track"),
    ("地毯上", "REC-003", "track"),
    # banned / overused templates
    ("九点，科尔尼", "BUS-007-BAN", "ban"),
    ("群发", "BUS-007-BAN", "ban"),
    ("挤眉弄眼", "M04-GESTURE", "overuse"),
    ("你还首发", "TALK-BAN", "ban"),
    ("老板多半让你", "TALK-BAN", "ban"),
    ("腿比嗓子重要", "PLAIN-BAN", "ban"),
    ("嗓门却硬", "PLAIN-BAN", "ban"),
    ("气氛还轻", "PLAIN-BAN", "ban"),
    ("抬手回了一下，算是听见", "TUN-COLD", "overuse"),
    ("抬手回了一下，算是看见", "TUN-COLD", "overuse"),
    ("抬手回了一下", "TUN-COLD", "overuse"),
    ("眨眼表情", "SMS-011", "overuse"),
    ("俏皮的眨眼", "SMS-011", "overuse"),
    ("对轨", "SMS-014-BAN", "ban"),
    ("早点睡", "SMS-SLEEP", "overuse"),
    ("别熬", "SMS-SLEEP", "overuse"),
    ("请你喝功能饮料", "TALK-007", "track"),
    ("请你吃饭", "TALK-008", "track"),
    ("摄像区", "M03/LISA", "track"),
    ("看台左边", "LISA-BAN", "ban"),
    ("嘴型很清楚", "LISA-BAN", "ban"),
    # SYS
    ("叮了一声", "SYS-001", "track"),
    ("叮一声", "SYS-001", "track"),
    ("技能卡", "SYS-003", "track"),
    ("属性提升", "SYS-002", "track"),
    ("综合战力", "SYS-006", "track"),
    ("脑海", "SYS-004", "track"),
    # COM
    ("詹俊", "COM-002", "track"),
    ("张路", "COM-003", "track"),
    ("直播间", "COM-001", "track"),
    # TUN
    ("通道", "TUN", "track"),
    # BUS
    ("大巴", "BUS", "track"),
    # CAF / FAN / CON
    ("食堂", "CAF", "track"),
    ("签名", "FAN-002", "track"),
    ("合影", "FAN-003", "track"),
    ("合同", "CON", "track"),
    # HAF
    ("半场休息", "HAF", "track"),
    ("更衣室里", "HAF/M08", "track"),
    # SMS patterns
    ("她回", "SMS", "track"),
    ("他回", "SMS", "track"),
    # celebration
    ("传得漂亮", "M09", "track"),
    ("击掌", "M09", "track"),
    # common talk
    ("腿酸", "TALK-001", "track"),
    ("铁桶", "TALK-010", "track"),
    ("轮换", "TALK-017", "track"),
    ("进场那一下朝摄像区", "LISA-LOOK", "overuse"),
    ("朝摄像区抬", "LISA-LOOK", "overuse"),
    ("朝摄像区看", "LISA-LOOK", "overuse"),
    ("别老惦记回头", "LISA-LOOK", "overuse"),
    ("球一开出去", "LISA-LOOK", "overuse"),
]


def main():
    text = BODY.read_text(encoding="utf-8")
    lines = text.splitlines()
    hdr = re.compile(r"^第([一二三四五六七八九十百零〇\d]+)章")
    chapters = []
    cur = start = None
    buf = []
    for i, l in enumerate(lines, 1):
        s = l.strip()
        m = hdr.match(s)
        if m and len(s) < 60:
            if cur is not None:
                chapters.append((cur, start, i - 1, "\n".join(buf), buf[0] if buf else ""))
            cur = cn2int(m.group(1))
            start = i
            buf = [l]
        elif cur is not None:
            buf.append(l)
    if cur is not None:
        chapters.append((cur, start, len(lines), "\n".join(buf), buf[0] if buf else ""))

    per_ch = []
    id_usage = defaultdict(list)  # module_id -> [ch,...]

    for num, a, b, body, title in chapters:
        hits = []
        for phrase, mid, sev in PHRASES:
            cnt = body.count(phrase)
            if cnt:
                hits.append({"phrase": phrase, "id": mid, "count": cnt, "sev": sev})
                id_usage[mid].append(num)
        # dedupe ids in id_usage for this ch once per phrase type — already per phrase
        per_ch.append(
            {
                "ch": num,
                "title": title.strip(),
                "lines": f"{a}-{b}",
                "hits": hits,
            }
        )

    # nearby duplicate: same id in consecutive chapters (within gap<=2)
    nearby = []
    for mid, chs in id_usage.items():
        uniq = sorted(set(chs))
        for i in range(len(uniq) - 1):
            if uniq[i + 1] - uniq[i] <= 2:
                nearby.append({"id": mid, "chs": [uniq[i], uniq[i + 1]]})

    # overuse: appears in >=5 chapters for track/overuse types that should rotate
    OVERUSE_IDS = {
        "REC-016",
        "REC-002",
        "REC-001",
        "REC-004",
        "REC-010",
        "SMS-011",
        "SMS-SLEEP",
        "TUN-COLD",
        "LISA-LOOK",
        "M04-GESTURE",
        "TALK-007",
        "TALK-001",
    }
    overused = []
    for mid, chs in id_usage.items():
        uniq = sorted(set(chs))
        if mid in OVERUSE_IDS and len(uniq) >= 4:
            overused.append({"id": mid, "n_ch": len(uniq), "chs": uniq})
        if mid.endswith("BAN") and uniq:
            overused.append({"id": mid, "n_ch": len(uniq), "chs": uniq, "note": "BAN present"})

    # write markdown report
    md = []
    md.append("# 全量模块审查 Ch1—36\n")
    md.append(f"> 自动扫描短语→模块编号；共 {len(chapters)} 章。\n")
    md.append("## 过用 / 禁写命中\n")
    for o in sorted(overused, key=lambda x: -x["n_ch"]):
        note = o.get("note", "")
        md.append(f"- **{o['id']}** ×{o['n_ch']}章：{o['chs']} {note}")
    md.append("\n## 近章撞车（间隔≤2）\n")
    # group nearby
    by_id = defaultdict(list)
    for n in nearby:
        by_id[n["id"]].append(n["chs"])
    for mid, pairs in sorted(by_id.items()):
        md.append(f"- **{mid}**: {pairs}")

    md.append("\n## 逐章选用标记\n")
    for o in per_ch:
        ids = sorted({h["id"] for h in o["hits"]})
        md.append(f"\n### Ch{o['ch']}　{o['title']}　（行{o['lines']}）")
        md.append(f"- 命中编号：{', '.join(ids) if ids else '（无关键词命中）'}")
        # group by id
        by = defaultdict(list)
        for h in o["hits"]:
            by[h["id"]].append(f"{h['phrase']}×{h['count']}[{h['sev']}]")
        for mid, items in sorted(by.items()):
            mark = "【已用】"
            if mid.endswith("BAN") or mid in ("PLAIN-BAN", "TALK-BAN", "LISA-BAN", "SMS-014-BAN"):
                mark = "【禁写命中·须改】"
            elif mid in OVERUSE_IDS and len(set(id_usage[mid])) >= 4:
                mark = "【已用·过用】"
            md.append(f"  - {mark} `{mid}`: {'; '.join(items)}")

    OUT_MD.write_text("\n".join(md), encoding="utf-8")
    OUT_JSON.write_text(
        json.dumps({"per_ch": per_ch, "id_usage": {k: sorted(set(v)) for k, v in id_usage.items()}, "overused": overused, "nearby": nearby}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print("Wrote", OUT_MD)
    print("Overused:")
    for o in sorted(overused, key=lambda x: -x["n_ch"]):
        print(o)
    print("Nearby count", len(nearby))


if __name__ == "__main__":
    main()

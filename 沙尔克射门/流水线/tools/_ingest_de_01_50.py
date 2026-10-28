# -*- coding: utf-8 -*-
"""Extract D/E ch1-50, C13-S1 volume, and draft scene blocks."""
import re
import json
from pathlib import Path

ROOT = Path(r"c:\Users\xiaol\Desktop\小说\沙尔克射门")
D_PATH = ROOT / r"参考文章\天才中场，我入西班牙带飞世界杯.txt"
E_PATH = ROOT / r"参考文章\足球球盲太子开局梭哈长传.txt"
C_PATH = ROOT / r"参考文章\满级传球的我，梅西C罗馋哭了.txt"
OUT = ROOT / r"流水线\reference_system\_ingest_de_tmp.json"

TAGS = [
    ("新人进入球队", ["加盟", "报到", "入队", "更衣室第一次", "新队友"]),
    ("青训日常", ["青训", "U18", "U19", "青年队", "预备队"]),
    ("宿舍", ["宿舍", "室友", "公寓"]),
    ("餐厅", ["餐厅", "食堂", "吃饭", "早餐"]),
    ("队友闲聊", ["闲聊", "开玩笑", "更衣室里"]),
    ("队友第一次注意主角", ["第一次注意", "这家伙", "谁啊"]),
    ("前辈带新人", ["带着你", "跟我来", "前辈"]),
    ("教练观察", ["主教练", "场边", "看着他"]),
    ("教练和助理讨论", ["助理", "助教", "低声"]),
    ("教练组会议", ["教练组", "开会", "战术室"]),
    ("训练分组", ["分组", "名单", "红队", "蓝队"]),
    ("训练安排", ["训练计划", "今天练", "热身"]),
    ("名单竞争", ["首发", "替补", "名单"]),
    ("训练后的评价", ["训练结束", "表现不错", "今天这样"]),
    ("俱乐部职业流程", ["合同", "体检", "手续", "注册"]),
    ("合同", ["合同", "年薪", "周薪", "签字"]),
    ("球探", ["球探", "观察员"]),
    ("管理层", ["主席", "总监", "经理"]),
    ("媒体", ["记者", "发布会", "采访", "热搜", "太阳报"]),
    ("球迷", ["球迷", "看台", "围巾"]),
    ("家庭/生活互动", ["爸", "妈", "家里", "老婆", "女友"]),
    ("比赛前", ["赛前", "更衣室", "出场通道"]),
    ("比赛后", ["赛后", "混合区", "大巴"]),
    ("更衣室", ["更衣室"]),
    ("替补席", ["替补席", "板凳"]),
    ("第一次正式比赛", ["首秀", "第一次上场"]),
    ("比赛机会决定", ["让他上", "换人", "机会"]),
    ("接球", ["停球", "接球"]),
    ("转身", ["转身"]),
    ("直塞", ["直塞"]),
    ("射门", ["射门", "抽射", "世界波"]),
    ("跑位", ["跑位", "空当"]),
    ("对抗", ["对抗", "肩膀"]),
    ("抢断", ["抢断", "拦截"]),
    ("反击", ["反击"]),
    ("高位逼抢", ["高位", "压迫", "逼抢"]),
    ("禁区动作", ["禁区"]),
    ("替补登场", ["替补上场", "换上"]),
]

TIME_SPLIT = re.compile(
    r"(?:^[　\s]*[.]{6,}\s*$)|(?:^[-]{8,}\s*$)|(?:^[　\s]*(?:第二天|次日|当天晚上|当晚|凌晨|赛后|赛前|半场结束|中场休息))",
    re.M,
)


def read_text(p):
    return p.read_text(encoding="utf-8", errors="replace")


def nonempty_paras(text):
    paras = []
    for line in text.splitlines():
        s = line.strip().replace("\u3000", "").strip()
        if not s:
            continue
        if set(s) <= {".", "-", "—", "_", "*"}:
            continue
        if s.startswith("--------------------------------"):
            continue
        paras.append(s)
    return paras


def chinese_len(s):
    return len(re.sub(r"\s+", "", s))


def tag_text(t):
    hits = []
    for name, kws in TAGS:
        if any(k in t for k in kws):
            hits.append(name)
    return hits


LOC_START = re.compile(
    r"^(?:更衣室|办公室|训练场|餐厅|食堂|宿舍|看台|大巴|酒店|发布会|混合区|通道|替补席|基地|心理咨询|摄影棚|二楼)"
)
JUMP = re.compile(r"^(?:与此同时|第二天|次日|当天晚上|当晚|凌晨|赛后|赛前|半场结束|中场休息)")


def split_scenes(body, max_scenes=8):
    paras = nonempty_paras(body)
    if not paras:
        return []
    chunks = []
    cur = []
    for p in paras:
        cut = False
        if re.fullmatch(r"[.。…]{6,}", p) or set(p) <= {".", "。", "…"}:
            cut = True
            p = None
        elif JUMP.search(p) and len(cur) >= 6:
            cut = True
        elif LOC_START.search(p) and len(cur) >= 8:
            cut = True
        if cut and cur:
            chunks.append(cur)
            cur = []
        if p:
            cur.append(p)
    if cur:
        chunks.append(cur)
    merged = []
    for ch in chunks:
        if merged and len(ch) < 5:
            merged[-1].extend(ch)
        else:
            merged.append(ch)
    if len(merged) == 1 and len(merged[0]) > 40:
        src = merged[0]
        n = 3 if len(src) > 70 else 2
        size = max(12, len(src) // n)
        merged = [src[i : i + size] for i in range(0, len(src), size)]
    merged = merged[:max_scenes]
    scenes = []
    for i, ch in enumerate(merged, 1):
        text = "\n".join(ch)
        words = chinese_len(text)
        dlg = sum(1 for x in ch if "“" in x or '"' in x)
        scenes.append(
            {
                "idx": i,
                "paras": ch,
                "para_count": len(ch),
                "word_count": words,
                "dialogue_paras": dlg,
                "action_paras": max(0, len(ch) - dlg),
                "tags": tag_text(text),
                "head": ch[:3],
                "tail": ch[-2:],
            }
        )
    return scenes


def parse_d(text):
    pat = re.compile(r"^第(\d+)章[ \t]*(.*)$", re.M)
    matches = list(pat.finditer(text))
    chs = []
    for i, m in enumerate(matches):
        n = int(m.group(1))
        if n > 50:
            break
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        title = m.group(2).strip()
        body = text[start:end]
        chs.append(
            {
                "n": n,
                "title": title,
                "start_line": text[: m.start()].count("\n") + 1,
                "end_line": text[:end].count("\n"),
                "body": body,
            }
        )
    return [c for c in chs if 1 <= c["n"] <= 50]


def parse_e(text):
    pat = re.compile(r"^[ \t]*第(\d+)章[ \t]*(.*?)\s*$", re.M)
    matches = list(pat.finditer(text))
    chs = []
    for i, m in enumerate(matches):
        n = int(m.group(1))
        if n > 51:
            break
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        title = m.group(2).strip()
        body = text[start:end]
        chs.append(
            {
                "n": n,
                "title": title,
                "start_line": text[: m.start()].count("\n") + 1,
                "end_line": text[:end].count("\n"),
                "body": body,
            }
        )
    return [c for c in chs if 1 <= c["n"] <= 50]


def match_off_on(tags, title, body):
    match_k = ["比赛", "首秀", "上场", "射门", "进球", "助攻", "换人", "半场", "终场", "点球", "角球"]
    off_k = ["宿舍", "餐厅", "合同", "记者", "论坛", "采访", "日记", "代言", "酒店"]
    t = title + body[:800]
    m = sum(1 for k in match_k if k in t)
    o = sum(1 for k in off_k if k in t)
    if m > o + 1:
        return "比赛"
    if o > m:
        return "场外"
    if m and o:
        return "混合"
    return "场外" if "训练" in t else "混合"


def youth_fit(title, body, tags):
    t = title + body
    bad = ["一线队首发", "英超首秀", "国家队", "世界杯", "欧冠正赛", "代言拍摄", "女友", "迷妹"]
    good = ["青训", "青年", "预备", "报到", "宿舍", "训练场", "U18", "U19"]
    if any(k in t[:1200] for k in good) and not any(k in title for k in ["世界杯", "欧冠", "代言"]):
        return "部分适合（需换队名/人物）"
    if any(k in title for k in ["世界杯", "欧冠", "代言", "热搜", "双红会"]):
        return "低：一线队/大赛/传播，抢阶段"
    return "需改造：机制可借，壳不能搬"


def ident_risk(title, body):
    t = title + body[:1500]
    high = ["福登", "维纳尔杜姆", "杰拉德", "温格", "穆里尼奥", "拉涅利", "默特萨克", "老特拉福德", "酋长", "太阳报"]
    if any(k in t for k in high):
        return "高"
    if "热搜" in t or "论坛" in t or "置顶" in t:
        return "高"
    return "中"


def rec_stage(fit, tags, match):
    if "青训日常" in tags or "新人进入球队" in tags or "宿舍" in tags:
        return "西班牙人青训初期（Ch12+）"
    if match == "比赛" and "第一次正式比赛" in tags:
        return "第一次正式比赛阶段"
    if "媒体" in tags:
        return "有合法传播后"
    if "合同" in tags:
        return "合同节点"
    return "按功能调用，不按原章序"


def build_book(chs, book):
    out = []
    total_scenes = 0
    for c in chs:
        scenes = split_scenes(c["body"])
        total_scenes += len(scenes)
        paras = nonempty_paras(c["body"])
        tags = tag_text(c["title"] + "\n" + c["body"])
        match = match_off_on(tags, c["title"], c["body"])
        item = {
            "n": c["n"],
            "title": c["title"],
            "start_line": c["start_line"],
            "end_line": c["end_line"],
            "para_count": len(paras),
            "word_count": chinese_len("".join(paras)),
            "tags": tags[:12],
            "match_off": match,
            "youth_fit": youth_fit(c["title"], c["body"], tags),
            "ident": ident_risk(c["title"], c["body"]),
            "rec_stage": rec_stage(None, tags, match),
            "core_event": sorted(paras[:20], key=len, reverse=True)[0][:100] if paras else "",
            "core_event2": paras[min(12, len(paras) - 1)][:80] if len(paras) > 12 else "",
            "core_event3": paras[-1][:80] if paras else "",
            "scenes": [
                {
                    "scene_id": f"{book}{c['n']:02d}-S{s['idx']}",
                    "para_count": s["para_count"],
                    "word_count": s["word_count"],
                    "dialogue_paras": s["dialogue_paras"],
                    "action_paras": s["action_paras"],
                    "tags": s["tags"][:10],
                    "head": s["head"],
                    "tail": s["tail"],
                }
                for s in scenes
            ],
        }
        out.append(item)
    return out, total_scenes


def c13_volume():
    text = read_text(C_PATH)
    m13 = re.search(r"^第13章.*$", text, re.M)
    m14 = re.search(r"^第14章.*$", text, re.M)
    body = text[m13.end() : m14.start()]
    # split morning: 凌晨五点
    idx = body.find("凌晨五点")
    forum = body[:idx] if idx != -1 else body
    paras = nonempty_paras(forum)
    dlg = sum(1 for p in paras if "“" in p or p.startswith("-【") or p.startswith("【"))
    return {
        "start_line": text[: m13.start()].count("\n") + 1,
        "forum_end_marker": "凌晨五点",
        "raw_lines": forum.count("\n"),
        "natural_paras": len([ln for ln in forum.splitlines() if ln.strip()]),
        "effective_paras": len(paras),
        "word_count": chinese_len("".join(paras)),
        "dialogue_paras": dlg,
        "narrative_paras": len(paras) - dlg,
        "preview": paras[:6],
        "last": paras[-4:],
    }


def main():
    d_chs = parse_d(read_text(D_PATH))
    e_chs = parse_e(read_text(E_PATH))
    d, d_sc = build_book(d_chs, "D")
    e, e_sc = build_book(e_chs, "E")
    data = {
        "d_last_chapter": d[-1]["n"] if d else 0,
        "e_last_chapter": e[-1]["n"] if e else 0,
        "d_scene_count": d_sc,
        "e_scene_count": e_sc,
        "c13s1": c13_volume(),
        "d": d,
        "e": e,
    }
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print("D chapters", len(d), "scenes", d_sc, "last", data["d_last_chapter"])
    print("E chapters", len(e), "scenes", e_sc, "last", data["e_last_chapter"])
    print("C13-S1", data["c13s1"])


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""Pick high-signal chapters and dump short source windows. Do not copy into the research essays wholesale."""
import json
import re
from pathlib import Path

ROOT = Path(r"c:\Users\xiaol\Desktop\小说\沙尔克射门")
CRAFT = ROOT / "参考模块数据库" / "chapters_craft"
OUT = ROOT / "足球网文写作研究" / "_extracts"

BOOKS = {
    "A": {
        "craft": "A",
        "src": ROOT / "参考文章" / "足球：国足开除，转身捧起欧洲杯.txt",
        "want": ("M01", "M09", "M15"),
    },
    "MANJI": {
        "craft": "B",
        "src": ROOT / "参考文章" / "满级传球的我，梅西C罗馋哭了.txt",
        "want": ("M11", "M04", "M17", "M08", "M02"),
    },
}

HAN = re.compile(r"[\u4e00-\u9fff]")


def top_modules(data):
    scores = {}
    for e in data.get("entries") or []:
        mod = (e.get("module") or "").split("_")[0]
        scores[mod] = max(scores.get(mod, 0), int(e.get("hit_score") or 0))
    return scores


def window(lines, start, end, n=18):
    body = []
    for i in range(start - 1, min(end, len(lines))):
        t = lines[i].strip()
        if t and not t.startswith("---"):
            body.append(t)
    if len(body) <= n:
        return body
    head = body[: n // 2]
    tail = body[-(n // 2) :]
    return head + ["……"] + tail


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for key, spec in BOOKS.items():
        lines = spec["src"].read_text(encoding="utf-8").splitlines()
        rows = []
        for n in range(1, 201):
            p = CRAFT / spec["craft"] / f"Ch{n:03d}.json"
            if not p.exists():
                continue
            data = json.loads(p.read_text(encoding="utf-8"))
            scores = top_modules(data)
            if not any(scores.get(m, 0) >= 4 for m in spec["want"]):
                continue
            start, end = int(data["start_line"]), int(data["end_line"])
            blob = "\n".join(lines[start - 1 : end])
            rows.append(
                {
                    "ch": n,
                    "title": data.get("title"),
                    "lines": f"L{start}-L{end}",
                    "han": len(HAN.findall(blob)),
                    "scores": {k: v for k, v in scores.items() if v >= 3},
                    "sample": window(lines, start, end),
                }
            )
        # keep a spread: early, mid, late
        picked = []
        if rows:
            step = max(1, len(rows) // 28)
            for i in range(0, len(rows), step):
                picked.append(rows[i])
            if picked[-1]["ch"] != rows[-1]["ch"]:
                picked.append(rows[-1])
        text = []
        for r in picked:
            text.append(f"## Ch{r['ch']} {r['title']} {r['lines']} han={r['han']} {r['scores']}")
            text.extend(r["sample"])
            text.append("")
        (OUT / f"{key}_sample.md").write_text("\n".join(text), encoding="utf-8")
        print(key, "candidates", len(rows), "picked", len(picked))


if __name__ == "__main__":
    main()

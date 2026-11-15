# -*- coding: utf-8 -*-
"""Search deep-scene libraries by function fields already in the files.

Does not invent function tags. Paragraph jsonl rows whose function is 无
are counted in --stats and are not search hits.

  py -3 流水线/function_search.py --stats
  py -3 流水线/function_search.py --category COACH
  py -3 流水线/function_search.py --query "征召" --top 8

--category reads the category field already stored on each scene.
--query only checks whether those characters appear in an existing field.
Neither call is a semantic search, and neither invents a function tag.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAPS = ROOT / "流水线" / "reference_system" / "maps"
ENGINE = ROOT / "足球网文精读Map" / "map_engine.py"
JSONL = ROOT / "足球网文精读Map"

# Deep-library letter is the WF letter used in that file's own header.
LIBS = {
    "B": MAPS / "B_DEEP_SCENE_LIBRARY_01_50.md",
    "C": MAPS / "C_DEEP_SCENE_LIBRARY_01_50.md",
    "D": MAPS / "D_DEEP_SCENE_LIBRARY_01_50.md",
    "E": MAPS / "E_DEEP_SCENE_LIBRARY_01_50.md",
}

# map_engine.py book "B" loads B_paragraphs.jsonl, which is 满级传球, not 点满.
JSONL_BOOK = {
    "A": "REF-GUOZU",
    "B": "REF-MANJI",
}


def parse_blocks(text):
    scenes = []
    for block in re.findall(r"```text\n(.*?)```", text, re.S):
        parts = re.split(r"\n(?=scene_id:)", block)
        for part in parts:
            if "scene_id:" not in part:
                continue
            fields = {}
            for line in part.splitlines():
                if ":" not in line:
                    continue
                key, val = line.split(":", 1)
                key = key.strip()
                if not key or " " in key:
                    continue
                fields[key] = val.strip()
            if fields.get("scene_id"):
                scenes.append(fields)
    return scenes


def line_no(value):
    if not value:
        return None
    match = re.search(r"L(\d+)", value)
    return int(match.group(1)) if match else None


def load_scenes():
    rows = []
    for letter, path in LIBS.items():
        if not path.exists():
            continue
        for fields in parse_blocks(path.read_text(encoding="utf-8")):
            fields["_library"] = letter
            fields["_path"] = str(path.relative_to(ROOT))
            fields["_start"] = line_no(fields.get("scene_start", ""))
            fields["_end"] = line_no(fields.get("scene_end", ""))
            rows.append(fields)
    return rows


def engine_spans():
    """Hand spans in map_engine.py. Book B there is jsonl B = 满级传球."""
    text = ENGINE.read_text(encoding="utf-8")
    spans = []
    for name, book, start, end in re.findall(
        r'"([^"]+)":\s*\("([AB])",\s*(\d+),\s*(\d+)\)', text
    ):
        spans.append(
            {
                "scene_id": "SPAN:" + name,
                "core_function": name,
                "category": "MAP_ENGINE_SPAN",
                "_library": book,
                "_jsonl_book": JSONL_BOOK[book],
                "_start": int(start),
                "_end": int(end),
                "_path": "足球网文精读Map/map_engine.py",
                "scene_structure": "",
                "interaction_type": "",
            }
        )
    return spans


def jsonl_stats():
    out = {}
    for book in ("A", "B"):
        path = JSONL / f"{book}_paragraphs.jsonl"
        total = filled = 0
        if not path.exists():
            out[book] = {"missing": True}
            continue
        for line in path.open(encoding="utf-8"):
            row = json.loads(line)
            total += 1
            if row.get("function") not in (None, "", "无"):
                filled += 1
        out[book] = {
            "ref": JSONL_BOOK[book],
            "paragraphs": total,
            "function_filled": filled,
            "searchable_by_function": filled,
            "not_searchable": total - filled,
        }
    return out


def blob(scene, fields):
    return "\n".join(scene.get(name, "") for name in fields)


def search(query, top, forbid):
    tokens = [t for t in re.split(r"\s+", query.strip()) if t]
    hits = []
    for scene in load_scenes() + engine_spans():
        core = scene.get("core_function", "")
        secondary = scene.get("secondary_function", "")
        category = scene.get("category", "") + " " + scene.get("sub_category", "")
        interaction = scene.get("interaction_type", "")
        structure = scene.get("scene_structure", "")
        score = 0
        matched = []
        for token in tokens:
            if token in core:
                score += 3
                matched.append("core:" + token)
            elif token in secondary:
                score += 2
                matched.append("secondary:" + token)
            elif token in category:
                score += 2
                matched.append("category:" + token)
            elif token in interaction or token in structure:
                score += 1
                matched.append("chain:" + token)
        if score <= 0:
            continue
        reasons = []
        hay = core + secondary + scene.get("characters", "") + scene.get("recommended_use", "")
        for word in forbid:
            if word and word in hay:
                reasons.append("含禁用事实:" + word)
        hits.append((score, scene, matched, reasons))
    hits.sort(key=lambda item: (-item[0], item[1].get("scene_id", "")))
    return hits[:top]


def scene_line(scene, matched, reasons):
    start = scene.get("_start")
    end = scene.get("_end")
    span = f"L{start}–L{end}" if start else "行号缺失"
    chain = scene.get("scene_structure") or "无scene_structure"
    exchanges = scene.get("dialogue_exchange_count", "缺失")
    flag = "BLOCKED" if reasons else "CANDIDATE"
    return (
        f"{flag}\t{scene.get('scene_id')}\t{scene.get('_library')}\t{span}\t"
        f"score={matched}\texchanges={exchanges}\t"
        f"function={scene.get('core_function','')}\t"
        f"chain={chain}\t"
        f"block={';'.join(reasons) if reasons else '-'}\t"
        f"file={scene.get('_path','')}"
    )


def reading_chain_gap(source_exchanges, claimed_turns):
    """A long source dialogue is not covered by one summary arrow.

    Returns TURN_COLLAPSE when the source has at least four exchanges and the
    claimed chain has fewer than two turns. Returns empty when the source
    itself is short. Does not require a fixed beat count.
    """
    try:
        exchanges = int(source_exchanges)
    except (TypeError, ValueError):
        return ""
    if exchanges >= 4 and claimed_turns < 2:
        return "TURN_COLLAPSE"
    return ""


def list_category(name):
    """Return scenes whose stored category contains this word.

    Empty core_function stays in the list and is marked missing.
    The caller still has to open the cited lines.
    """
    needle = name.strip().upper()
    found = []
    for scene in load_scenes():
        category = scene.get("category", "").upper()
        if needle and needle in category:
            found.append(scene)
    return found


def print_category(name):
    rows = list_category(name)
    print("MATCH_MODE category_field")
    print("CATEGORY", name.strip().upper())
    if not rows:
        print("NO_MATCH")
        return
    for scene in rows:
        function = scene.get("core_function") or "FUNCTION_FIELD_MISSING"
        interaction = scene.get("interaction_type") or "交互字段缺失"
        structure = scene.get("scene_structure") or "无scene_structure"
        print(scene_line(scene, [interaction], []))
        print("  function=" + function)
        print("  structure=" + structure)
    print("count", len(rows))


def print_stats():
    scenes = load_scenes()
    spans = engine_spans()
    with_fn = [s for s in scenes if s.get("core_function")]
    with_line = [s for s in scenes if s.get("_start")]
    with_ix = [
        s for s in scenes
        if s.get("interaction_type") or s.get("dialogue_exchange_count")
    ]
    with_chain = [s for s in scenes if "→" in s.get("scene_structure", "")]
    print("MATCH_MODE substring_on_existing_fields")
    print("deep_scene_libraries", len(LIBS))
    print("deep_scenes", len(scenes))
    print("with_core_function", len(with_fn))
    print("with_line_number", len(with_line))
    print("with_interaction_field", len(with_ix))
    print("with_scene_structure_chain", len(with_chain))
    print("summary_only_no_function", len(scenes) - len(with_fn))
    print("map_engine_hand_spans", len(spans))
    print("jsonl_letter_clash jsonl_B_is", JSONL_BOOK["B"], "deep_library_B_is REF-DIANMAN")
    for book, row in jsonl_stats().items():
        print("jsonl", book, json.dumps(row, ensure_ascii=False))
    print("not_in_search A_deep_library missing")
    print("not_in_search jsonl_rows_function_无 cannot be retrieved by function")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--stats", action="store_true")
    parser.add_argument("--category", default="", help="existing category field, e.g. COACH")
    parser.add_argument("--query", default="")
    parser.add_argument("--top", type=int, default=8)
    parser.add_argument("--forbid", default="", help="comma words; hit is marked BLOCKED, not deleted")
    args = parser.parse_args()
    if args.category:
        print_category(args.category)
        if not args.query and not args.stats:
            return 0
    if args.stats or not args.query:
        print_stats()
        if not args.query:
            return 0
    forbid = [w.strip() for w in args.forbid.split(",") if w.strip()]
    print("MATCH_MODE substring_on_existing_fields")
    print("QUERY", args.query)
    hits = search(args.query, args.top, forbid)
    if not hits:
        print("NO_MATCH")
        return 0
    for score, scene, matched, reasons in hits:
        print(f"{score}\t" + scene_line(scene, matched, reasons))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Rebuild the research scene database from SCENE_DATABASE.jsonl.

The demo database data/scenes.sqlite is never opened for writing.
Historical patch scripts are not executed.
Project root is this file's grandparent, or NOVEL_PROJECT_ROOT.
"""

from __future__ import annotations

import csv
import json
import os
import re
import sqlite3
import sys
from pathlib import Path

LINE_RE = re.compile(r"L(\d+)(?:\s*[–\-]\s*L?(\d+))?")

SAMPLES = [
    "R01-S001",
    "R01-S038",
    "R02-S001",
    "R02-S037",
    "R03-S001",
    "R03-S038",
    "R04-S001",
    "R04-S013",
    "R04-S037",
    "R05-S001",
    "R05-S038",
    "R06-S001",
    "R06-S039",
]

BOOK_FILES = {
    "R01": "全球冰封：我打造了末日安全屋.txt",
    "R02": "暴雪末日：废土避难所求生.txt",
    "R03": "每天三次解析，我在末世解析神明.txt",
    "R04": "全民公路求生：我的房车无限进化.txt",
    "R05": "末世降临：18楼全员恶人.txt",
    "R06": "移动城市，神级资源批发商.txt",
    "R07": "末日手艺人：斩诡强化万物.txt",
}


def project_root() -> Path:
    env = os.environ.get("NOVEL_PROJECT_ROOT")
    if env:
        return Path(env).resolve()
    return Path(__file__).resolve().parents[1]


def load_jsonl(path: Path) -> tuple[list[dict], list[str]]:
    errors: list[str] = []
    rows: list[dict] = []
    seen: dict[str, int] = {}
    text = path.read_text(encoding="utf-8")
    if text.startswith("\ufeff"):
        errors.append("jsonl has utf-8 BOM")
    for number, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"line {number} json: {exc}")
            continue
        scene_id = row.get("scene_id")
        if not scene_id:
            errors.append(f"line {number} missing scene_id")
            continue
        if scene_id in seen:
            errors.append(f"duplicate scene_id {scene_id} at lines {seen[scene_id]} and {number}")
        seen[scene_id] = number
        rows.append(row)
    return rows, errors


def load_chapters(path: Path) -> tuple[dict[tuple[str, str], dict], list[str], list[str]]:
    errors: list[str] = []
    notes: list[str] = []
    chapters: dict[tuple[str, str], dict] = {}
    raw = path.read_bytes()[:3]
    if raw == b"\xef\xbb\xbf":
        notes.append("chapter map is utf-8 with BOM; reader strips it")
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        expected = {
            "book_id",
            "chapter_id",
            "chapter_number",
            "title",
            "line_start",
            "line_end",
            "char_start",
            "char_end",
            "char_len",
        }
        missing = expected - set(reader.fieldnames or [])
        if missing:
            errors.append("chapter map missing columns " + ",".join(sorted(missing)))
        for row in reader:
            key = (row["book_id"], row["chapter_id"])
            if key in chapters:
                errors.append(f"duplicate chapter {row['chapter_id']}")
            chapters[key] = row
    return chapters, errors, notes


def card_lines(location_ref: str) -> tuple[int | None, int | None]:
    match = LINE_RE.search(location_ref or "")
    if not match:
        return None, None
    start = int(match.group(1))
    end = int(match.group(2)) if match.group(2) else None
    return start, end


def evidence_status(row: dict, source_ok: bool) -> str:
    if not source_ok:
        return "MISSING_SOURCE"
    label = (row.get("verification") or "").strip().lower()
    if label == "reread":
        return "PRIOR_NOTES"
    return "UNVERIFIED"


def apply_verdicts(path: Path, rows: list[dict]) -> list[str]:
    notes: list[str] = []
    if not path.exists():
        notes.append("no evidence_verdicts.json; sampled rows stay at their default status")
        return notes
    verdicts = json.loads(path.read_text(encoding="utf-8"))
    allowed = {"VERIFIED", "PRIOR_NOTES", "UNVERIFIED", "MISSING_SOURCE"}
    by_id = {row["scene_id"]: row for row in rows}
    for scene_id, verdict in verdicts.items():
        status = verdict.get("status")
        if status not in allowed:
            notes.append(f"ignored verdict {scene_id}: bad status")
            continue
        row = by_id.get(scene_id)
        if row is None:
            notes.append(f"ignored verdict {scene_id}: scene missing")
            continue
        if not verdict.get("source_path") or not verdict.get("line_start"):
            notes.append(f"verdict {scene_id} missing source path or line; not applied")
            continue
        row["evidence_status"] = status
        row["evidence_note"] = verdict.get("note", "")
        row["evidence_line"] = int(verdict["line_start"])
    return notes


SCHEMA = """
CREATE TABLE books (
    book_id TEXT PRIMARY KEY,
    relative_path TEXT NOT NULL,
    file_exists INTEGER NOT NULL,
    readable INTEGER NOT NULL
);

CREATE TABLE chapters (
    book_id TEXT NOT NULL,
    chapter_id TEXT NOT NULL,
    chapter_number INTEGER,
    title TEXT,
    line_start INTEGER,
    line_end INTEGER,
    char_start INTEGER,
    char_end INTEGER,
    PRIMARY KEY (book_id, chapter_id)
);

CREATE TABLE scenes (
    scene_id TEXT PRIMARY KEY,
    book_id TEXT NOT NULL,
    chapter_id TEXT NOT NULL,
    location_ref TEXT,
    map_line_start INTEGER,
    map_line_end INTEGER,
    card_line_start INTEGER,
    card_line_end INTEGER,
    place TEXT,
    people TEXT,
    function_tag TEXT,
    cause TEXT,
    action_chain TEXT,
    interaction_chain TEXT,
    conflict TEXT,
    turn TEXT,
    result TEXT,
    state_change TEXT,
    payoff TEXT,
    reusable TEXT,
    form TEXT,
    function TEXT,
    beat TEXT,
    payload_json TEXT,
    chain_steps_json TEXT NOT NULL,
    prior_verification TEXT,
    evidence_status TEXT NOT NULL,
    evidence_note TEXT,
    corpus TEXT NOT NULL DEFAULT 'research',
    is_demo INTEGER NOT NULL DEFAULT 0,
    FOREIGN KEY (book_id, chapter_id) REFERENCES chapters(book_id, chapter_id)
);

CREATE INDEX idx_scenes_book ON scenes(book_id);
CREATE INDEX idx_scenes_status ON scenes(evidence_status);
CREATE INDEX idx_scenes_demo ON scenes(is_demo);
"""


def write_db(db_path: Path, chapters: dict, rows: list[dict], book_status: dict[str, tuple[int, int]]) -> None:
    if db_path.exists():
        db_path.unlink()
    conn = sqlite3.connect(db_path)
    try:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.executescript(SCHEMA)
        for book_id, filename in BOOK_FILES.items():
            exists, readable = book_status[book_id]
            conn.execute(
                "INSERT INTO books VALUES (?, ?, ?, ?)",
                (book_id, "01_REFERENCES/" + filename, exists, readable),
            )
        for (book_id, chapter_id), chapter in chapters.items():
            if book_id not in BOOK_FILES:
                continue
            conn.execute(
                "INSERT INTO chapters VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    book_id,
                    chapter_id,
                    int(chapter["chapter_number"]),
                    chapter["title"],
                    int(chapter["line_start"]),
                    int(chapter["line_end"]),
                    int(chapter["char_start"]),
                    int(chapter["char_end"]),
                ),
            )
        for row in rows:
            chapter = chapters[(row["book_id"], row["chapter_id"])]
            card_start, card_end = card_lines(row.get("location_ref") or "")
            beat = row.get("beat")
            if not isinstance(beat, str):
                beat = json.dumps(beat, ensure_ascii=False)
            conn.execute(
                """
                INSERT INTO scenes (
                    scene_id, book_id, chapter_id, location_ref,
                    map_line_start, map_line_end, card_line_start, card_line_end,
                    place, people, function_tag, cause, action_chain, interaction_chain,
                    conflict, turn, result, state_change, payoff, reusable,
                    form, function, beat, payload_json, chain_steps_json,
                    prior_verification, evidence_status, evidence_note, corpus, is_demo
                ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                """,
                (
                    row["scene_id"],
                    row["book_id"],
                    row["chapter_id"],
                    row.get("location_ref"),
                    int(chapter["line_start"]),
                    int(chapter["line_end"]),
                    card_start,
                    card_end,
                    row.get("place"),
                    row.get("people"),
                    row.get("function_tag"),
                    row.get("cause"),
                    row.get("action_chain"),
                    row.get("interaction_chain"),
                    row.get("conflict"),
                    row.get("turn"),
                    row.get("result"),
                    row.get("state_change"),
                    row.get("payoff"),
                    row.get("reusable"),
                    row.get("form"),
                    row.get("function"),
                    beat,
                    json.dumps(row.get("payload"), ensure_ascii=False),
                    json.dumps(row.get("chain_steps"), ensure_ascii=False),
                    row.get("verification"),
                    row["evidence_status"],
                    row.get("evidence_note", ""),
                    "research",
                    0,
                ),
            )
        conn.commit()
    finally:
        conn.close()


def source_status(root: Path) -> dict[str, tuple[int, int, str]]:
    status: dict[str, tuple[int, int, str]] = {}
    for book_id, filename in BOOK_FILES.items():
        path = root / "01_REFERENCES" / filename
        if not path.exists():
            status[book_id] = (0, 0, "MISSING_SOURCE")
            continue
        try:
            with path.open(encoding="utf-8") as handle:
                handle.readline()
            status[book_id] = (1, 1, "readable-utf-8")
        except UnicodeError:
            status[book_id] = (1, 0, "encoding-failed")
        except OSError as exc:
            status[book_id] = (1, 0, f"open-failed {exc}")
    return status


def structural_errors(rows: list[dict], chapters: dict) -> list[str]:
    errors: list[str] = []
    chapter_owner: dict[str, list[str]] = {}
    required = [
        "scene_id",
        "book_id",
        "chapter_id",
        "action_chain",
        "interaction_chain",
        "conflict",
        "state_change",
        "form",
        "function",
        "beat",
        "payload",
        "chain_steps",
    ]
    for row in rows:
        scene_id = row["scene_id"]
        if str(scene_id).startswith("DEMO"):
            errors.append(f"{scene_id} is a demo id inside the research file")
        for key in required:
            if key not in row or row[key] in ("", None, [], {}):
                errors.append(f"{scene_id} missing {key}")
        steps = row.get("chain_steps")
        if not isinstance(steps, list) or len(steps) != 8:
            errors.append(f"{scene_id} chain_steps {0 if not isinstance(steps, list) else len(steps)}")
        if not isinstance(row.get("payload"), dict):
            errors.append(f"{scene_id} payload is not an object")
        key = (row.get("book_id"), row.get("chapter_id"))
        if key not in chapters:
            errors.append(f"{scene_id} chapter foreign key missing {key[1]}")
        else:
            chapter_owner.setdefault(row["chapter_id"], []).append(scene_id)
        if row.get("book_id") and row.get("chapter_id"):
            if not str(row["chapter_id"]).startswith(str(row["book_id"]) + "-"):
                errors.append(f"{scene_id} book/chapter mismatch")
    special = next((row for row in rows if row["scene_id"] == "R04-S013"), None)
    if special is None:
        errors.append("R04-S013 missing")
    elif special.get("chapter_id") != "R04-C0013":
        errors.append("R04-S013 chapter changed")
    return errors


def retrieval_tests(db_path: Path, demo_path: Path) -> list[str]:
    results: list[str] = []
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute("PRAGMA foreign_keys = ON")
        fk = conn.execute("PRAGMA foreign_key_check").fetchall()
        results.append(f"foreign_key_check rows: {len(fk)}")
        demo_leak = conn.execute("SELECT COUNT(*) FROM scenes WHERE is_demo != 0 OR corpus != 'research'").fetchone()[0]
        results.append(f"non-research rows in research db: {demo_leak}")
        hit = conn.execute(
            """
            SELECT scene_id, book_id, chapter_id
            FROM scenes
            WHERE book_id = 'R04' AND scene_id = 'R04-S013'
              AND action_chain != '' AND chain_steps_json != ''
            """
        ).fetchone()
        results.append("R04-S013 retrieval: " + ("hit" if hit else "miss"))
        usable = conn.execute(
            "SELECT COUNT(*) FROM scenes WHERE evidence_status = 'VERIFIED' AND is_demo = 0"
        ).fetchone()[0]
        pending = conn.execute(
            "SELECT COUNT(*) FROM scenes WHERE evidence_status IN ('PRIOR_NOTES', 'UNVERIFIED')"
        ).fetchone()[0]
        missing = conn.execute(
            "SELECT COUNT(*) FROM scenes WHERE evidence_status = 'MISSING_SOURCE'"
        ).fetchone()[0]
        results.append(f"verified {usable}; prior_or_unverified {pending}; missing_source {missing}")
        counts = conn.execute(
            "SELECT evidence_status, COUNT(*) FROM scenes GROUP BY evidence_status ORDER BY evidence_status"
        ).fetchall()
        results.append("status " + ", ".join(f"{row[0]}={row[1]}" for row in counts))
    finally:
        conn.close()
    if demo_path.exists():
        demo = sqlite3.connect(demo_path)
        try:
            tables = [row[0] for row in demo.execute("SELECT name FROM sqlite_master WHERE type='table'")]
            if "scenes" in tables:
                leaked = demo.execute(
                    "SELECT COUNT(*) FROM scenes WHERE scene_id NOT LIKE 'DEMO%'"
                ).fetchone()[0]
                results.append(f"research ids inside demo db: {leaked}")
            else:
                results.append("demo db has no scenes table")
        finally:
            demo.close()
    else:
        results.append("demo db file absent")
    return results


def write_sample(root: Path, rows: list[dict], chapters: dict, out_path: Path) -> None:
    by_id = {row["scene_id"]: row for row in rows}
    lines = [
        "# 抽样原文",
        "",
        "本文件由 import_research.py 从六本原文按 CHAPTER_MAP 行号截出。",
        "截取不是验证结论。结论只写在 evidence_verdicts.json，而且只给本轮真正对照过的场景。",
        "",
    ]
    for scene_id in SAMPLES:
        row = by_id.get(scene_id)
        lines.append(f"## {scene_id}")
        lines.append("")
        if row is None:
            lines.append("场景不在 jsonl 中。")
            lines.append("")
            continue
        chapter = chapters.get((row["book_id"], row["chapter_id"]))
        filename = BOOK_FILES.get(row["book_id"], "")
        path = root / "01_REFERENCES" / filename
        lines.append(f"- 场景：{scene_id}")
        lines.append(f"- 书：{row['book_id']}")
        lines.append(f"- 章：{row['chapter_id']}")
        lines.append(f"- 原文：`01_REFERENCES/{filename}`")
        lines.append(f"- 卡片定位：{row.get('location_ref')}")
        if not chapter or not path.exists():
            lines.append("- 章节或原文缺失。")
            lines.append("")
            continue
        start = int(chapter["line_start"])
        end = int(chapter["line_end"])
        lines.append(f"- 章节行：{start}-{end}")
        file_lines = path.read_text(encoding="utf-8").splitlines()
        if start < 1 or end > len(file_lines):
            lines.append("- 行号超出文件。")
            lines.append("")
            continue
        header = file_lines[start - 1]
        lines.append(f"- 章头第 {start} 行：{header}")
        lines.append(f"- 卡片功能：{row.get('function_tag')}")
        lines.append(f"- 卡片冲突：{row.get('conflict')}")
        steps = row.get("chain_steps") or []
        if len(steps) >= 3:
            lines.append(f"- 卡片步骤3：{steps[2]}")
        lines.append("")
        lines.append("章头之后：")
        lines.append("")
        for number in range(start, min(start + 12, end) + 1):
            lines.append(f"{number}|{file_lines[number - 1]}")
        lines.append("")
        lines.append("章末：")
        lines.append("")
        for number in range(max(start, end - 7), end + 1):
            lines.append(f"{number}|{file_lines[number - 1]}")
        lines.append("")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    if "--rebuild" not in sys.argv:
        raise SystemExit(
            "停用：不加 --rebuild 不会覆盖研究库。"
            "权威文件是 02_REFERENCE_LIBRARY/research_scenes.sqlite"
        )
    root = project_root()
    jsonl_path = root / "reference_db" / "SCENE_DATABASE.jsonl"
    map_path = root / "reference_db" / "CHAPTER_MAP.csv"
    db_path = root / "02_REFERENCE_LIBRARY" / "research_scenes.sqlite"
    demo_path = root / "02_SCENE_DATABASE" / "data" / "scenes.sqlite"
    verdict_path = root / "09_WORKFLOW_TESTS" / "evidence_verdicts.json"
    report_path = root / "09_WORKFLOW_TESTS" / "RESEARCH_DB_REPORT.md"
    sample_path = root / "09_WORKFLOW_TESTS" / "evidence_sample.md"

    rows, json_errors = load_jsonl(jsonl_path)
    chapters, map_errors, map_notes = load_chapters(map_path)
    access = source_status(root)
    for row in rows:
        book = access.get(row.get("book_id"), (0, 0, "MISSING_SOURCE"))
        row["evidence_status"] = evidence_status(row, book[1] == 1)
        row["evidence_note"] = ""
    verdict_notes = apply_verdicts(verdict_path, rows)
    structure = structural_errors(rows, chapters)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    blocking = json_errors + map_errors + structure
    if blocking:
        report_path.write_text(
            "# 研究库导入\n\n未写入数据库。\n\n" + "\n".join(f"- {item}" for item in blocking) + "\n",
            encoding="utf-8",
        )
        raise SystemExit(1)
    book_flags = {book_id: (flags[0], flags[1]) for book_id, flags in access.items()}
    write_db(db_path, chapters, rows, book_flags)
    tests = retrieval_tests(db_path, demo_path)
    write_sample(root, rows, chapters, sample_path)
    report = [
        "# 研究库导入报告",
        "",
        f"- jsonl 行：{len(rows)}",
        f"- 章节行：{len(chapters)}",
        f"- 数据库：`02_REFERENCE_LIBRARY/research_scenes.sqlite`",
        f"- 演示库未写入：`02_SCENE_DATABASE/data/scenes.sqlite`",
        "",
        "## 原文访问",
        "",
    ]
    for book_id, flags in access.items():
        report.append(f"- {book_id}: exists={flags[0]} readable={flags[1]} {flags[2]}")
    report.extend(["", "## 解析与结构", ""])
    problems = json_errors + map_errors + structure
    report.extend(f"- {item}" for item in map_notes)
    if problems:
        report.extend(f"- {item}" for item in problems)
    else:
        report.append("- jsonl、章节外键、重复场景号、八步链、R04-S013 均通过。")
    report.extend(["", "## 证据判定", ""])
    report.extend(f"- {item}" for item in verdict_notes)
    report.extend(["", "## 检索", ""])
    report.extend(f"- {item}" for item in tests)
    report.append("")
    report_path.write_text("\n".join(report), encoding="utf-8")
    print(len(rows))
    print(len(problems))
    print(db_path.name)


if __name__ == "__main__":
    main()

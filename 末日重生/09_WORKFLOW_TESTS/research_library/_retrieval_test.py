# -*- coding: utf-8 -*-
"""Function retrieval against verified research scenes. ASCII console only."""
import sqlite3
from pathlib import Path

root = Path(__file__).resolve().parents[2]
db = root / "02_SCENE_DATABASE" / "data" / "research_scenes.sqlite"
out = root / "09_WORKFLOW_TESTS" / "research_library" / "_retrieval.txt"
conn = sqlite3.connect(db)
conn.row_factory = sqlite3.Row

queries = [
    ("车况差", "R04-S038", "function_tag LIKE '%不能跑%'"),
    ("取暖对照", "R04-S039", "function_tag LIKE '%取暖%'"),
    ("车战挂门", "R04-S040", "function_tag LIKE '%护栏%'"),
    ("没看见二阶", "R04-S041", "function_tag LIKE '%普通丧尸%'"),
    ("舒适索取", "R01-S049", "function_tag LIKE '%索取%'"),
    ("灾前采购", "R05-S049", "function_tag LIKE '%保命物%'"),
    ("讨要升级", "R05-S050", "function_tag LIKE '%踹门%'"),
    ("出发前分药", "R05-S051", "function_tag LIKE '%怎么分%'"),
    ("空间白给", "R05-S052", "function_tag LIKE '%不知道原因%'"),
    ("接触提示", "R07-S001", "function_tag LIKE '%松手%'"),
    ("活物无提示", "R07-S002", "function_tag LIKE '%活物%'"),
    ("击杀缩短", "R07-S003", "function_tag LIKE '%倒计时%'"),
    ("一次封顶", "R07-S004", "function_tag LIKE '%第二次%'"),
    ("不能许愿", "R07-S005", "function_tag LIKE '%许愿%'"),
    ("修复另计", "R07-S006", "function_tag LIKE '%修复%'"),
    ("长任务占位", "R07-S007", "function_tag LIKE '%唯一的强化%'"),
    ("单槽离开", "R07-S008", "function_tag LIKE '%只能强化一件%'"),
    ("空间折叠旧卡", "R04-S013", "scene_id = 'R04-S013'"),
    ("冰封开篇仍在", "R01-S001", "scene_id = 'R01-S001'"),
    ("冰河降临应为空", "", "function_tag LIKE '%冰河降临%' OR function LIKE '%冰河降临%'"),
]

lines = []
failed = 0
for name, expect, where in queries:
    sql = (
        "SELECT scene_id, evidence_status FROM scenes WHERE evidence_status = 'VERIFIED' AND ("
        + where
        + ") ORDER BY scene_id"
    )
    hits = conn.execute(sql).fetchall()
    got = [row["scene_id"] for row in hits]
    if expect == "":
        ok = len(got) == 0
    else:
        ok = expect in got
    if not ok:
        failed += 1
    lines.append(f"{'HIT' if ok else 'MISS'}\t{name}\texpect={expect or 'EMPTY'}\tgot={','.join(got) or '-'}")

# prior notes must not satisfy the new function searches
prior = conn.execute(
    """
    SELECT COUNT(*) FROM scenes
    WHERE evidence_status != 'VERIFIED'
      AND scene_id IN (
        'R04-S038','R04-S039','R04-S040','R04-S041','R01-S049',
        'R05-S049','R05-S050','R05-S051','R05-S052',
        'R07-S001','R07-S002','R07-S003','R07-S004',
        'R07-S005','R07-S006','R07-S007','R07-S008'
      )
    """
).fetchone()[0]
lines.append(f"new cards not verified: {prior}")
counts = conn.execute(
    "SELECT evidence_status, COUNT(*) c FROM scenes GROUP BY evidence_status ORDER BY 1"
).fetchall()
lines.append("status " + ", ".join(f"{row['evidence_status']}={row['c']}" for row in counts))
books = conn.execute(
    "SELECT book_id, SUM(evidence_status='VERIFIED') v, COUNT(*) n FROM scenes GROUP BY book_id ORDER BY book_id"
).fetchall()
lines.append("books " + ", ".join(f"{row['book_id']}:{row['v']}/{row['n']}" for row in books))
fk = conn.execute("PRAGMA foreign_key_check").fetchall()
lines.append(f"fk {len(fk)} failed {failed}")
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(failed)
print(prior)

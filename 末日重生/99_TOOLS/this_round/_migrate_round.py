# -*- coding: utf-8 -*-
"""Reversible archive moves and library copies. Does not delete sources."""
import csv
import hashlib
import os
import shutil
import stat
from datetime import datetime, timezone

ROOT = r"c:\Users\xiaol\Desktop\小说\末日重生"
PACK = os.path.join(ROOT, "9CE6A588E8A6_B8E796BAE6A5B8E58280E5BEB9E986")
LOG = os.path.join(ROOT, "MIGRATION_LOG.csv")
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

DIRS = [
    "00_CONTROL",
    "02_REFERENCE_LIBRARY/SCENE_CARDS",
    "02_REFERENCE_LIBRARY/EVENT_CHAINS",
    "02_REFERENCE_LIBRARY/PATTERNS",
    "02_REFERENCE_LIBRARY/PACING",
    "02_REFERENCE_LIBRARY/INDEXES",
    "02_REFERENCE_LIBRARY/VERIFY_LOG",
    "03_STORY_BIBLE",
    "04_STORY_OUTLINE",
    "05_LEDGER",
    "08_QA",
    "90_ARCHIVE/legacy_v3",
    "90_ARCHIVE/mixed_review_20261115",
    "90_ARCHIVE/legacy_power_system",
    "90_ARCHIVE/legacy_world_bible",
    "90_ARCHIVE/legacy_locks",
    "90_ARCHIVE/demo_isolated",
    "99_TOOLS/this_round",
]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path):
    return os.path.relpath(path, ROOT).replace("\\", "/")


rows = []


def log(action, old, new, reason, digest):
    rows.append([NOW, action, rel(old), rel(new), reason, digest])


for d in DIRS:
    os.makedirs(os.path.join(ROOT, d.replace("/", os.sep)), exist_ok=True)

moves = []
outline = os.path.join(ROOT, "04_OUTLINES")
for name in os.listdir(outline):
    if name.startswith("V3_") or name == "CURRENT_DIRECTION.md":
        moves.append((
            os.path.join(outline, name),
            os.path.join(ROOT, "90_ARCHIVE", "legacy_v3", name),
            "旧V3现行入口退出；第1-10章事实改由AUTHOR_LOCKS承接，原件可追溯",
        ))
moves.append((
    os.path.join(outline, "末日房车_前100章审查稿_待审核.md"),
    os.path.join(ROOT, "90_ARCHIVE", "mixed_review_20261115", "末日房车_前100章审查稿_待审核.md"),
    "文首修订与后文旧表并存，移出执行入口，全文保留",
))
power = os.path.join(ROOT, "05_POWER_SYSTEM_DESIGN")
for dirpath, _, names in os.walk(power):
    for name in names:
        src = os.path.join(dirpath, name)
        rel_inside = os.path.relpath(src, power)
        moves.append((
            src,
            os.path.join(ROOT, "90_ARCHIVE", "legacy_power_system", rel_inside),
            "源质、铭刻、九阶等旧候选退出现行输入",
        ))
bible = os.path.join(ROOT, "03_WORLD_BIBLE")
for dirpath, _, names in os.walk(bible):
    for name in names:
        src = os.path.join(dirpath, name)
        rel_inside = os.path.relpath(src, bible)
        moves.append((
            src,
            os.path.join(ROOT, "90_ARCHIVE", "legacy_world_bible", rel_inside),
            "旧世界观不得自动成为新正式设定",
        ))
moves.append((
    os.path.join(ROOT, "05_CHAPTER_PREP", "CH01_10", "CH01_10_MASTER_LOCK.md"),
    os.path.join(ROOT, "90_ARCHIVE", "legacy_locks", "CH01_10_MASTER_LOCK.md"),
    "旧锁含房子不卖、第17天20:00等，与已确认前十章冲突",
))

for src, dst, reason in moves:
    if not os.path.isfile(src):
        raise SystemExit("missing " + src)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.exists(dst):
        raise SystemExit("dest exists " + dst)
    digest = sha256(src)
    shutil.move(src, dst)
    if sha256(dst) != digest:
        raise SystemExit("hash changed " + src)
    log("move", src, dst, reason, digest)

copies = [
    (
        os.path.join(ROOT, "02_SCENE_DATABASE", "data", "research_scenes.sqlite"),
        os.path.join(ROOT, "02_REFERENCE_LIBRARY", "research_scenes.sqlite"),
        "研究库只读副本；原路径保留",
    ),
    (
        os.path.join(ROOT, "02_SCENE_DATABASE", "data", "scenes.sqlite"),
        os.path.join(ROOT, "90_ARCHIVE", "demo_isolated", "scenes.sqlite"),
        "4条演示库隔离副本；不并入研究库；原路径保留",
    ),
    (
        os.path.join(ROOT, "reference_db", "SCENE_DATABASE.jsonl"),
        os.path.join(ROOT, "02_REFERENCE_LIBRARY", "SCENE_CARDS", "SCENE_DATABASE.jsonl"),
        "原始场景卡副本，不重编号",
    ),
    (
        os.path.join(PACK, "01_参考资料馆", "SCHEMA_场景图书馆规范.md"),
        os.path.join(ROOT, "02_REFERENCE_LIBRARY", "SCHEMA_场景图书馆规范.md"),
        "接管包场景规范导入资料馆",
    ),
    (
        os.path.join(PACK, "01_参考资料馆", "可检索场景目录.csv"),
        os.path.join(ROOT, "02_REFERENCE_LIBRARY", "INDEXES", "可检索场景目录.csv"),
        "283张卡的检索目录",
    ),
    (
        os.path.join(PACK, "01_参考资料馆", "可检索场景目录.jsonl"),
        os.path.join(ROOT, "02_REFERENCE_LIBRARY", "INDEXES", "可检索场景目录.jsonl"),
        "检索目录jsonl副本",
    ),
    (
        os.path.join(PACK, "01_参考资料馆", "剧情功能检索索引.md"),
        os.path.join(ROOT, "02_REFERENCE_LIBRARY", "INDEXES", "剧情功能检索索引.md"),
        "功能索引副本",
    ),
    (
        os.path.join(PACK, "01_参考资料馆", "BOOK_REGISTRY_统一.md"),
        os.path.join(ROOT, "02_REFERENCE_LIBRARY", "BOOK_REGISTRY.md"),
        "统一书目副本；reference_db原件保留",
    ),
    (
        os.path.join(PACK, "01_参考资料馆", "TEMPLATE_事件链.json"),
        os.path.join(ROOT, "02_REFERENCE_LIBRARY", "EVENT_CHAINS", "TEMPLATE_事件链.json"),
        "事件链空模板",
    ),
    (
        os.path.join(PACK, "02_项目接管", "02_主编设计裁决与前100章骨架.md"),
        os.path.join(ROOT, "00_CONTROL", "MASTER_EDITOR_DESIGN.md"),
        "主编骨架原样导入，本轮不改写",
    ),
]
for src, dst, reason in copies:
    if not os.path.isfile(src):
        raise SystemExit("missing " + src)
    if os.path.exists(dst):
        raise SystemExit("dest exists " + dst)
    shutil.copy2(src, dst)
    digest = sha256(dst)
    if digest != sha256(src):
        raise SystemExit("copy mismatch " + src)
    log("copy", src, dst, reason, digest)

readonly = [
    os.path.join(ROOT, "02_SCENE_DATABASE", "data", "research_scenes.sqlite"),
    os.path.join(ROOT, "02_REFERENCE_LIBRARY", "research_scenes.sqlite"),
]
for path in readonly:
    os.chmod(path, stat.S_IREAD)

with open(LOG, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["time_utc", "action", "old_path", "new_path", "reason", "sha256"])
    w.writerows(rows)

print("logged", len(rows))

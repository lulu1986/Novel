# -*- coding: utf-8 -*-
import csv, os, sqlite3
root = r"c:\Users\xiaol\Desktop\小说\末日重生"
out = []
def check(label, ok):
    out.append(("OK " if ok else "MISSING ") + label)

need = [
    "00_CONTROL/ACTIVE_MANIFEST.md",
    "00_CONTROL/AUTHOR_LOCKS.md",
    "00_CONTROL/MASTER_EDITOR_DESIGN.md",
    "00_CONTROL/CHANGE_REQUESTS.md",
    "00_CONTROL/PATH_ALIASES.md",
    "02_REFERENCE_LIBRARY/README.md",
    "02_REFERENCE_LIBRARY/research_scenes.sqlite",
    "02_REFERENCE_LIBRARY/LIBRARY_SEARCH_EXAMPLES.md",
    "02_REFERENCE_LIBRARY/INDEXES/可检索场景目录.csv",
    "04_STORY_OUTLINE/MAINLINE_001_100_EDITOR_CANDIDATE.md",
    "08_QA/CONFLICT_AUDIT.md",
    "08_QA/BACKUP_VERIFY.md",
    "90_ARCHIVE/ARCHIVE_INDEX.md",
    "90_ARCHIVE/DO_NOT_EXECUTE.txt",
    "MIGRATION_LOG.csv",
    "90_ARCHIVE/legacy_v3/V3_CANON.md",
    "90_ARCHIVE/legacy_v3/V3_CHAPTERS_01_24.md",
    "90_ARCHIVE/mixed_review_20261115/末日房车_前100章审查稿_待审核.md",
    "90_ARCHIVE/legacy_locks/CH01_10_MASTER_LOCK.md",
    "90_ARCHIVE/legacy_world_bible/STATE_LEDGERS.md",
    "90_ARCHIVE/legacy_power_system/INSCRIPTION_SYSTEM.md",
    "90_ARCHIVE/demo_isolated/scenes.sqlite",
]
for rel in need:
    check(rel, os.path.isfile(os.path.join(root, rel.replace("/", os.sep))))

gone = [
    "04_OUTLINES/V3_CANON.md",
    "03_WORLD_BIBLE/STATE_LEDGERS.md",
    "05_POWER_SYSTEM_DESIGN/INSCRIPTION_SYSTEM.md",
]
for rel in gone:
    check("absent "+rel, not os.path.exists(os.path.join(root, rel.replace("/", os.sep))))

log = os.path.join(root, "MIGRATION_LOG.csv")
rows = list(csv.DictReader(open(log, encoding="utf-8")))
bad = [r for r in rows if not os.path.isfile(os.path.join(root, r["new_path"].replace("/", os.sep)))]
check(f"migration rows {len(rows)} dests exist", not bad)

db = os.path.join(root, "02_REFERENCE_LIBRARY", "research_scenes.sqlite")
con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
n = con.execute("select count(*) from scenes").fetchone()[0]
v = con.execute("select count(*) from scenes where evidence_status='VERIFIED'").fetchone()[0]
p = con.execute("select count(*) from scenes where evidence_status='PRIOR_NOTES'").fetchone()[0]
check(f"scenes {n} verified {v} prior {p}", n == 283 and v == 30 and p == 253)

text = open(os.path.join(root, "04_STORY_OUTLINE", "MAINLINE_001_100_EDITOR_CANDIDATE.md"), encoding="utf-8").read()
check("mainline has editor heading", "书的核心卖点" in text and "INCOMPLETE_CHAIN" in text)
check("mainline not prose chapter", "第1章\n" not in text)

backup = r"C:\Users\xiaol\Desktop\小说\_BACKUPS\末日重生_20261115_221151\SHA256_MANIFEST.csv"
brows = list(csv.DictReader(open(backup, encoding="utf-8")))
check(f"backup manifest {len(brows)}", len(brows) == 202 and all(r["status"] == "OK" for r in brows))

open(os.path.join(root, "09_WORKFLOW_TESTS", "_verify_out.txt"), "w", encoding="utf-8").write("\n".join(out))
print("\n".join(out))

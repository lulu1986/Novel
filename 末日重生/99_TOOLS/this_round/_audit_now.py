# -*- coding: utf-8 -*-
import os, sqlite3
root = r"c:\Users\xiaol\Desktop\小说\末日重生"
path = os.path.join(root, "01_REFERENCES", "全民公路求生：我的房车无限进化.txt")
raw = open(path, "rb").read()
text = raw.decode("utf-8-sig") if raw.startswith(b"\xef\xbb\xbf") else raw.decode("utf-8")
lines = text.splitlines()
out = []
for i in range(1678, 1720):
    s = lines[i - 1].strip()
    if s:
        out.append(f"{i}|{s[:180]}")
# also hear-through-door if near 7724
for i in range(7724, 7768):
    s = lines[i - 1].strip()
    if s:
        out.append(f"{i}|{s[:180]}")
open(os.path.join(root, "99_TOOLS", "this_round", "_extract_d.txt"), "w", encoding="utf-8").write("\n".join(out))

checks = []
def ok(p):
    return os.path.isfile(os.path.join(root, p.replace("/", os.sep)))
need = [
    "00_CONTROL/ACTIVE_MANIFEST.md",
    "00_CONTROL/AUTHOR_LOCKS.md",
    "00_CONTROL/MASTER_EDITOR_DESIGN.md",
    "02_REFERENCE_LIBRARY/README.md",
    "04_STORY_OUTLINE/MAINLINE_001_100_EDITOR_CANDIDATE.md",
    "08_QA/CONFLICT_AUDIT.md",
    "90_ARCHIVE/ARCHIVE_INDEX.md",
    "MIGRATION_LOG.csv",
    "01_REFERENCES/全球冰封：我打造了末日安全屋.txt",
    "90_ARCHIVE/legacy_v3/V3_CANON.md",
    "90_ARCHIVE/mixed_review_20261115/末日房车_前100章审查稿_待审核.md",
]
for p in need:
    checks.append(f"{'OK' if ok(p) else 'NO'} {p}")
backup = r"C:\Users\xiaol\Desktop\小说\_BACKUPS\末日重生_20261115_221151\SHA256_MANIFEST.csv"
checks.append("backup " + ("OK" if os.path.isfile(backup) else "NO"))
manu = os.path.join(root, "07_MANUSCRIPT")
checks.append("manuscript_files " + str(len(os.listdir(manu)) if os.path.isdir(manu) else "NO_DIR"))
db = os.path.join(root, "02_REFERENCE_LIBRARY", "research_scenes.sqlite")
con = sqlite3.connect("file:" + db.replace("\\", "/") + "?mode=ro", uri=True)
checks.append("scenes " + str(con.execute("select count(*) from scenes").fetchone()[0]))
checks.append("chapters " + str(con.execute("select count(*) from chapters").fetchone()[0]))
checks.append("verified " + str(con.execute("select count(*) from scenes where evidence_status='VERIFIED'").fetchone()[0]))
checks.append("prior " + str(con.execute("select count(*) from scenes where evidence_status='PRIOR_NOTES'").fetchone()[0]))
open(os.path.join(root, "99_TOOLS", "this_round", "_audit_now.txt"), "w", encoding="utf-8").write("\n".join(checks))
print("done")

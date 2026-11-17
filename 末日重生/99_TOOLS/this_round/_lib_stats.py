# -*- coding: utf-8 -*-
import hashlib
import os
import sqlite3

root = r"c:\Users\xiaol\Desktop\小说\末日重生"
db = os.path.join(root, "02_SCENE_DATABASE", "data", "research_scenes.sqlite")
demo = os.path.join(root, "02_SCENE_DATABASE", "data", "scenes.sqlite")
con = sqlite3.connect(db)
cur = con.cursor()
out = os.path.join(root, "09_WORKFLOW_TESTS", "_lib_stats_out.txt")
fh = open(out, "w", encoding="utf-8")
def p(s):
    fh.write(str(s) + "\n")
p("MASTER")
for row in cur.execute("SELECT type, name FROM sqlite_master ORDER BY 1, 2"):
    p(row)
print("---evidence---")
cols = [r[1] for r in cur.execute("PRAGMA table_info(scenes)")]
print("scene_cols", ",".join(cols))
if "evidence_status" in cols:
    for row in cur.execute("SELECT evidence_status, COUNT(*) FROM scenes GROUP BY 1"):
        print(row)
print("---books---")
for (name,) in cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name LIKE '%book%'"):
    print("booktable", name)
    print([r[1] for r in cur.execute(f"PRAGMA table_info({name})")])
    for row in cur.execute(f"SELECT * FROM {name}"):
        print(row)

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

ref = os.path.join(root, "01_REFERENCES")
print("---novels---")
for name in sorted(os.listdir(ref)):
    path = os.path.join(ref, name)
    if os.path.isfile(path):
        print(name, os.path.getsize(path), sha(path))
print("research_db", sha(db), os.path.getsize(db))
print("demo_db", sha(demo), os.path.getsize(demo))

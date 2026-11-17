# -*- coding: utf-8 -*-
import os, sqlite3, hashlib
root = r"c:\Users\xiaol\Desktop\小说\末日重生"
db = os.path.join(root, "02_SCENE_DATABASE", "data", "research_scenes.sqlite")
pack = os.path.join(root, "9CE6A588E8A6_B8E796BAE6A5B8E58280E5BEB9E986", "01_参考资料馆", "research_scenes.sqlite")
con = sqlite3.connect(db)
cur = con.cursor()
out = os.path.join(root, "09_WORKFLOW_TESTS", "_counts.txt")
lines = []
for name in ("books", "chapters", "scenes"):
    lines.append(f"{name} {cur.execute('SELECT COUNT(*) FROM '+name).fetchone()[0]}")
lines.append("chapters_by_book")
for row in cur.execute("SELECT book_id, COUNT(*) FROM chapters GROUP BY book_id"):
    lines.append(str(row))
lines.append("scenes_by_book")
for row in cur.execute("SELECT book_id, evidence_status, COUNT(*) FROM scenes GROUP BY 1, 2"):
    lines.append(str(row))

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()
lines.append("pack_db " + sha(pack) + " " + str(os.path.getsize(pack)))
lines.append("work_db " + sha(db))
open(out, "w", encoding="utf-8").write("\n".join(lines))
print("wrote", out)

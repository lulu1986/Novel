# -*- coding: utf-8 -*-
"""One-shot backup after dry-run. Copies listed files, then writes sha256 of source and copy."""
import csv
import hashlib
import os
import shutil

SRC = r"c:\Users\xiaol\Desktop\小说\末日重生"
PLAN = r"c:\Users\xiaol\Desktop\小说\_BACKUPS\DRY_RUN_20261115_221151.csv"
DEST = r"c:\Users\xiaol\Desktop\小说\_BACKUPS\末日重生_20261115_221151"
MANIFEST = os.path.join(DEST, "SHA256_MANIFEST.csv")

rows = []
with open(PLAN, encoding="utf-8", newline="") as f:
    for rec in csv.DictReader(f):
        rows.append(rec)

if os.path.exists(DEST):
    raise SystemExit("dest exists, stop")

copied = 0
mismatches = []
with open(os.path.join(os.path.dirname(DEST), "COPY_PROGRESS.txt"), "w", encoding="utf-8") as prog:
    prog.write(f"planned {len(rows)}\n")

os.makedirs(DEST, exist_ok=True)
out_rows = []
for rec in rows:
    rel = rec["relpath"]
    src = os.path.join(SRC, rel)
    dst = os.path.join(DEST, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)
    copied += 1

    def sha(path):
        h = hashlib.sha256()
        with open(path, "rb") as fh:
            for chunk in iter(lambda: fh.read(1024 * 1024), b""):
                h.update(chunk)
        return h.hexdigest()

    hs, hd = sha(src), sha(dst)
    ok = hs == hd and os.path.getsize(src) == os.path.getsize(dst)
    if not ok:
        mismatches.append(rel)
    out_rows.append([rel, os.path.getsize(src), hs, hd, "OK" if ok else "MISMATCH"])

with open(MANIFEST, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["relpath", "bytes", "sha256_source", "sha256_copy", "status"])
    w.writerows(out_rows)

print("copied", copied)
print("mismatches", len(mismatches))
print("dest", DEST)
print("manifest", MANIFEST)

# -*- coding: utf-8 -*-
import csv, hashlib, os, shutil
from datetime import datetime, timezone
root = r"c:\Users\xiaol\Desktop\小说\末日重生"
src_dir = os.path.join(root, "09_WORKFLOW_TESTS")
dst_dir = os.path.join(root, "99_TOOLS", "this_round")
names = [
    "_backup_once.py", "_lib_stats.py", "_lib_stats_out.txt", "_counts.py", "_counts.txt",
    "_hits.py", "_hits.txt", "_migrate_round.py", "_build_mainline.py", "_verify_round.py", "_verify_out.txt",
]
now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
log = os.path.join(root, "MIGRATION_LOG.csv")
extra = []
for name in names:
    src = os.path.join(src_dir, name)
    dst = os.path.join(dst_dir, name)
    if not os.path.isfile(src):
        continue
    h = hashlib.sha256(open(src, "rb").read()).hexdigest()
    shutil.move(src, dst)
    extra.append([now, "move", "09_WORKFLOW_TESTS/"+name, "99_TOOLS/this_round/"+name, "本轮一次性脚本离开测试目录", h])
with open(log, "a", encoding="utf-8", newline="") as f:
    csv.writer(f).writerows(extra)
print("moved", len(extra))

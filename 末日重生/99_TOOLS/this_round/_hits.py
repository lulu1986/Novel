# -*- coding: utf-8 -*-
import csv, os
p = r"c:\Users\xiaol\Desktop\小说\末日重生\9CE6A588E8A6_B8E796BAE6A5B8E58280E5BEB9E986\01_参考资料馆\可检索场景目录.csv"
keys = ["药剂", "基因", "背叛", "加入", "拦", "泄密", "怪物", "威胁"]
out = r"c:\Users\xiaol\Desktop\小说\末日重生\09_WORKFLOW_TESTS\_hits.txt"
lines = []
with open(p, encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        blob = " ".join(row.get(k, "") for k in ("function_tag", "function", "conflict", "reusable"))
        if any(k in blob for k in keys):
            lines.append("|".join([
                row["scene_id"], row["chapter_id"], row["evidence_status"],
                row["function_tag"][:40], row["function"][:40]
            ]))
open(out, "w", encoding="utf-8").write("\n".join(lines))
print(len(lines))

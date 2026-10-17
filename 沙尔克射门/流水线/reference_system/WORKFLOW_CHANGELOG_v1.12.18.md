# WORKFLOW_CHANGELOG_v1.12.18

v1.12.17 文件与日志不改。本文件只记 v1.12.18。

## v1.12.18｜容量替换停止规则｜2026-10-13

问题来源：

第33章按 v1.12.17 把 Entry／Meaning／体感补上后，仍追加第二次属性汇总、重复走两步、任意球焊进抢点、结尾再总结。THIN 变成 OVERFILLED。

新增：STOP REPLACEMENT（合法功能容量 100%～130% 且七层已在）。对齐 LEGAL FUNCTION CAPACITY 非 RAW。同一功能只承载一次。系统章反灌水。第33章目标约 1200～1500 字。>150% 默认 FAIL。

文件：`PATCH_CAPACITY_REPLACEMENT_STOP_RULE.md`；`MASTER_REFERENCE_WORKFLOW_v1.12.18.md`。不覆盖 v1.12.17。

已回写：`流水线/logs/指令_第31至33章_逐段.md` 第33章。

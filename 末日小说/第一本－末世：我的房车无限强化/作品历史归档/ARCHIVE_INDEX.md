# 归档索引

备份先于移动。备份目录里仍是移动前的项目树。现行项目里，下表的原路径不再放可执行正文。

恢复：把 `new_path` 的文件移回 `old_path`，然后改 `00_CONTROL/ACTIVE_MANIFEST.md`，避免两套入口同时有效。哈希见项目根目录 `MIGRATION_LOG.csv`。

| 原路径 | 归档路径 | 为何禁用 |
|---|---|---|
| `04_OUTLINES/V3_CANON.md` 及其他 `V3_*.md`、`CURRENT_DIRECTION.md` | `90_ARCHIVE/legacy_v3/` | 含击杀积分、旧职业和旧章段。第 1–10 章只作硬事实对照，第 11–24 章不执行。 |
| `04_OUTLINES/末日房车_前100章审查稿_待审核.md` | `90_ARCHIVE/mixed_review_20261115/` | 文首修订和后文作废表在同一份文件里。全文保留，不执行。 |
| `03_WORLD_BIBLE/` 下 6 个文件 | `90_ARCHIVE/legacy_world_bible/` | 旧世界观不自动进入新设定。 |
| `05_POWER_SYSTEM_DESIGN/` 下 12 个文件 | `90_ARCHIVE/legacy_power_system/` | 源质、铭刻、九阶等旧候选。 |
| `05_CHAPTER_PREP/CH01_10/CH01_10_MASTER_LOCK.md` | `90_ARCHIVE/legacy_locks/` | 与已确认的卖房、6 月 16 日 06:00、17,000 元冲突。 |

未移动、只加了隔离副本：

| 原路径 | 副本 | 为何留在原位 |
|---|---|---|
| `02_SCENE_DATABASE/data/research_scenes.sqlite` | `02_REFERENCE_LIBRARY/research_scenes.sqlite` | 脚本仍读原库。原库与副本已只读。 |
| `02_SCENE_DATABASE/data/scenes.sqlite` | `90_ARCHIVE/demo_isolated/scenes.sqlite` | 演示库留在原位会让旧脚本还能找到它；禁止把它并进研究库。 |
| `01_REFERENCES/`、`reference_db/`、`09_WORKFLOW_TESTS/`、`00_PROJECT_CONTROL/` | 无搬迁 | 原文、研究笔记和工具保留。补丁脚本禁止运行。 |

# 路径别名

脚本和数据库仍指向旧路径的，旧路径保留。故事现行入口已换，不把旧目录改名后当成新权威。

| 旧路径 | 现在 |
|---|---|
| `01_REFERENCES/` | 原位保留。八个 txt 的 SHA-256 与 `reference_db/BOOK_REGISTRY.md` 一致。 |
| `02_SCENE_DATABASE/data/research_scenes.sqlite` | 原位保留，已设只读。副本在 `02_REFERENCE_LIBRARY/research_scenes.sqlite`，哈希相同。 |
| `02_SCENE_DATABASE/data/scenes.sqlite` | 原位保留。隔离副本在 `90_ARCHIVE/demo_isolated/scenes.sqlite`。禁止合并。 |
| `reference_db/` | 原位保留，含 `CHAPTER_MAP.csv`、`SCENE_DATABASE.jsonl`、`REFERENCE_READING_CHAINS.md`。`patch_scenes*.py` 禁止运行。 |
| `00_PROJECT_CONTROL/` | 原位保留，旧闸门停用。 |
| `04_OUTLINES/V3_*.md`、`CURRENT_DIRECTION.md` | `90_ARCHIVE/legacy_v3/` |
| `04_OUTLINES/末日房车_前100章审查稿_待审核.md` | 原路径只留跳转。全文在 `90_ARCHIVE/mixed_review_20261115/`。 |
| `03_WORLD_BIBLE/*` | `90_ARCHIVE/legacy_world_bible/`。原目录只留说明。 |
| `05_POWER_SYSTEM_DESIGN/*` | `90_ARCHIVE/legacy_power_system/`。原目录只留说明。 |
| `05_CHAPTER_PREP/CH01_10/CH01_10_MASTER_LOCK.md` | `90_ARCHIVE/legacy_locks/` |
| `05_CHAPTER_PREP/CH01_10/` 其余备料 | 原位。历史备料，不是现行章表。 |
| `09_WORKFLOW_TESTS/` | 原位。精读、节奏、研究笔记保留。 |
| `06_CHAPTER_PREP/` | 本项目没有这个目录。章备料仍是 `05_CHAPTER_PREP/`。 |
| `07_MANUSCRIPT/` | 空目录保留。 |

恢复某一份归档：按 `MIGRATION_LOG.csv` 的 `old_path` 把文件移回，并先改 `ACTIVE_MANIFEST.md`。不要只把文件拷回旧目录却仍让两套入口同时有效。

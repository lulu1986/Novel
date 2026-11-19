# 路径别名

脚本和数据库仍指向旧路径的，旧路径保留。故事现行入口已换，不把旧目录改名后当成新权威。

| 旧路径 | 现在 |
|---|---|
| `01_REFERENCES/` | 原位保留。八个 txt 的 SHA-256 与 `reference_db/BOOK_REGISTRY.md` 一致。 |
| `02_SCENE_DATABASE/data/research_scenes.sqlite` | 与资料馆副本校验和相同，已移到 `90_ARCHIVE/duplicate_db_20261117/research_scenes.sqlite`。唯一活跃库是 `02_REFERENCE_LIBRARY/research_scenes.sqlite` |
| `02_SCENE_DATABASE/data/scenes.sqlite` | 演示库，仍给 `scene_db.py` 用。隔离副本在 `90_ARCHIVE/demo_isolated/scenes.sqlite`，哈希相同，禁止并进研究库 |
| `reference_db/` | 保留 `SCENE_DATABASE.jsonl`、`CHAPTER_MAP.csv`、`BOOK_REGISTRY.md`。`patch_scenes*.py`、`build_scene_cards.py`、`build_chapter_map.py` 一运行就退出 |
| `00_PROJECT_CONTROL/` | 原位保留，三个写作脚本已硬阻断。先读 `RETIRED.md` |
| `05_CHAPTER_PREP/CH01_10/` | `90_ARCHIVE/legacy_chapter_prep_CH01_10/`。原目录只留说明 |
| `9CE6A588E8A6_B8E796BAE6A5B8E58280E5BEB9E986/` | `90_ARCHIVE/takeover_pack_20261115/` |
| `99_TOOLS/this_round/` | `90_ARCHIVE/retired_tools_this_round/` |
| `04_OUTLINES/V3_*.md`、`CURRENT_DIRECTION.md` | `90_ARCHIVE/legacy_v3/` |
| `04_OUTLINES/末日房车_前100章审查稿_待审核.md` | 原路径只留跳转。全文在 `90_ARCHIVE/mixed_review_20261115/`。 |
| `03_WORLD_BIBLE/*` | `90_ARCHIVE/legacy_world_bible/`。原目录只有 `README.md`。 |
| `05_POWER_SYSTEM_DESIGN/*` | `90_ARCHIVE/legacy_power_system/`。原目录只留说明。 |
| `05_CHAPTER_PREP/CH01_10/CH01_10_MASTER_LOCK.md` | 仍有一份更早副本在 `90_ARCHIVE/legacy_locks/`。整目录现已归档，见上一行 |
| `09_WORKFLOW_TESTS/` | 原位。精读、节奏、研究笔记保留。 |
| `06_CHAPTER_PREP/` | 本项目没有这个目录。旧备料在 `90_ARCHIVE/legacy_chapter_prep_CH01_10/` |
| `07_MANUSCRIPT/` | 空目录保留。 |

恢复某一份归档：按 `MIGRATION_LOG.csv` 的 `old_path` 把文件移回，并先改 `ACTIVE_MANIFEST.md`。不要只把文件拷回旧目录却仍让两套入口同时有效。

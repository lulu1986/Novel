# 跨小说参考资料馆

供《末日房车》和以后的书检索原著功能。本书的人物、日期和库存写在 `03_STORY_BIBLE/` 与 `04_STORY_OUTLINE/`，不写进这些通用卡。

## 本轮核对

| 项目 | 结果 |
|---|---|
| 研究库 | `research_scenes.sqlite`，唯一活跃副本。SHA-256 `c7f4157de9f2d900e5382425afcaf01a7db0149dfa5db38e541933924b366b6d`。场景库和接管包里的同名文件校验和相同，已移出活跃路径 |
| 场景卡 jsonl | 只保留 `reference_db/SCENE_DATABASE.jsonl`。资料馆里的副本已归档 |
| 书 | 7。R01–R07。R08 有原文和 `01_REFERENCES/REFERENCE_REGISTRY.md`，没有进这张 books 表。 |
| 章节索引 | 7680。R01 3196，R02 1625，R03 249，R04 968，R05 642，R06 785，R07 215。 |
| 场景卡 | 283。`VERIFIED` 30，`PRIOR_NOTES` 253。按书：R01 3/46，R02 2/45，R03 2/36，R04 7/34，R05 6/45，R06 2/47，R07 8/0（斜线前是 VERIFIED）。 |
| 演示库 | `scenes.sqlite` 4 条。已隔离，未合并。 |
| 原文哈希 | 八个 txt 与 `reference_db/BOOK_REGISTRY.md` 登记值一致。旧行号没有因哈希不符而作废。 |
| 本轮升格 | 0。30 条旧 `VERIFIED` 记为 `VERIFIED_OLD_BATCH`，本轮没有重开原文，不能写成 `VERIFIED_THIS_ROUND`。 |

## 目录

| 路径 | 内容 |
|---|---|
| `SCHEMA_场景图书馆规范.md` | 字段和证据状态 |
| `BOOK_REGISTRY.md` | 接管包统一书目副本。登记哈希仍以 `reference_db/BOOK_REGISTRY.md` 为准，两处哈希本轮一致。 |
| `research_scenes.sqlite` | 唯一研究库。查询用这一份 |
| `INDEXES/可检索场景目录.csv` | 283 张卡的检索表 |
| `INDEXES/剧情功能检索索引.md` | 功能入口 |
| `SCENE_CARDS/README.md` | 指向 `reference_db/SCENE_DATABASE.jsonl`。本目录不再放第二份 jsonl |
| `EVENT_CHAINS/CHAIN_INDEX.md` | 五条公路链的书名、章号、事件、因果和适用题材 |
| `EVENT_CHAINS/CHAIN-R04-001.json` 至 `005.json` | 2026-11-15 已读范围的正式链卡。002 的生产来源不能迁到无掉落世界 |
| `EVENT_CHAINS/TEMPLATE_事件链.json` | 空模板 |
| `EVENT_CHAINS/CHAIN_STATUS.md` | 哪几条未关闭 |
| `NARRATIVE/TECHNIQUE_INDEX.md` | 已打开章节的写法、爽点和适用题材。不含某一本书的人物 |
| `PATTERNS/PATTERN_INDEX.md` | 抽象机制，不含原著句子 |
| `PACING/README.md` | 指向未移动的节奏笔记 |
| `VERIFY_LOG/HASH_CHECK_20261115.md` | 原文与库哈希 |
| `LIBRARY_SEARCH_EXAMPLES.md` | 检索示例 |

检索顺序：功能 → 场景卡 → 事件链 → 回查原文。卡上的 `PRIOR_NOTES` 只证明笔记里有这条记录。`reference_db/CHAPTER_MAP.csv` 的行号可以用来打开原文，不能代替重读。

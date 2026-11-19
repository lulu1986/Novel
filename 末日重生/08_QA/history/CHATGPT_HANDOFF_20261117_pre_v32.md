失效标记（2026-11-18，RV-SPACE-V11）：本文件是归档。其中作为本书设定的 10、100、1000 立方米空间阶梯已经停用。现行容量是一阶 100、二阶 1000、三阶 10000 立方米，见 00_CONTROL/AUTHOR_LOCKS.md。下面的原文保留，不能写进现行剧情。

《末日房车》技术精简 V3.1

日期：2026-11-17。没有写正文，没有改剧情，没有重做总纲，没有新写作卡，没有重读原著。

备份：`C:\Users\xiaol\Desktop\_backup_末日重生_20261117_pre_v31`。当时 293 个文件、82,831,208 字节，作者锁校验和一致。Git 仍在父目录，分支 `高武杂灵根`，本轮没有提交。

## 1. 旧工作流

已经不能再当自动写作入口。

`begin_official_chapter.py`、`check_official_ledger.py`、`check_chapter_batch.py` 用 Python 3.11 运行，退出码都是 1，输出停用说明。`07_MANUSCRIPT/` 仍是 0 个文件。`06_FINAL_EXECUTION/` 仍只有两份模板，模板已改成不得开写。

`05_CHAPTER_PREP/CH01_10/` 已整目录归档。`03_WORLD_BIBLE/STATE_LEDGERS.md` 本来就不在现行目录，只在 `90_ARCHIVE/legacy_world_bible/`。

`00_PROJECT_CONTROL/` 还留着旧规格，开头已标明停用。规格后文仍描述旧闸门，但脚本先退出，创建不了章节。

## 2. 作者锁

`00_CONTROL/AUTHOR_LOCKS.md` 现在只分「当前有效」和「尚未批准」。

当前有效仍是原来已经批准的事实：19 岁、临江、汽修、前世见过杀人抢夺背叛、两个日期、单槽、1 克 1 小时、金够可以清零、房车一阶 432 小时、滤水杯 1 小时、成交价 300 万、100 万借款、灾前囤货、旧柜做成空间柜、柜内物资不增车重、10 / 100 / 1000 立方米对应 30 / 60 / 120 天、发言人和探路人不是同一个人。没有新加完成章号。

旧版 18 万、60 克、200 克、17,000 元和旧日程不在现行锁里。全文在 `90_ARCHIVE/author_locks_history/AUTHOR_LOCKS_20261117_before_slim.md`，其中仍有「180,000」和「第 10 章旧账」。

## 3. 参考库

三份 `research_scenes.sqlite` 校验和都是 `c7f4157de9f2…`。唯一活跃文件是 `02_REFERENCE_LIBRARY/research_scenes.sqlite`。另外两份在归档。

查询结果：books 7，chapters 7680，scenes 283。事件链 `CHAIN-R04-001` 仍在。八部原著 txt 仍在。

`SCENE_DATABASE.jsonl` 两份校验和相同。只留 `reference_db/SCENE_DATABASE.jsonl`。场景目录和功能索引的重复件随接管包归档，资料馆里的那份不动。

`scenes.sqlite` 与研究库不是同一份。演示库和 `90_ARCHIVE/demo_isolated/` 的副本哈希相同，仍分开，没有合并。

`import_research.py` 不加 `--rebuild` 就退出，不会覆盖研究库。

## 4. 黄金候选

正式黄金余额是 0。两套都不是默认方案，也都还没获得：

- GOLD-CAND-A：800 + 680 + 1,400 = 2,880。出处是 `08_QA/history/CHATGPT_HANDOFF_20261117_V2_1_pre_space_weight.md`。
- GOLD-CAND-B：800 + 1,000 + 1,100 = 2,900。出处是 `08_QA/history/CHATGPT_HANDOFF_20261117_pre_file_audit.md`。

同文里的后续 600 克也不并入任何一套。没有按 2,880 克反推库存。WARNING-V21-GOLD 仍开着。

## 5. 归档，没有永久删除

- `90_ARCHIVE/author_locks_history/AUTHOR_LOCKS_20261117_before_slim.md`
- `90_ARCHIVE/legacy_chapter_prep_CH01_10/`
- `90_ARCHIVE/takeover_pack_20261115/`（原项目根目录下那份接管包）
- `90_ARCHIVE/retired_tools_this_round/`（原 `99_TOOLS/this_round/`）
- `90_ARCHIVE/duplicate_db_20261117/research_scenes.sqlite`
- `90_ARCHIVE/duplicate_db_20261117/SCENE_DATABASE.jsonl`

`reference_db/` 里会覆盖场景卡的脚本已加退出。原文件还在，只是不能直接跑。

## 6. 仍然保留

- 八部原著、事件链、`CHAPTER_MAP.csv`、场景卡 jsonl、演示库及其隔离副本。
- `09_WORKFLOW_TESTS/`。里面有精读和测试记录，不是空缓存。
- CH001–CH010。旧事件还在，状态仍是 BLOCKED。
- `00_PROJECT_CONTROL/` 的旧规格。脚本已阻断，文字留着避免丢掉当时的闸门说明。

## 7. 测试

- 三个旧写作脚本退出码 1，正文文件数仍是 0。
- `patch_scenes.py` 退出码 1。
- `import_research.py` 不加参数退出码 1。
- 研究库 7 本书、7680 章、283 条场景。三份 sqlite 校验和一致。
- 作者锁能读到「当前有效」，读不到「180,000」。归档全文能读到。

## 8. 没有安全清掉的问题

- 灾后黄金仍是两套未批准候选。要由 ChatGPT 重做第 21–40 章，不能在这里选一套。
- 按揭、净到账、药剂、柜门、房车一阶之后的时长，仍未批。
- 旧规格的后文还写着旧入口。靠脚本退出挡住，没有逐篇改写那些历史说明。
- 演示库有两份相同文件，用途不同，所以都留着。

## 9. 可以交给 ChatGPT

可以。下一步由 ChatGPT 设计第 1–20 章正式剧情。标成 APPROVED 之前，不写写作卡，不写正文。这轮之后不再主动重组目录，除非出现挡住写作的技术故障。

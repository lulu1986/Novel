失效标记（2026-11-18，RV-SPACE-V11）：本文件是归档。其中作为本书设定的 10、100、1000 立方米空间阶梯已经停用。现行容量是一阶 100、二阶 1000、三阶 10000 立方米，见 00_CONTROL/AUTHOR_LOCKS.md。下面的原文保留，不能写进现行剧情。

《末日房车》职责重构与项目瘦身

日期：2026-11-17。本轮只改协作方式和重复文件。没有改第 1–20 章剧情，没有改作者锁，没有改第 21–100 章事件。

## A. 数量

清理前：379 个文件，77,343,609 字节。
清理后：292 个文件，77,229,084 字节。
少了 87 个文件，约 112 KB。体积几乎都在八部原著里，原著没有动。

## B. 删除

1. `04_STORY_OUTLINE/WRITING_CARDS/CH011.md` 至 `CH100.md`，共 90 个。原因：九个单元各十张，去掉章号后校验和相同，卡内写明没有批准的章级事件。九段独立文字已写入 `UNIT_TEMPLATES_BLOCKED.md`，并标 BLOCKED。
2. `.cursor/rules/reference-fusion.mdc`
3. `.cursor/rules/traceable-reference.mdc`
4. `.cursor/rules/chatgpt-warning-fix.mdc`

后三条已并入 `cursor-execution.mdc` 和 `reference-ledger-warning.mdc`。作者锁优先、旧账隔离、原著核验、黄金与时间账、连续性、相似度、WARNING 四级，都还在。变掉的是：Cursor 不再自己设计主线。

删除前备份已核对：`C:\Users\xiaol\Desktop\_backup_末日重生_20261117_pre_slim`，379 个文件，字节数相同。其中 `CH011.md` 仍在，1,498 字节。作者锁校验和与备份一致。最大的一部原著校验和也一致。Git 在父目录 `C:\Users\xiaol\Desktop\小说`，分支 `高武杂灵根`，清理前的提交是 `eef1380`，当时这 379 个文件都已跟踪。本轮清理没有提交。

## C. 保留

- 八部原著、`02_REFERENCE_LIBRARY/`、事件链 `CHAIN-R04-001` 至 `005`。
- 作者锁、账本、批准历史、`90_ARCHIVE/`、全部历史交接。
- CH001–CH010。它们有旧版锁定事件，不是空模板，所以留在原处，状态改为 BLOCKED。
- `07_MANUSCRIPT/` 仍是空目录。
- 跳转文件：`04_OUTLINES/`、`03_STORY_BIBLE/README.md`、`05_POWER_SYSTEM_DESIGN/README.md`。`03_WORLD_BIBLE/` 原来是空的，按路径别名补回一页说明，指向 `90_ARCHIVE/legacy_world_bible/`。

## D. 唯一入口

`00_CONTROL/ACTIVE_MANIFEST.md`

没有新建第二份现状文件。

## E. 已生效的执行协议

作者决定方向。ChatGPT 设计剧情、审核、写正文。Cursor 检索、核账、把已经批准的内容写入指定文件。

提交时带这些字段：`DESIGN_ID`、`STATUS`、`SCOPE`、`LOCKED_FACTS`、`EVENTS`、`RESOURCE_CHANGES`、`REFERENCE_REQUIREMENTS`、`FILES_TO_UPDATE`、`OPEN_ISSUES`。

- `APPROVED`：可改正式总纲、写作卡、正式账和索引。
- `CANDIDATE`：只存候选。不进作者锁、正式余额、有效写作卡。
- `REFERENCE_REQUEST`：只检索，不设计替代情节。
- `VALIDATION_REQUEST`：只报告冲突，不改剧情。

同一份材料里状态不同，就分开执行。设计违反硬性设定时，指出文件、规则和冲突，给出计算或已读事实，不另写剧情。只有作者明确要求时，Cursor 才提创意方案。

全文在 `00_CONTROL/CURSOR_EXECUTION_PROTOCOL.md`。WARNING 仍按 `00_CONTROL/WARNING_FIX_PROTOCOL.md`，四级不变：RESOLVED、PARTIAL、NOT_FOUND、DESIGN_DECISION_REQUIRED。

## F. 第 1–20 章状态

设计方向已经确定，逐章事件和候选金额没有批准。

方向是：第 1 章前世死亡解释为什么要强化房车；第 2–4 章算清黄金并处理 300 万卖房；第 5–6 章用 432 克清零房车一阶，并让旧车门的缺陷当场解决；第 7–9 章旧柜到 10 立方米，再到 100 立方米；第 10 章 100 万借款和高利贷陷阱；第 11–12 章灾前采购；第 13 章 2027-06-20 12:00 灾变；第 14–19 章一次有胜负的冲突；第 20 章接到灾前已经见过的金店。

上一份逐章候选没有改，也没有升为正式。它在 `08_QA/history/CHATGPT_HANDOFF_20261117_pre_slim_v3.md`。完整 V2.1 仍在 `08_QA/history/CHATGPT_HANDOFF_20261117_pre_file_audit.md`。收到标成 APPROVED 的逐章方案之前，不重写写作卡。

## G. 检查

- 作者锁能读，「已批准原则」和「空间柜重量」都在。
- `01_REFERENCES/` 有 8 个 txt，合计 62,220,773 字节。抽查的最大一本与备份校验和一致。
- `CHAIN_INDEX.md` 仍有 `CHAIN-R04-001`。
- 账本仍把正式余额和候选分开。成交价 3,000,000 元不是现金，借款未到账余额为 0。
- 现行规则只剩两份，旧规则文件已不在 `.cursor/rules/`。历史交接里提到的旧文件名是当时的记录，没有改那些历史文件。
- 没有脚本引用被删的 CH011–CH100。
- 正文目录存在，里面没有正文。

## H. 未能安全删除

这些还有独立内容，或路径别名要求两份都留，本轮保留：

- CH001–CH010。
- `00_PROJECT_CONTROL/` 的旧闸门和脚本。
- `05_CHAPTER_PREP/CH01_10/` 的旧备料。
- `09_WORKFLOW_TESTS/` 的精读、章节索引和研究笔记。
- `reference_db/`，含场景库和禁止再运行的补丁脚本。
- `02_SCENE_DATABASE/` 与参考库里那份校验和相同的 `research_scenes.sqlite`。别名要求原件和副本都留。
- 目录名是 `9CE6A588E8A6_B8E796BAE6A5B8E58280E5BEB9E986` 的接管包。里面是旧研究摘录和一份未批准骨架，说明自己不等于现行设定。
- `90_ARCHIVE/` 和 `08_QA/history/`。没有把它们判成互相重复的副本。

账目没有变化。本轮没有新的原著阅读，也没有新开或关闭 WARNING。

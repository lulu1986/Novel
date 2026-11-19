《末日房车》写作指令总控

日期：2026-11-17。没有改作者锁、总纲、黄金账和正文。没有把第 1–3 章标成 APPROVED。没有运行已停用的旧脚本。

## 1. 原来有没有

没有同等功能。

旧的 `begin_official_chapter.py` 会创建正式章节文件，2026-11-17 已硬阻断。它不区分获批剧情和候选，不能复用。

已有的 `CURSOR_EXECUTION_PROTOCOL.md` 只处理 ChatGPT 交来的设计，不会在作者说「生成接下来 N 章」时自己定位章节。

## 2. 已有、这次用上的文件

- `00_CONTROL/ACTIVE_MANIFEST.md`
- `00_CONTROL/AUTHOR_LOCKS.md`
- `00_CONTROL/CURSOR_EXECUTION_PROTOCOL.md`
- `.cursor/rules/cursor-execution.mdc`
- `04_STORY_OUTLINE/WRITING_CARDS/STATUS.md`
- `05_LEDGER/RESOURCE_LEDGER.md`
- `02_REFERENCE_LIBRARY/`
- `07_MANUSCRIPT/`
- `08_QA/CHATGPT_HANDOFF.md`

## 3. 原来缺的

自动判断下一章、按 N 章截断、区分四种章节状态、缺获批剧情时停止、把写作包交给 ChatGPT。这些原来都没有。

## 4. 唯一入口

`00_CONTROL/CHAPTER_COMMAND.md`

口令：

- 生成接下来3章的写作指令
- 生成接下来6章的写作指令
- 生成第21—25章的写作指令

## 5. 改过的文件

- 新建 `00_CONTROL/CHAPTER_COMMAND.md`
- `00_CONTROL/ACTIVE_MANIFEST.md` 增加这一行入口
- `.cursor/rules/cursor-execution.mdc` 增加口令指向
- 本交接

## 6. 和现有规则

不冲突。候选仍然不能改标成 APPROVED。旧脚本仍然不能运行。没有获批剧情时不补事件。

## 7. 第 1–3 章测试

`07_MANUSCRIPT/` 没有文件。已验收正文是 0。按规则，下一批应从第 1 章开始，范围是第 1–3 章。

第 1–3 章目前是写作方向，不是 APPROVED 剧情，也没有新写作卡。CH001–CH003 是旧版，状态 BLOCKED。

因此本批不能发正式写作指令。

批次：BATCH-20261117-01。范围第 1–3 章。设定版本是当天作者锁。参考沿用 V3.3 已读片段，本测试没有再开原著。能不能正式写：否。

## 8. 测试里的缺口

- 受影响章节：第 1–3 章。
- 缺什么：获批的逐章事件。前世死法、「多年」是否定稿、卖房写在哪一天，都还在「尚未批准」。
- 已有依据：作者锁里的重生日期、滤水杯、432 小时、无贷款房产 300 万全款。V3.3 交接只有方向。
- 为什么不能写：正式指令要求每章已批准的起因、行动、反转和结果。用候选或旧卡填充会把未批情节写成正文。
- 要 ChatGPT 做的：把第 1–3 章标成 APPROVED 的逐章事件交回。批准前，作者再说同一句口令，仍然更新这一批，不会跳到第 4 章。

## 9. 以后怎么说

生成接下来3章的写作指令。

正文验收通过后，再说同一句，才会从下一未写章开始。

# 模板｜最终执行区

**这不是章节。禁止当作某一章的写作指令。正式文件必须换成已通过审计的内容。**

正式 `chapter_` 文件只能由 `00_PROJECT_CONTROL/begin_official_chapter.py` 创建。该脚本先调用 `check_chapter_batch.py`，再调用 `check_official_ledger.py`。批次不是 READY_TO_WRITE，或正式账不通过时，不得把本模板改名成正式章节，也不得用隔离测试的人物、城市或车况填空。

正式文件名：`chapter_XXXX_FINAL_EXECUTION.md`

只写第 X 章正文。从 PART B 开始执行。不输出审计，不写下一章。

==================================================
PART B
==================================================

## Chapter

章号：未指定  
标题：未指定  
CAPACITY：未指定  
EXPECTED NATURAL RANGE：未指定  
这是预测，不是最低字数。

## Starting State

未填写。只能来自已经确认的状态账。

## Hard Facts

未填写。

## Forbidden

未填写。其余未授权事件默认不存在。

## Authorized Scene Sequence

未填写。

## Reference Mapping

正式章节不得引用 DEMO，不得引用 Registry 中的 MISSING。

## Scene Execution Units

未填写。填写时写清谁在哪里、谁先动、对方如何反应、转折、结果、节奏和停止点。编号不是句子顺序。

## Authorial Freedom

事实和结果锁死。语序和 FRAME 对白的说法放开。有自然旧稿时只改列出的事实点。

## Ending State

未填写。要写具体位置和具体钩子。

## Output Rules

只输出这一章正文。写作前，规划文件里的 `ENV_SENSE` 必须已经由 `check_chapter_batch.py` 检查。正文完成后，对同一章再运行一次该脚本。没有独立审稿结果时不得把环境或常识标成通过。`CONTEXT_MISMATCH` 和 `LOGIC_BLOCK` 不得进入正式正文。

## Reference 附件

未附上时列出书、章、偏移。没有附件就不要求模型回忆原文。

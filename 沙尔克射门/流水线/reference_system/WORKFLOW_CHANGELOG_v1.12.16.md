# WORKFLOW_CHANGELOG_v1.12.16

v1.12.15 文件与日志不改。本文件只记 v1.12.16。

## v1.12.16｜句长与信息密度对齐｜2026-10-13

问题来源：

第31–32章指令把 Process／HIGH 链写成一行一拍后，正文把 Skeleton 翻成连续 5～10 字短句、一句一段。内容全，阅读像清单。v1.12.7 管段数不要翻倍；本补丁管句不要拆碎。v1.12.14「独立成拍」澄清为关系在场，不是一句一段。

新增：普通句 18～40 字、句内 2～4 信息点、动作链合句、连续三句低于 10 字检查、段落 2～4 句、Reference Sentence Density Match。禁止电报式正文。

文件：`PATCH_SENTENCE_DENSITY_ALIGNMENT.md`；`MASTER_REFERENCE_WORKFLOW_v1.12.16.md`。不覆盖 v1.12.15。

已回写：`流水线/logs/指令_第31至33章_逐段.md`。

# WORKFLOW_CHANGELOG_v1.12.1

v1.12 文件与 v1.12 日志不改。本文件只记 v1.12.1。

## v1.12.1｜2026-10-12

问题来源：

`一编号一段` 与 `最终执行区编号过粗` 冲突。正文模型不能再拆段，参考文网文短拍被压平。第20章「人都还小／太早说太多／外面写乱」就是一条塞三拍。

新增：

1. Paragraph Granularity：一个编号 = 一个自然阅读拍。
2. 两套及以上独立阅读功能必须拆编号。
3. Short Beat Preservation；重复推进不得压缩。
4. 信息块与情绪块不混段。
5. Paragraph Function Tag（隐式）。
6. 对白方案 A／B。参考文对白单独成段时优先 B。
7. Granularity Gate。风险 HIGH 不得输出最终执行区。
8. 与 Interaction Beat 分工：Beat 管戏，Granularity 管落段。
9. `PATCH_FINAL_EXECUTION_GRANULARITY.md`；母规则副本 `MASTER_REFERENCE_WORKFLOW_v1.12.1.md`。不覆盖 v1.12。

不改：剧情、Scene、Interaction Beat、「一编号一段」硬规则。

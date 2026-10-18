# PATCH_SOURCE_PAYLOAD_RETENTION

版本：MASTER v1.13.9
状态：已并入 `MASTER_TABLES_v1.13.0.md` 的 A29 与 §7.13。冲突时以母表为准。

覆盖率只说明留下来的 Target 有没有参考。重量保留说明原参考场还剩多少可读的东西。

删拍时拆开：

- 事实：人名、出场、食谱、进步评价、具体台词
- 功能：场边回声、互动、态度、节奏停顿、人物关系

事实冲突可以删。功能仍合法时：改事实留下功能，或搜辅源。找不到替代才整拍放弃，并写进审计。

覆盖高、互动／反应／人物／节奏被掏空：`SOURCE_PAYLOAD_RETENTION_LOW`。

连续删合法功能且未搜替代：`FUNCTION_LOSS_AFTER_DELETION`。

只靠缩小分母得到高覆盖：`SHRUNK_DENOMINATOR_COVERAGE_RISK`。

不得用正文模型补主体。短过渡章允许更薄，但要写明。

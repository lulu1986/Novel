# PATCH_REFERENCE_COVERAGE_AND_USAGE_LEDGER

版本：MASTER v1.13.6
状态：已并入 `MASTER_TABLES_v1.13.0.md` 的 A26 与 §7.10。冲突时以母表为准。

原则：REFERENCE HEAVY + WORDING ORIGINAL。主体怎么发生，来自参考。句子原创。不逐句仿写。

## 三个词

- Reference Match：找到了功能相近的场。只说明有参考。
- Reference Coverage：过程、互动、反应、节奏、容量里，有多少由参考提供。按 Beat 和 Payload 算，不按句子、不按文字相似度。
- Reference Origin：只允许 REF-DIRECT、REF-ADAPT、REF-COMBINE、USER-FACT、BRIDGE。

USER-FACT 可以极短且没有参考。扩成一场主体，仍要有参考过程。BRIDGE 只做捡球、走动、坐下、进出门、拿水、拿包。不新增剧情、人物、判断、足球信息、训练、关系、心理、笑点、争执、反馈或长期设定。BRIDGE 不计入覆盖。

## Stage 1

每个主体 Scene 写 SOURCE BUNDLE：PRIMARY（书、章、Span、过程、Payload、节奏），SECONDARY 或 NONE，SUPPORT 只补局部。比较八项负载：动作、互动、信息、反应、人物、时长、环境、节奏。目标明显大于来源时，不得进 Stage 2。只能补辅源、缩短、降字数、删场，或用户允许后重分章。主源偏薄时，至少比较 3 个候选块后再定 PRIMARY。

## Stage 2

每个有效 Beat 标来源。核心比赛、核心训练、核心对谈、核心生活互动、关键反应、场边反馈、重要心理、关系变化、关键笑点、重要信息，不能无来源。覆盖门槛：核心比赛／训练 ≥80%，重要场外 ≥75%，普通生活 ≥70%，纯过渡 ≥50%。主体 Unit 没有 PRIMARY，标 REFERENCE_SOURCE_MISSING，不得 PASS。例外是几十字的用户硬事实。

Audit View 在 Stage 3 前写出 PLANNED Reference Usage Ledger 和 Chapter Reference Summary。不进正文模型。一个 Unit 要拼 4–5 场才成立，标 REFERENCE_FRAGMENTATION_RISK。目标字数大于合法容量，标 TARGET_VOLUME_REFERENCE_MISMATCH，降字数。

## Stage 3–5

Stage 3 给每个主体 Unit 一段 SOURCE BOUNDARY：必须写的过程，允许的短连接，不能新增的内容。没有来源就不得扩展。

Stage 4 查 §7.10 的十二项，任一失败不得 PASS。

Stage 5 查擅自扩展（REFERENCE_DRIFT_FAIL）和选定过程有没有真进正文（REFERENCE_REALIZATION_UNDERFILL）。通过后 Ledger 改为 ACTUAL。

训练章找连续训练块，不拿一次触球当整场。场外事件只有三步时，容量就保持这么小。

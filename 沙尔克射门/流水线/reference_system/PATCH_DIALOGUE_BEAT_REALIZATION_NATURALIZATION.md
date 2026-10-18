# PATCH_DIALOGUE_BEAT_REALIZATION_NATURALIZATION

版本：v1.13.1  
名称：Dialogue Beat Realization Naturalization｜互动拍自然落地  
地位：已并入 `MASTER_TABLES_v1.13.0.md`（A17–A19、§5.1–5.4、§7.3、§7.5）。本文件是来由与示例；规则冲突以母表为准。

## 问题

上游每个 Beat 被 Stage 3 逐项翻成一句对白，正文模型又逐句执行，出现：

「就看？」「就看。」「现在没有别的安排。」  
「照常？」「照常。」「该怎么用就怎么用。」

句子本身不一定错，但构成 `DIALOGUE_BEAT_LITERALIZATION`：Dialogue Beat 被机械逐拍显性化，人物像在执行流程，不像自然说话。

## 原则

- Interaction Beat 是结构单位，不是台词单位。
- 一个 Beat 可以由对白、动作、停顿、上一句的含义、默认共识共同完成。
- Beat Coverage ≠ Dialogue Line Coverage。
- 保 Beat，不保台词数量。

## 改了什么

| 位置 | 内容 |
|---|---|
| Stage 2 | 新增 BEAT REALIZATION PLAN：每个 Dialogue Beat 标 SPOKEN／EMBEDDED／ACTION／IMPLICIT／SILENT_RESPONSE；进入 Stage 3 前做 Beat Compression |
| Stage 3 | 只按 Stage 2 的 Realization 计划序列化；不得自己删 Beat；输出前跑 DIALOGUE REDUNDANCY CHECK（QUESTION-ECHO／NEGATION STACK／EXPLANATION STACK／INFORMATION MIRROR／BEAT RECITATION），任一 HIGH 不得 PASS |
| FRAME | 只写核心意思＋语气，不写逐项信息清单 |
| Stage 4 | 新增 BEAT_REALIZATION_PLAN、DIALOGUE_REDUNDANCY 检查；FAIL 标签 `DIALOGUE_BEAT_LITERALIZATION_FAIL`、`INFORMATION_MIRROR_FAIL`（计划层） |
| Stage 5 | 新增 DIALOGUE_REALIZATION_QA；保留 `DIALOGUE_OVEREXPLICIT_FAIL`、`INFORMATION_MIRROR_FAIL`、`FUNCTION_SPEAK_FAIL` |

## 不降低的东西

阻力、转折、新信息、态度变化、结果一个都不能因「自然化」被删。功能必须有，不必每个功能单说一句。

## 示例

不推荐：「就看？」「就看。」「现在没有别的安排。」  
可以：「只是来看？」「目前是。」

不推荐 Stage 3 把以下四句各序列化一次：「不是让你换踢法。」「也不是让你做给谁看。」「你还是青年队球员。」「按我们这边来。」  
推荐 FRAME：［有人来看不会改变现有安排，照平时踢，不要为了场边的人刻意表现。］由正文模型一到两句写完。

## 第 40／41 章的应用

第 41 章的 D1–D10 原按逐项信息点写，命中 QUESTION-ECHO、NEGATION STACK、BEAT RECITATION，已按本补丁在第 41 章追加 S2.03／S3.03／S4.03。第 40 章对白只有两句 LOCK、一句 FRAME、一句 FREE，已做 NO-CHANGE 复核（S4.04）。

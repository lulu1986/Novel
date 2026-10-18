# PATCH_SCENE_SPAN_AFTER_DIALOGUE_COMPRESSION

版本：v1.13.2  
名称：Scene Span Preservation After Dialogue Compression｜对白压缩后的场景跨度保护  
地位：已并入 `MASTER_TABLES_v1.13.0.md`（A20–A22、§5、§7.6）。本文件是来由；规则冲突以母表为准。

## 问题

v1.13.1 避免了「1 Beat = 1 句对白」，但压台词时容易把进入、察觉、停顿、确认、立场、离开一起压成「有人来了，说完走了」。对白自然了，Scene Span、Process Beat、Capacity 一起缩水。

定义为 `SCENE_COMPRESSION_BY_DIALOGUE_COMPRESSION`。

## 原则

Dialogue Compression ≠ Scene Compression。

可压缩：台词数量、同义复述、机械问答、明台词数量。  
不可顺手压缩：动作过程、观察、停顿、人物反应、立场变化、行为结果、场景进入与离开、合法 Process Beat、参考里有效的 Scene Span。

仲裁：压对白，不压过程。对白句数可以下降，Process Beat 数不能无理由同步下降。

## 三个量

| 量 | 能否下降 |
|---|---|
| DIALOGUE VOLUME（对白句数、轮数） | 可以 |
| PROCESS SPAN（从开始到结束的有效变化） | 不可以，除非写明删除后场景不变薄 |
| SCENE CAPACITY（动作、信息、关系、反馈、状态变化的总量） | 不跟对白句数走 |

## 改了什么

| 位置 | 内容 |
|---|---|
| Stage 1 | 每个最终采用的参考 Scene 另出 PROCESS SKELETON |
| Stage 2 | SOURCE PROCESS → TARGET PROCESS，每步 KEEP／REPLACE／DELETE／MERGE；对白压缩后跑 SCENE_SPAN_RECHECK；有效过程减少超过约 30% 必须复核 |
| Stage 3 | 「写」留过程，「对白」单独压缩；禁止按剩下的台词倒推更短的场景 |
| Stage 4 | SCENE THICKNESS CHECK |
| Stage 5 | PROCESS REALIZATION QA |
| 偏薄时 | 先补被压掉的合法过程、反应、结果、进出，最后才考虑新 Payload |

新 FAIL：`SCENE_SPAN_COLLAPSE_FAIL`、`PROCESS_BEAT_UNDERFILL`、`DIALOGUE_COMPRESSION_OVERREACH`。训练和比赛的动作链同样适用。

## 第 40／41 章

第 41 章 v1.13.1 压对白后，场边这场丢了「洛伦索先注意到并停下」「先确认范围、确认完才表态」。S1.03 补过程骨架，S2.04 做映射与跨度复核，S3.04 只把这两步写回「写」，对白计划不增加。第 40 章训练过程已经有对手反应、调整、出球结果和队友反馈，S4.05 判定厚度通过，正文指令不改。

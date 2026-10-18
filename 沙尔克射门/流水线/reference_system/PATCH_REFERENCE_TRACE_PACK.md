# PATCH_REFERENCE_TRACE_PACK

版本：MASTER v1.13.7
状态：已并入 `MASTER_TABLES_v1.13.0.md` 的 A27 与 §7.11。冲突时以母表为准。

目的：Stage 4 的 PASS 必须能被核对。Stage 3 之前，Audit View 写出 REFERENCE TRACE PACK。这份包不交给正文模型。

八块缺一不可：

1. CHAPTER REFERENCE PLAN
2. SOURCE CANDIDATE REVIEW（每个核心场至少 3 个连续候选）
3. SELECTED SOURCE SPANS（起止动作、保留、替换、删除、HOLD）
4. SOURCE → TARGET PROCESS MAP，并另列全部无参考内容
5. REFERENCE USAGE LEDGER（百分比必须写出计算依据）
6. CAPACITY／VOLUME CHECK（每个主体 Unit 和整章）
7. CHAPTER REFERENCE SUMMARY
8. STAGE 4 REFERENCE VERDICT

没有这份包：`REFERENCE_TRACE_PACK_MISSING`，Stage 4 不得 PASS。

不算参考：只写某书的感觉、只抽一脚、只有功能没有过程跨度、原文一个动作却扩成一场、账本和逐拍表对不上。这些标 `PSEUDO_REFERENCE_FAIL`。

有效 Beat 是新的阅读变化。走动、抬头、把球停一下，不得拆开凑覆盖率。

参考容量撑不住目标字数时，先降字数或补来源。不得 PASS 之后交给正文模型补。

# PATCH_INLINE_REFERENCE_AUDIT

版本：MASTER v1.13.8
状态：已并入 `MASTER_TABLES_v1.13.0.md` 的 A28 与 §7.12。冲突时以母表为准。

最终交付文件必须按这个顺序：

1. PART A｜REFERENCE AUDIT VIEW  
   每章六块：选定来源、过程骨架、逐拍对照、Unit 账本、容量对字数、本章结论。
2. PART B｜MODEL EXECUTION VIEW  
   执行指令。

只交 PART B：`INLINE_REFERENCE_AUDIT_MISSING`，Stage 4 不得 PASS。

来源必须写到书名、章节、连续范围，以及这段提供什么。含糊的「训练段」「某次直塞」标 `REFERENCE_SOURCE_TOO_VAGUE`。

CORE Unit 没有连续主源：`CORE_REFERENCE_MISSING`。

过渡 Unit 可以没有主源，但要写明字数，以及它为什么不占这一章的重量。

过程骨架只写摘要，不贴参考原文。正文模型只执行 PART B。无法技术隔离时，PART A 标明不得当作正文素材，PART B 标明执行从这里开始。

# PATCH｜句长与信息密度对齐

版本：v1.12.16  
挂在：`MASTER_REFERENCE_WORKFLOW_v1.12.15.md` 之上。不覆盖 v1.12.15。  
完整母规则副本：`MASTER_REFERENCE_WORKFLOW_v1.12.16.md`

只解决：Span／Process／Capacity 已完整，但句子被拆成 Skeleton 一行一句。参考文风丢、电报感、段多信息薄。

与 v1.12.7 段落密度并存：那边禁 GRANULARITY DRIFT（段数翻倍）；本补丁禁相反的 FRAGMENTED PROSE（句过短、一拍一句）。与 v1.12.14「独立成拍」并存：拍＝关系必须出现，≠独立成句／独立成段。

**Skeleton 决定信息顺序。Reference 决定句长、句内信息量和段落密度。**  
**Skeleton 一行 ≠ 正文一句。Action Beat 一拍 ≠ 一个短句。**

---

普通比赛句主体约 18～40 汉字。允许更长。禁止连续大量 5～10 字短句。

普通动作句优先承载 2～4 个连续信息点：球位、动作、防守反应、身体方向、空间、去向。禁止一动作一句、一视线一句、一步脚一句。

动作→对手反应→结果：优先一句或连续两句。

强拍可短句独立：进了、比分、哨响、红牌、关键对白、明确停顿、章尾。短句是节奏工具，不是默认句法。

除高潮强拍外，连续三句都低于 10 汉字 → SENTENCE_FRAGMENT_CHECK。若只为逐拍保 Skeleton → FAIL。

普通比赛段落通常 2～4 句。一个连续足球过程可以同段完成。禁止默认一句一段。仅强拍、比分、突然转折、独立对白、明确场景切换优先单独成段。

提取参考时另记：平均句长、每句动作信息数、每段句数、短句位置、强拍位置。目标接近参考的句长分布＋信息密度＋段落呼吸。不是只迁动作顺序。

Process Skeleton 只定义必须出现的关系。正文必须合并自然关系。五条 Skeleton 不得写成五句电报。

FRAGMENTED PROSE：他抬头。没传。又看一眼。往前。再一步。停。转身。出球。非真实强节奏高潮必须合并。

容量不按段落数／句子数。看有效信息量＋阅读时长＋参考句法密度。大量短句 ≠ 容量足。字数接近但信息量低仍判 THIN。

Final Gate 增加：Sentence Density、Information Density、Paragraph Density、Fragmentation Check。Process 完整但句密度明显低于参考 → FAIL。

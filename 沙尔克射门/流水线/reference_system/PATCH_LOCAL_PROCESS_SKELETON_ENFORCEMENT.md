# PATCH｜局部过程骨架强制执行

版本：v1.12.10  
挂在：`MASTER_REFERENCE_WORKFLOW_v1.12.8.md` 之上。不覆盖 v1.12.8。  
完整母规则副本：`MASTER_REFERENCE_WORKFLOW_v1.12.10.md`

说明：补丁原文写「基于 v1.12.9」。仓库无独立 v1.12.9 文件；Process Depth 原则并入本补丁，从 v1.12.8 直接升到 v1.12.10。

只解决：章节指令只写结果节点（反跑→斜塞→门将出击→进球），正文走最短合法实现。MASTER 原则不够，必须在章节指令里写死过程关系。

**MASTER 负责原则。章节指令负责把关键过程写死。**  
**学参考的因果，不学参考的句子。**  
**不允许把「写厚一点」当指令。**

---

LOCAL PROCESS SKELETON：重要比赛 Cluster 不能只写事件名＋结果。必须显式写出关键过程关系。过程关系 ≠ 正文逐句模板。

默认必须提供 Process Skeleton 的 Cluster：BUILD-UP、BREAK LINE、ONE-TWO / RETURN、DRIBBLE、CONTACT、SHOT、SAVE、REBOUND、COUNTER、SET PIECE、RED CARD CAUSAL CHAIN。本章主要爽点或进球来源不得只给节点。

每个核心 Cluster 至少回答：① 第一层防守是谁、怎么动；② 主角／持球人做了什么迫使防守改变；③ 空间／线路为什么出现；④ 下一脚处理为什么成立。三问答不出 → LOCAL_PROCESS_SKELETON = INCOMPLETE。

进球 Cluster 必须检查空间从哪来：防线为何拉开、谁被带走、谁慢半拍、传球线路为何出现、门将为何必须出击。不要战术科普。

红牌必须完整因果：接近→正面处理→假动作诱导先动→走反方向→失去身位→倒地／转身不及→后方伸脚→被绊→裁判判断机会性质→红牌。正文不必全解释，Final Execution 必须有链。

任意球必须完整 Shot Process：人墙、门将站位、观察、助跑、支撑脚、触球、球从墙哪侧／哪段越过、门将启动、入网。只写动作，不讲脚法原理。

Chapter Instruction Gate：核心进球只有节点、突破只有过人结果、传球没线路成因、扑救只写被扑、红牌缺身体关系 → 任一 YES 不得进 Final Execution。

禁止模糊指令：「写厚一点／过程多一点／动作有肉／不要太薄／反跑写完整」。必须写防守移动、空间变化、球路成立的具体关系。

章节局部优先于 MASTER 泛化。没写不得假设模型会补。

Minimum Process Coverage：起点、防守反应、主动作、空间变化、结果前最后一拍。只剩起点＋结果 = PROCESS_COLLAPSE。

与 Originality 同时生效：可继承参考因果结构；禁止原句、原比喻、原评价、原人物心理、连续逐段对应。

Final Prose Gate 每个核心 Cluster 单独打 Process Skeleton：PASS / FAIL。总闸：Content、Sequence、Density、Volume、Process Depth、Local Process Skeleton、Minimum Implementation、Originality、Dialogue。LOCAL PROCESS SKELETON = FAIL → 整章不通过。

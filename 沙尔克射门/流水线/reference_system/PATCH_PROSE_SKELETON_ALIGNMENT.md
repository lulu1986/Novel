# PATCH｜Prose Skeleton Alignment／最终执行区与正文骨架对位

版本：v1.12.5  
挂在：`MASTER_REFERENCE_WORKFLOW_v1.12.4a.md` 之上。不覆盖 v1.12.4a。  
完整母规则副本：`MASTER_REFERENCE_WORKFLOW_v1.12.5.md`

不改变 Scene Selection、Reference Match、Payload、Beat、Compensation、Granularity、MODE A/B/C、Preserve Mode。那些系统继续决定留下什么、删除什么、从哪补。

本补丁只解决：

**已经确定要留下的内容，如何重新落回自然正文骨架。**

选对（WHAT）≠ 写对位置（HOW）。禁止 Layer 1 直接替代 Layer 2。禁止 Payload Units 直接转成执行编号。禁止最终执行区写成【确认】【身份】审计表。

---

## 两层

**Layer 1 Content Selection：** 写什么。  
**Layer 2 Prose Skeleton：** 怎么写（句序、动作组合、对白位置、停顿、重复、一问多答、先听见后看见）。

Selection 全部结束后，不要立刻 Final Execution。先：

`PROSE SKELETON SERIALIZATION`

把已选内容映射回原文／旧稿的句序、动作组合、对白、停顿、重复、视角。

---

## Skeleton Mapping

MODE A／B 在最终执行区前必有表：Source Prose Beat｜Selected Content｜Target Skeleton｜PRESERVE／DELETE／PATCH。

Prose Unit 类型（不写进正文）：SHORT_BEAT、ACTION_DIALOGUE、CONTINUOUS_ACTION、ONE_QUESTION_MULTI_ANSWER、REACTION_PAUSE、REPETITION、OBJECT_RESIDUE、TRANSITION、INFO_THROUGH_ACTION。

动作＋对白＝一个 ACTION_DIALOGUE_UNIT，必须恢复，禁止并成说明句。  
一问多答合法。Beat 决定有没有来回，不决定每条信息一次来回。  
段内组合（顿一下＋「早说。进去吧。」）Granularity 不得拆碎。  
Payload 已由沉默／动作完成，不必再写成解释句。

---

## Final Execution 两种格式

**A. FACT LOCK：** 必须发生／禁止／数据／人物／结尾。防错。  
**B. PROSE SKELETON：** 段序、动作组合、对白、停顿、重复、合法连续回答。正文主要沿这个写。

应像半成品正文骨架，不是审核清单。

MODE A：已选内容套回原 Prose Skeleton，只换非法事实。  
MODE B：DIRECT／REPLACE／PATCH／DELETE 块拼回原 Scene 顺序。  
MODE C：才允许重设计骨架，仍须从参考找相近动作链／对白链／停顿。禁止纯模型自由生成一整场。

有旧稿：旧稿＝TARGET PROSE SKELETON。对照 Selection，合法保留，非法局部换，缺口插入。禁止按新 Selection 整章重生成。

---

## Alignment Gate

Selected Content＝YES 且 Prose Alignment＝NO → 不得通过。

检查：内容是否落地；动作顺序；动作＋对白；合法重复；一问多答；Payload 是否误解释；Beat 是否误乒乓球；Granularity 是否拆句组；是否审计表腔；有旧稿是否只局部修订。

---

## 总原则

**新流程负责选对内容。Prose Skeleton 负责把选对的内容写对位置。**  
**Payload 决定有没有东西，不决定句子怎么写。**  
**Beat 决定互动是否成立，不决定每条信息都必须问答。**  
**Granularity 决定阅读拍不能丢，不决定一句必须拆成几段。**  
**MODE A/B 必须把最终选定内容重新贴回参考文成熟的表达骨架。**  
**最终执行区应该像正文骨架，而不是审计清单。**  
**Selection 正确，不代表 Prose Alignment 正确。正文质量＝选对＋对位。**

---

## 第23章口径

林老师组：ACTION_DIALOGUE／SHORT_BEAT，保留旧稿组合。  
采访：ONE_QUESTION_MULTI_ANSWER。问怎么进队，连续答瓦伦西亚→西班牙人→合同→宿舍。禁止拆成四轮问答。昨天这场作为另一问的连续答，不要乒乓球。  
夜练：CONTINUOUS_ACTION＋EXTERNAL_REACTION。回宿舍→腿酸→又出来→门卫看见→没喊→球又响→回门房。禁止压成「休息了一会儿又去训练」。

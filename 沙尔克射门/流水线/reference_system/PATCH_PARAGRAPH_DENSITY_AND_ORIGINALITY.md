# PATCH｜Paragraph Density + Originality Guard／比赛段落密度与原创表达保护

版本：v1.12.7  
挂在：`MASTER_REFERENCE_WORKFLOW_v1.12.6.md` 之上。不覆盖 v1.12.6。  
完整母规则副本：`MASTER_REFERENCE_WORKFLOW_v1.12.7.md`

v1.12.6 解决 Selection／Expression、Reconstruction、Pattern、Final Execution 不直接从 Payload 出。  
本补丁只解决：正文段落过碎；以及为了不碎而换人名仿写。

**参考文提供段落容量，不提供可复制句法。继承 Action Density，不继承连续句式。**

---

## Skeleton 换行 ≠ 正文换段

Prose Skeleton 里一拍一行，是 PROSE BEAT，不是强制分段。动作顺序、类型不变、不增新事实，传球链可写成一段。

提取 PARAGRAPH CAPACITY：Low（强拍一段）／Medium（2–4 个连续动作）／High（一小组比赛关系）。正文大致继承容量等级。

比赛先分 ACTION CLUSTER（如 BUILD-UP、SHOT、GOAL），再成段。不要求一动作一段。

密度：目标段数约主参考对应场景 ±25%～40%。Target ＞ Reference ×1.5 查 OVER_FRAGMENTATION；×2 默认 GRANULARITY DRIFT＝HIGH。

可合并：连续传球、连续防守、连续跑位＋处理（无独立转折时）。  
不可合并：强结果（砰／立柱）、进球结果、独立对白、明确停顿、章末落点。

---

## Originality Guard

禁止连续 3 段以上同时：相同动作顺序＋相同句法＋相同停顿＋相同评价＋相同反应位置。STRUCTURAL OVERLAP HIGH → REPHRASE STRUCTURE。改句式／段内组合／主语／承接／反应位置，不改事件。

允许继承：动作逻辑、球路、事件顺序、节奏、段落容量、强拍位置、对白功能、推进方式。  
不直接继承：原句、特色比喻、口头禅、连续句式、完整段落、作者评价、独特幽默、非必要修辞。

Pattern 抽象到「边路→横传→后插→抽射→门将不及→进球」。不要低到「先希望后绝望」，不要高到逐句保留原文。

---

## Volume

LOCAL PROSE VOLUME CHECK：不要求等字数。参考约 300 字、本书约 120 字 → 查是否压成结果句、反应删光。

Illegal Plot Delete（女主、系统任务、箱子、转播、酒吧、非法人物）→ DELETE／NO VOLUME COMPENSATION。  
Expression／Scene Meat Delete（如何限制、被过后反应、连续跑位、站位、场边／球迷即时反应）且仍兼容本章 → CONTENT REPLACE＋VOLUME PRESERVE。正文肉不能自动消失。

补容量：同主参考合法动作 ＞ 相邻 Scene ＞ 同书同类 ＞ 他书同类 ＞ 自由扩写（最低）。  
允许补已发生动作的过程、合法反应、同一轮球权连续动作、场边／看台即时反应、防守站位、失败处理过程。  
禁止补新射门、新犯规、新黄牌、新人物、新战术结论、新系统、新心理转折、新比赛节点。

---

## Final Prose Gate

Content／Sequence／Density／Volume／Originality 全 PASS 才进正文。

正文端：Skeleton 换行不是换段。动作按 Cluster 成段。强拍单独，过程合并。不能为避免碎片化而照抄。参考告诉你一段能装多少动作，不告诉你这一段该怎么说。

---

## 第28章口径

学密度：传球链不必一脚一段；边路＋横传＋后插可连续段；两次失败传球各有完整动作链；防守压制可一段。  
不学：原文句法、换人名、特色评价、「最弱环节」说明书。  
「再倒一次」＝新犯规，禁止用新犯规补容量。系统删除不补字数；限制过程／看台／场边反应要留肉。

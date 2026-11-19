# 跨小说可复用参考图书馆｜统一卡片规范 v1

## 目标
供《末日房车》及下一本小说使用。**把原作的事件功能、因果结构、爽点与代价收为素材库**，不积累可照抄的原文段落。区分“原著发生了什么”和“建议如何融合”。

## 层级与编号
- **Books**：`R01`…`R08` 及书名、原文指纹（hash）、章节数、文件位置、版权/引用注意。
- **Chapters**：`R04-C0013`，原文起止行/字符定位，验证记录。
- **Scenes**：保留旧 ID `R04-S013`，禁止重编号；一章多事件须各自独立卡。
- **Chains**：新编 `CHAIN-R04-001`，将同一对手/资源/伙伴从首次出现到结局的场景串起来，标出未读缺口。
- **Patterns**：`PAT-GROWTH-001` 等抽象功能模板，可以跨小说复用；不得包含原著标志性表达。
- **Adaptations**：`ADAPT-MR-001` 等本书使用记录，指向来源卡；下一部小说新建另一条适配记录，不能在原始卡上改人物。

## 必需字段
`id`, `record_type`, `book_id`, `chapter_spans`, `source_file_hash`, `evidence_status`, `verified_at`, `reader`, `causal_chain{trigger,goal,obstacle,action,turn,cost,reward,consequence}`, `dramatic_function`, `payoff_type`, `pacing{setup_chapters,payoff_chapters}`, `character_roles`, `world_dependencies`, `hard_limits`, `do_not_copy`, `related_ids`, `adaptation_ideas`, `notes`。

**证据状态**：`VERIFIED_THIS_ROUND`（重开本轮对应原文检查） / `VERIFIED_OLD_BATCH`（旧数据库30条） / `PRIOR_NOTES`（253条，未复核） / `INCOMPLETE_CHAIN`（关键结局未读） / `REJECTED`（错引）。状态不能按方便程度升格。

**链卡要求**：开端→升级→反制→转折→终局，按章节列每个节点；未读结局必须标 `INCOMPLETE_CHAIN`。不得靠目录或模型想象补。

**模版原则**：区分“故事事实”与“读者爽点机制”，例如“资源不够→冒险→带回关键构件→整车升级→立刻展示改变”，这一抽象机制可以复用；不能将原作连续独特场景替换人名后逐章搬运。

## 检索顺序
需求（如：升级/收人/背叛/夺金/基因药剂/怪物演化）→功能索引→场景卡→连续事件链→回查原文→核实与禁用标注→本书适配卡→主编批准→正式大纲。

## 安全
保留原始数据库只读副本。修订、新索引与翻译字段另建文件，禁止覆写原始原著证据和数据库。原文不经许可不得外传。

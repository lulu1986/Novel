# WORKFLOW_CHANGELOG_v1.12.24

v1.12.23 文件与日志不改。本文件只记 v1.12.24。

## v1.12.24｜分阶段不可变工作流｜2026-10-17

### 为什么拆 Stage

MASTER 已叠到 Reference 选择、原文回取、Scene Mapping、Capacity、Interaction、Payload、Cross-Chapter Novelty、Final Execution、Validation 同一次完成。补丁越多，单次执行越容易用后面的审计目标覆盖前面的证据与映射。

### 解决什么问题

后阶段覆盖前阶段。典型表现：为修 Capacity／Novelty，把原本应保留的逐段 Source Mapping／SOURCE METHOD 漏掉或压成「借 C14 推挡」一句概括。第40–41章指令曾出现「功能有了、仿哪一章哪一句没钉死」即此类症状。

### 怎么改

拆成单向依赖、不可回写的 Stage 0→1→2→3→4。每章一个 `chapter_XXX_workflow.md`，内部分区，不拆散文件。上游 PASS 即 LOCKED；下游只能 `RETURN_TO_STAGE_X`。上游改版 → 下游 STALE。只有 Stage 4 FINAL_STATUS=PASS 才允许把 Stage 3 交给正文模型。

### 新增

- `PATCH_STAGED_IMMUTABLE_WORKFLOW.md`
- `MASTER_REFERENCE_WORKFLOW_v1.12.24.md`（§54 强制顺序改 Stage；§90 全文钉规则）
- FAIL：`REFERENCE_MAPPING_UNDERFILL`／`STAGE_BACKWRITE_FAIL`／`STALE_DOWNSTREAM_OUTPUT`／`TRACEABILITY_BREAK`

### 不改

- 不删除 v1.12.23 及更早规则文件
- 不改正文、不重生成第40／41章
- 不改参考小说内容
- Capacity／Novelty／Interaction 等既有补丁语义保留，改挂 Stage 2／4 执行位

## v1.12.24 r1｜Stage 3 Serialization 四条修正｜2026-10-17

### 起因

第40–41章第一版「最终执行区」把后台禁项编成了正文编号（「没有复盘」「没人追问」），洛伦索一段话被拆成十九条单句，每编号硬对一段，还留了「漏球或横传」「三选一」这类未决项。正文模型照着写，会把「没发生什么」写进正文，对白像训话清单，正文碎成一句一段，后文反馈也对不上。

### 改了什么

1. 后台禁项只进「后台禁写」栏，不进「写」栏。→ `NEGATIVE_EVENT_TO_PROSE_FAIL`
2. 对白同一功能压成 2–4 个 Prose Unit，不拆十几句。→ `DIALOGUE_OVEREXPLICIT_FAIL`
3. 一编号＝一个核心 Prose Unit，默认独立，可轻度合并，不吞 Beat。→ `PROSE_UNIT_FRAGMENTATION_FAIL`
4. 关键动作／结果／反馈句由 Stage 2 ACTION LOCK 写死，Final Execution 不留二选一。→ `UNRESOLVED_ACTION_OPTION_FAIL`

### 改了哪里

- `PATCH_STAGED_IMMUTABLE_WORKFLOW.md`：§四 Stage 2 增 ACTION LOCK＋PROSE UNIT PLAN；§五 Stage 3 增四条修正；§六 Stage 4 增 K–N 检查与状态行；§八 增四个 FAIL 标签
- `MASTER_REFERENCE_WORKFLOW_v1.12.24.md`：§90.2 Stage 4 行、新增 §90.5

### 影响

按 Stage 版本规则，Stage 2 增加必填项，等于上游改版。已 PASS 的 `chapter_040／041_workflow.md`（S2.01／S3.01）和 `指令_第40至41章_最终执行区.md` 不满足新闸门，须按 S2.02→S3.02→S4 重跑。

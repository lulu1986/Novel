# WORKFLOW_CHANGELOG_v1.13.0

v1.12.24 及更早文件与日志不改（除下列已列出的横幅）。本文件只记 v1.13.0。

## v1.13.0｜规则归一化＋Stage 边界重构｜2026-10-17

### 性质

不是补丁。目标是解决现有规则之间的冲突、重复、阶段职责不清。不新增 PATCH，改用统一母表；旧规则保留为历史，当前执行只认母表仲裁结果。

### 为什么做

v1.12.1 至 v1.12.24 一路叠补丁，出现了：叙述密度两个口径相反；「一编号对应多少正文」四种说法；字数三个来源；MODE A/B/C 与 Stage 2 的必填项冲突；「后台禁写」其实在模型可见区；Stage 1／Stage 0 职责含混；粒度检查放在编号还不存在的阶段；多个 FAIL 标签只能写完正文后判，却挂在写正文前的闸门；参考书字母在 WF／DB 两套体系里指向不同的书。

### 做了什么

新增母表（`MASTER_TABLES_v1.13.0.md`）：

1. Arbitration Table（仲裁表 A1–A14）
2. Terminology Registry（术语表）
3. Stage Responsibility Matrix（Stage 0A、0B、1、2、3、4、5）
4. Mode Audit Matrix（MODE A/B/C）
5. Exit Gate Matrix（各 Stage 出口闸门、Stage 4／5 检查项、FAIL 标签归属）
6. Chapter Workflow File 格式（Current Version Table、追加式版本、STALE 自动生效）
7. Model Execution View／Audit View 规格；Dialogue Class（LOCK／FRAME／FREE／SILENT）
8. Supersession Register
9. Open Items

新增 `REFERENCE_REGISTRY.md`：唯一参考书登记表，REF_KEY＋命名空间规则，记录并保留字母冲突。

新增 `MASTER_REFERENCE_WORKFLOW_v1.13.0.md`：v1.12.24 的完整副本，顶部加执行声明，被取代条款（§3、§47、§54.0、§67、§68、§70、§82、§88、§90）加【v1.13.0】横幅。正文旧条款未逐条改写。

### 已改的其他文件

- `PATCH_STAGED_IMMUTABLE_WORKFLOW.md`：顶部加 SUPERSEDED 横幅
- `.cursor/rules/plain-sparse-dialogue.mdc`：降级为局部约束；铁律二、四改为「硬规则」；铁律一收窄；末尾自查清单同步
- `.cursor/rules/bet-plain-speech.mdc`：权重说明改指仲裁表 A1
- `.cursor/rules/writing-constitution.mdc`：字数底线加 v1.13.0 修订条；句子细则引用同步
- `.cursor/rules/ref-module-db.mdc`：「A–G 七本必读」改指 Registry，区分入库义务与每章检索义务

### 不改

- 第 1–11 章冻结；第 40／41 章正文不改；参考小说不改；不重跑任何章节；不重新设计剧情
- v1.12.24 及更早的 MASTER／PATCH／CHANGELOG 内容不改
- 第 40／41 章已有的 `chapter_040／041_workflow.md`、`指令_第40至41章_最终执行区.md`、账本登记不改（见母表 §9）

### 影响

- 第 40／41 章的 v1.12.24 格式工作流与最终执行区在 v1.13.0 下视为 STALE，须按新 Stage 重跑后才可交正文模型。
- 之后新章一律按母表 Stage 0A–5 执行。

---

## v1.13.1｜Dialogue Beat Realization Naturalization｜2026-10-17

- 新增 `PATCH_DIALOGUE_BEAT_REALIZATION_NATURALIZATION.md`，规则并入 `MASTER_TABLES_v1.13.0.md`：A17（Beat 是结构不是台词）、A18（FRAME 只写核心意思＋语气）、A19（对白冗余闸门）、§7.5、§5.1–5.4 新检查项与 FAIL 标签、§8 登记。
- Stage 2 增 BEAT REALIZATION PLAN；Stage 3 增 DIALOGUE REDUNDANCY CHECK；Stage 5 增 DIALOGUE REALIZATION QA。
- 不降低 Interaction Beat Coverage。
- 应用：第 41 章追加 S2.03／S3.03／S4.03，第 40 章追加 S4.04（NO-CHANGE 复核）；最终执行区第四十一章对白部分重写。

---

## v1.13.2｜Scene Span Preservation After Dialogue Compression｜2026-10-17

- 新增 `PATCH_SCENE_SPAN_AFTER_DIALOGUE_COMPRESSION.md`，并入母表 A20–A22、§7.6、Stage 1–5 的检查与 FAIL 标签。
- 原则：压对白，不压过程。对白句数可以降，Process Beat 不能无理由跟着降。
- 第 41 章追加 S1.03–S4.04，把「洛伦索先注意到」「确认完才表态」写回最终执行区的「写」，对白不加。
- 第 40 章追加 S1.04、S4.05，厚度复核通过，最终执行区第四十章不改。

---

## v1.13.3｜Scene-Level Sequence Thickness｜2026-10-17

- 新增 `PATCH_SCENE_SEQUENCE_THICKNESS.md`，并入母表 A23、§7.7。
- 主要训练场、比赛场除了查单个回合，还要查多个 Unit 是否同一场往下推。中后段用「后面几组继续」一类收成摘要，标 `SCENE_SEQUENCE_THIN_FAIL`。
- 只从已批准的过程里恢复一个后续回合，不新增训练项目，不新增剧情。
- 第 40 章 U08 已按此改写。第 41 章不改。

---

## v1.13.4｜Scene Flow Continuity｜2026-10-17

- 新增 `PATCH_SCENE_FLOW_CONTINUITY.md`，并入母表 A24、§7.8。
- Unit 完整、Scene Span 完整之外，另查相邻动作之间的球权、站位和时间。缺了标 `SCENE_FLOW_UNDERFILL`。
- 只补已有过程里的连接，不新增射门、犯规、进球、人物、战术、系统。
- 第 42、43 章执行区已按此把「下一轮／后段／过了几分钟／之后」改成球的去向。

---

## v1.13.5｜Reference Prose Rhythm Mapping｜2026-10-17

- 新增 `PATCH_REFERENCE_PROSE_RHYTHM_MAPPING.md`，并入母表 A25、§7.9，并修订 A1。
- 废止「每句交代一件事」。同一动作链可合句。短句只用于哨声、比分、结果、转折和停顿。
- 参考的是句群节奏，不是原句。Stage 3 的主要比赛 Unit 要写 RHYTHM。
- 第 42、43 章执行区已加上扑救、进球和普通推进的节奏句。

---

## v1.13.6｜Reference Coverage + Usage Ledger｜2026-10-17

- 新增 `PATCH_REFERENCE_COVERAGE_AND_USAGE_LEDGER.md`，并入母表 A26、§7.10。
- 找到参考，不等于覆盖够。主体过程、互动、反应、节奏要能追到连续参考场。句子原创。
- 来源只限 REF-DIRECT、REF-ADAPT、REF-COMBINE、USER-FACT、BRIDGE。Bridge 不计覆盖，也不能当主体。
- 核心比赛／训练覆盖 ≥80%，重要场外 ≥75%，普通生活 ≥70%，纯过渡 ≥50%。
- Stage 2 的 Ledger 是 PLANNED，放 Audit View。Stage 5 通过后才改 ACTUAL。
- 合法容量小于目标字数时，降字数，不补生活和空回合。
- 第 44、45 章按此重写。第 44 章主源是满级传球第 16 章队内对抗（L3602–3671）。第 45 章主源是第 33 章赛前早餐（L7086–7094）。旧执行区里自补的拉球训练、饭桌复盘和宿舍，不再使用。

---

## v1.13.7｜Reference Trace Pack｜2026-10-17

- 新增 `PATCH_REFERENCE_TRACE_PACK.md`，并入母表 A27、§7.11。
- Stage 3 之前，Audit View 必须有八块参考审计包。没有则 `REFERENCE_TRACE_PACK_MISSING`，Stage 4 不得 PASS。
- 执行区仍不放候选、原句、覆盖率和否决理由。
- 只写书名、只抽一脚、把原文一个动作扩成一场，标 `PSEUDO_REFERENCE_FAIL`。微动作不得拆开凑覆盖率。
- 第 44、45 章按此重核。第 16 章的单刀是终场后的一句回顾，第 44 章不再把它写成单独的射门场面，字数降到这段原文撑得住的范围。第 45 章早餐同样降字数。审计包在两章工作流的 TRACE PACK，不在执行区。

---

## v1.13.8｜Inline Reference Audit｜2026-10-17

- 新增 `PATCH_INLINE_REFERENCE_AUDIT.md`，并入母表 A28、§7.12。
- 最终交付文件必须先写参考审计，再写执行指令。只有执行指令，标 `INLINE_REFERENCE_AUDIT_MISSING`，Stage 4 不得 PASS。
- 正文模型仍只执行 PART B。PART A 顶部标明不得当正文素材。
- 来源要写到书名、章节和连续范围。CORE 没有主源不得通过。
- `指令_第44至45章_最终执行区.md` 已补上两章六块审计。写法未改。第 44 章主源仍是第 16 章队内对抗；单刀仍是终场后的一句，不拆成三拍。第 45 章早餐仍是第 33 章。

---

## v1.13.9｜Source Payload Retention｜2026-10-17

- 新增 `PATCH_SOURCE_PAYLOAD_RETENTION.md`，并入母表 A29、§7.13。
- 覆盖率和原场重量保留分开。删拍时先拆事实和功能。
- 新标签：`SOURCE_PAYLOAD_RETENTION_LOW`、`FUNCTION_LOSS_AFTER_DELETION`、`SHRUNK_DENOMINATOR_COVERAGE_RISK`。
- 第 44 章恢复 P05 场边回声（不写进步、不定出场），P06 只留助理点头。P07「可以出场／不接话」全书只在第 16 章出现，没有合法辅源，HOLD。字数约 550–750。第 45 章不改。

---

## v1.14.0｜Match Template First｜2026-10-17

- 正式比赛先选整场 Primary Match Template，再拆章。进球不得改成高出／扑出。
- A 射手主库，B 高比分／多次扳平，C 传球主导不能当林浩主模板。
- 产物在 `流水线/reference_system/match_template/`。
- 第 46–47 章旧执行区作废（C19 进球改高出）。未改正文。历史场次已编目录并 KEEP／PATCH／REBUILD。

---

## v1.14.1｜Execution Strictness Patch｜2026-10-18

- 新增 `PATCH_v1.14.1_EXECUTION_STRICTNESS.md`，并入母表 A31、§7.15。
- 修复：Final Execution 后正文自由扩写；作者总结；结果复述；无授权反应／心理；比赛状态推断；无授权收尾；Local Support 无真实来源；Candidate Review 形式化；Stage 5 重写过度。
- 新标签：`AUTHORIAL_SUMMARY_INSERTION`、`RESULT_RESTATEMENT_FAIL`、`UNAUTHORIZED_REACTION_INSERTION`、`UNAUTHORIZED_PSYCHOLOGY_INSERTION`、`MATCH_STATE_INFERENCE_INSERTION`、`CAUSE_EXPLANATION_OVERWRITE`、`UNAUTHORIZED_CLOSING_SENTENCE`、`LOCAL_SUPPORT_SOURCE_MISSING`、`LOCAL_SUPPORT_OVEREXPANSION`、`CANDIDATE_REVIEW_FORMALITY_ONLY`、`AUDIT_LANGUAGE_LEAK_TO_PROSE`。
- Stage 5：DELETE-FIRST；逐句 Trace。
- 第 46–48 章执行区按本补丁重核（S4.02）。未改正文。

### v1.14.1 澄清｜STRICT CONTENT + FULL PROCESS｜2026-10-18

- 禁止自由发挥 ≠ 压成剧情摘要。已授权动作链必须展开。
- 新标签：`AUTHORIZED_PROCESS_UNDERWRITTEN`；过程摘要沿用 `SCENE_SPAN_COLLAPSE_FAIL`；容量欠写 `CAPACITY_UNDERFILL`。
- 第 46–48 章 PART B 补动作链（S4.04）。

### v1.14.1 澄清｜ANTI-FRAGMENTATION｜2026-10-18

- 短句是高潮标点，不是正文默认句型。动作链＝内容清单，1–3 个完整句。
- 新标签：`OVER_SHORT_SENTENCE_DENSITY`、`PROSE_OUTLINE_EFFECT`（碎句沿用 `ACTION_CHAIN_FRAGMENTATION_FAIL`）。
- 已有较厚稿：只删越界、合并碎句，不再整章缩写。
- 第 46–48 章 PART B S4.05。

### v1.14.1｜加速一线队｜2026-10-18

- 用户：按 C 节奏，四十章出头进一线队；不要拖到 60。YM-6／YM-7 取消。
- 本书已过 C43 的章号。第 52 章起＝FT-1，主对标 C43 报道层。未写 MATCH-0，未改正文。

### v1.14.1｜第 49–51 章换气执行区｜2026-10-18

- 非正式赛。PRIMARY：C27 挡访＋休息；C33 宿舍别练脱力；C28 家里电话＋食堂。
- YM-6／YM-7 已取消。未改正文。

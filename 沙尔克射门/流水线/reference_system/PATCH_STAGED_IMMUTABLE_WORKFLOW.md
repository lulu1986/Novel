# PATCH｜分阶段不可变工作流

> **【v1.13.0 SUPERSEDED】** 本文件（含 r1 四条修正）已被 `MASTER_TABLES_v1.13.0.md` 取代。当前唯一有效的流程是 Stage 0A → 0B → 1 → 2 → 3 → 4 →（正文）→ 5。本文件保留为历史，不再单独执行。尤其：Stage 0 已拆为 0A／0B；Stage 1 允许 EXCLUDE；Stage 3 拆为 Model Execution View／Audit View；新增 Stage 5；r1 的「Prose Unit 默认独立／可轻度合并」「后台禁写栏」表述已被母表取代。

版本：v1.12.24  
挂在：`MASTER_REFERENCE_WORKFLOW_v1.12.23.md` 之上。不覆盖 v1.12.23。  
完整母规则副本：`MASTER_REFERENCE_WORKFLOW_v1.12.24.md`

只解决：大一统一次跑完时，后面的 Capacity／Novelty／Validation 审计覆盖前面的 Reference Mapping，导致逐段 Source／SOURCE METHOD 漏掉。

**不改正文。不重设计剧情。不删除 v1.12.23 既有规则。**

---

## 一、总体架构

每章只保存一个 Workflow 文件，不拆散文件：

`流水线/logs/chapter_XXX_workflow.md`（例：`chapter_041_workflow.md`）

文件内固定分区，顺序不可乱：

```text
# STAGE 0｜INPUT
# STAGE 1｜REFERENCE EVIDENCE
# STAGE 2｜MAPPING & DECISION
# STAGE 3｜FINAL EXECUTION
# STAGE 4｜VALIDATION
```

硬原则：

1. 后一 Stage 只能读取前一 Stage。
2. 后一 Stage **禁止**修改、覆盖、重写前一 Stage。
3. 前一 Stage 一旦 PASS → LOCKED。
4. 后续发现前一 Stage 有问题 → 只能 `BLOCKED` + `RETURN_TO_STAGE_X`，**禁止自行修上游**。
5. 前一 Stage 版本更新 → 所有下游自动 `STALE`，必须重跑。
6. Stage 4 只能检查；禁止修正文；禁止偷偷改 Stage 1／2／3。
7. 所有 Stage 输出保存在同一 `chapter_xxx_workflow.md`。

违反回写上游 → `STAGE_BACKWRITE_FAIL`。

---

## 二、STAGE 0｜INPUT

职责：只记录本章输入。不做参考选择。不做正文设计。

必须包含：

- MASTER_VERSION
- 章号／章节标题
- 本章硬事实
- 上章结束点／本章起点／本章结束点／下一章第一拍
- 当前属性／技能／卡
- 系统允许与禁止
- 人物白名单
- HARD_LOCK／SOFT_LOCK／BEHAVIOR_LOCK
- 本章禁项
- 最近 3 章已交 Payload
- Relationship Continuity
- Reference Usage Log 摘要
- 用户本章特殊要求

```text
## STAGE 0 STATUS
STATUS: PASS
VERSION: S0.01
LOCKED: YES
```

---

## 三、STAGE 1｜REFERENCE EVIDENCE

职责：只负责「参考证据层」。不做最终本书改写，不决定正文怎么写。

必须完成：

1. 根据 C Rhythm／C Anchor 选参考阶段。
2. 从 A／B／C／D／E Scene Map 选候选 Scene。
3. **必须回取原文**，不能只看 Map 摘要。
4. 对最终选中的每个 Scene 保存：
   - Source Book／Source Chapter／Scene ID
   - 原文段落范围／Paragraph IDs
   - Scene 起点／终点
   - 具体推进方式
   - Dialogue Dynamics／Action Chain
   - Scene Function／Payload／Texture
   - Prose Pattern／Sentence·Paragraph Density
   - Scene Result
5. 必须回答 **SOURCE METHOD**：「这一段参考文具体怎么推进？」  
   禁止只写「参考 C14 推挡」「参考 C33 训练段」这类概括。

例：

```text
SOURCE: C14-S1
SOURCE METHOD:
- 助理先提出推进
- 主教练先挡
- 助理追加理由
- 主教练继续保守
- 最后只同意继续观察
```

Stage 1 禁止：

- 写本书最终对白
- 写最终执行区
- 自己决定 KEEP／REPLACE／DELETE
- 根据本书事实重写参考过程
- 为了适配本书删掉原参考步骤

每个参考块唯一 ID，例：`REF_C14_S1_P12_27`。  
后续 Stage 只能引用该 ID，不得重写它。

无原文 Paragraph IDs 或无 SOURCE METHOD → Stage 1 **不得 PASS**。

```text
## STAGE 1 STATUS
STATUS: PASS / BLOCKED
VERSION: S1.xx
LOCKED: YES / NO
```

---

## 四、STAGE 2｜MAPPING & DECISION

职责：把 Stage 1 证据映射到本书。

读取：STAGE 0、STAGE 1、MASTER。  
禁止修改：STAGE 0、STAGE 1。

每个目标 Scene／Block 必须写：

1. SOURCE  
2. SOURCE METHOD  
3. 本书冲突点  
4. KEEP  
5. REPLACE  
6. DELETE  
7. HOLD  
8. DELETE 原因  
9. FUNCTION 是否保留  
10. FUNCTION 替代去向  
11. TARGET MAPPING  
12. Scene Match Mode  
13. Capacity  
14. Interaction  
15. Payload  
16. Prose Volume  
17. Cross-Chapter Novelty  
18. Relationship Continuity  
19. Ban-to-Prose  
20. STOP 条件  

每个核心 Target Block 必须保留四层：

**A. SOURCE　B. SOURCE METHOD　C. TRANSFORMATION　D. TARGET MAPPING**

禁止只写「借 C14 推挡功能」。  
只剩 Function Summary、没有具体 Source Method → `REFERENCE_MAPPING_UNDERFILL`。

### CROSS-CHAPTER PAYLOAD LEDGER（Stage 2 必填）

| 最近 1–3 章已交 Payload | 本章禁止再交 | 本章必须新增 |
|---|---|---|

组织层级升级 ≠ 信息升级。  
球员层说过 → 教练层再说一次 → `CROSS_CHAPTER_PAYLOAD_REPEAT_FAIL`（规则见 v1.12.23）。

### REFERENCE MAPPING COMPLETENESS

每个主要正文块必须回答 SOURCE／SOURCE METHOD／TRANSFORMATION／TARGET MAPPING。缺任一 → `REFERENCE_MAPPING_UNDERFILL`。

**Capacity Ledger、Cross-Chapter Novelty、Payload Ledger、Interaction Beat 都不能替代 Reference Mapping。**  
「功能正确」≠「参考写法来源清楚」。

### ACTION LOCK＋PROSE UNIT PLAN（Stage 2 必填 · r1 修订）

Stage 3 不得替上游做选择。因此 Stage 2 必须把下列内容**写死成唯一答案**：

| 必须写死 | 例 |
|---|---|
| 关键足球动作 | 林浩第一脚「带球往前」→「球弹出半步」；**只留一个**，不能写「漏球或横传」 |
| 行为结果 | 球给了谁、往哪边拨、谁完成最后一下 |
| 会影响后文反馈的对白句 | 纳乔这一句到底是哪一句（唯一一句） |
| 每个功能的 Prose Unit 数量与边界 | 「有人来看但按平时踢」＝几个 Unit、各承担哪一个 Interaction Beat |

Stage 2 的 ACTION LOCK 表里出现「或／可选／三选一／可留可不留」→ Stage 2 自己不得 PASS（`UNRESOLVED_ACTION_OPTION_FAIL`）。

```text
## STAGE 2 STATUS
INPUT_STAGE_1: S1.xx
STATUS: PASS / BLOCKED
VERSION: S2.xx
LOCKED: YES / NO
```

若 Stage 1 有问题：

```text
STAGE 2 BLOCKED
REASON: ...
ACTION: RETURN_TO_STAGE_1
```

禁止直接改 Stage 1。

---

## 五、STAGE 3｜FINAL EXECUTION

职责：只把 Stage 2 已批准的映射序列化成最终执行区。

读取：S0、S1、S2。

禁止：

- 重新选参考／替换 SOURCE／改 SOURCE METHOD
- 新增参考／删除 Stage 2 已批准核心 Mapping
- 重新解释参考／为了「更顺」改变 Stage 2 决策
- 自行新增剧情、人物、系统、事实

Stage 3 **不做研究、不做重新规划，只做 Serialization**。

必须生成：

1. FACT LOCK  
2. SCENE／EVENT SPAN  
3. PROSE SKELETON  
4. 逐 Prose Unit 执行蓝图（见下方 r1 规则）  
5. 对白授权（信息点＋口吻示例，不是逐句台词清单）  
6. 动作顺序（只写 Stage 2 已写死的唯一动作）  
7. Capacity／Density 目标  
8. STOP  
9. 后台禁写说明（BAN 只在此栏，见下）  

每个 Final Execution 核心块必须带可追踪 ID：

```text
E08–E12
← TARGET_BLOCK T04
← SOURCE_REF REF_C14_S1_P12_27
```

不要求正文模型展示全部 Reference 原文，但工作流文件必须保留可追踪关系。缺追踪链 → `TRACEABILITY_BREAK`。

### Stage 3 Serialization 四条修正（r1）

**① 后台禁项不进正文编号（NEGATIVE_EVENT_TO_PROSE）**

- 「没有复盘」「没人追问」「不叫助理开会」「没有单独点谁首发」这类「某事没发生」只能写在**该 Unit 的「后台禁写」栏**。
- Unit 的「写」栏只放要写进正文的**正面事件**（谁做了什么、谁说了什么）。
- 人物当场可见的主动克制（停住、转身、没接那句话）可以写，但必须挂在一个看得见的触发上。环境／他人／系统「没发生」的事，不得写进「写」栏。
- 违反：正文模型会把「没发生什么」写进正文 → `NEGATIVE_EVENT_TO_PROSE_FAIL`。

**② 对白压成自然 Prose Unit（DIALOGUE_OVEREXPLICIT）**

- 同一对白功能（例：「有人来看，但按平时踢、别刻意表现」）只能压成 **2–4 个**自然 Prose Unit。
- 每个对白 Unit 保留信息，并推进互动（问→答→转、提→回敬→补一句）。不是单向广播。
- 禁止：把同一功能拆成十几句单句对白；一口气并列三条以上叮嘱的训话清单；FUNCTION-SPEAK（把「这句话的功能」直接当台词说出来）；每句对白独立成 Unit。
- 对白授权写「信息点＋一句口吻示例」，不写逐句成稿。
- 违反 → `DIALOGUE_OVEREXPLICIT_FAIL`。

**③ 取消硬性「一编号＝一段」（PROSE_UNIT）**

- 新口径：**一编号＝一个核心 Prose Unit**。
- 默认独立。相邻、同场、同功能、自然问答的 Unit 允许**轻度合并**。
- 合并不得吞掉不同 Interaction Beat（例：「提问→回答→反转」是三个 Beat，不得压成一句话信息播报）。
- 合并不得跨场、跨功能；一个 Unit 内对白往返不超过 4 个回合。
- 反向也禁：一句一段、一个动作一个 Unit，把正文重新拆碎。
- 违反 → `PROSE_UNIT_FRAGMENTATION_FAIL`。

**④ Final Execution 不留二选一（UNRESOLVED_ACTION_OPTION）**

- Final Execution 里不得出现「A 或 B」「可选」「三选一」「可以……也可以……」「抬手或授权句」这类未决项，对象包括：关键足球动作、行为结果、会影响后续反馈的对白句。
- 这些选择必须由 Stage 2 的 ACTION LOCK 定死。Stage 3 只照写，不得自己挑。
- Stage 2 留了选项 → Stage 3 只能 `BLOCKED + RETURN_TO_STAGE_2`。
- 违反 → `UNRESOLVED_ACTION_OPTION_FAIL`。

若 Stage 2 信息不足：禁止自行补。只能：

```text
STAGE 3 BLOCKED
REASON: TARGET T04 lacks SOURCE METHOD / TARGET MAPPING
ACTION: RETURN_TO_STAGE_2
```

```text
## STAGE 3 STATUS
INPUT_STAGE_1: S1.xx
INPUT_STAGE_2: S2.xx
STATUS: PASS / BLOCKED
VERSION: S3.xx
```

---

## 六、STAGE 4｜VALIDATION

职责：只检查。禁止修改任何前置 Stage。禁止修正文。

读取：S0、S1、S2、S3。

必须逐项：

| 项 | 检查 |
|---|---|
| A TRACEABILITY | Final Block → Target Block → Source Ref；Paragraph IDs；SOURCE METHOD |
| B REFERENCE_MAPPING | 无过度概括；无把 Function 当 Source Method |
| C TRANSFORMATION | DELETE 有原因；Function Audit；REPLACE 有替代；HOLD 不泄正文 |
| D CROSS_CHAPTER_NOVELTY | 不换皮再交；层级升级带 Consequence／Status／Action |
| E CAPACITY | 不缩水；无 LOW-INFO FILLER；无 Single-Function Overexpansion；不 Overfill |
| F INTERACTION | Type／Beat／Turn；对白非信息播报 |
| G PROSE_SKELETON | 保留参考段落推进；非纯剧情提纲 |
| H CONTINUITY | 上下章边界、人物、属性、技能、比分、系统 |
| I BAN_TO_PROSE | 不写「没出现／没发生」证明禁项 |
| J STALE_CHECK | 下游 INPUT 版本必须等于上游当前 VERSION |
| K NEGATIVE_EVENT_TO_PROSE | 「写」栏无「没发生／没人／不叫」类否定事件；禁项全在「后台禁写」栏 |
| L DIALOGUE_OVEREXPLICIT | 同一对白功能 2–4 个 Unit；无训话清单、无 FUNCTION-SPEAK、无十几句拆分 |
| M PROSE_UNIT_FRAGMENTATION | 一编号＝一个核心 Prose Unit；合并未吞 Beat；也未碎成一句一段 |
| N UNRESOLVED_ACTION_OPTION | 全文无二选一动作／行为结果／关键反馈句；Stage 2 已写死 |

```text
若 Stage 1 VERSION != Stage 2 INPUT_STAGE_1 → STALE_STAGE_2
若 Stage 2 VERSION != Stage 3 INPUT_STAGE_2 → STALE_STAGE_3
```

任何 STALE → 禁止 PASS → `STALE_DOWNSTREAM_OUTPUT`。

```text
## STAGE 4 STATUS
TRACEABILITY: PASS / FAIL
REFERENCE_MAPPING: PASS / FAIL
TRANSFORMATION: PASS / FAIL
CROSS_CHAPTER_NOVELTY: PASS / FAIL
CAPACITY: PASS / FAIL
INTERACTION: PASS / FAIL
PROSE_SKELETON: PASS / FAIL
CONTINUITY: PASS / FAIL
BAN_TO_PROSE: PASS / FAIL
STALE_CHECK: PASS / FAIL
NEGATIVE_EVENT_TO_PROSE: PASS / FAIL
DIALOGUE_OVEREXPLICIT: PASS / FAIL
PROSE_UNIT_FRAGMENTATION: PASS / FAIL
UNRESOLVED_ACTION_OPTION: PASS / FAIL

FINAL_STATUS: PASS / BLOCKED
```

BLOCKED 时只列问题与 `RETURN_TO_STAGE_X`。禁止直接修正文。

**只有 Stage 4 `FINAL_STATUS = PASS`，才允许把 Stage 3 的 FINAL EXECUTION 交给正文模型。**

---

## 七、阶段不可变与版本失效

- Stage 1 PASS 后：Stage 2／3／4 禁止编辑 Stage 1。  
- Stage 2 PASS 后：Stage 3／4 禁止编辑 Stage 2。  
- Stage 3 PASS 后：Stage 4 禁止编辑 Stage 3。  

需要改上游：重跑对应 Stage，升级版本号，使所有下游失效。

例：S1.03／S2.02／S3.01 → 重跑 Stage 2 得 S2.03 → S3 与 S4 均为 STALE，必须重跑。

---

## 八、新 FAIL 标签

| 标签 | 含义 |
|---|---|
| `REFERENCE_MAPPING_UNDERFILL` | 缺 SOURCE／SOURCE METHOD／TRANSFORMATION／TARGET MAPPING 任一层；或只剩功能概括 |
| `STAGE_BACKWRITE_FAIL` | 下游改写了上游 Stage |
| `STALE_DOWNSTREAM_OUTPUT` | 上游版本变了，下游未重跑仍当有效 |
| `TRACEABILITY_BREAK` | Final Block 追不到 Target／Source／Paragraph IDs |
| `NEGATIVE_EVENT_TO_PROSE_FAIL` | 后台禁项（没复盘／没人追问／不叫助理开会）被编号进「写」栏，会被正文模型写进正文 |
| `DIALOGUE_OVEREXPLICIT_FAIL` | 同一对白功能被拆成十几句、训话清单、FUNCTION-SPEAK，或过度展开 |
| `PROSE_UNIT_FRAGMENTATION_FAIL` | 一编号一段把正文碎成一句一段；或合并吞掉不同 Interaction Beat |
| `UNRESOLVED_ACTION_OPTION_FAIL` | Final Execution 留有二选一动作／结果／反馈句，上游未写死 |

与 v1.12.22／v1.12.23 既有标签并存，不替代。

---

## 九、与旧「完整执行流程」的关系

原 §54 一次性步骤 1–23 **不删除**，作为历史细则与 Stage 内操作清单。

自 v1.12.24 起，**对外强制顺序**改为：

```text
Stage 0 INPUT
→ Stage 1 REFERENCE EVIDENCE
→ Stage 2 MAPPING & DECISION
→ Stage 3 FINAL EXECUTION
→ Stage 4 VALIDATION
→ （仅 Stage 4 PASS）正文模型执行 Stage 3
```

旧步骤映射（摘要）：

| 旧 §54 步骤 | 归入 |
|---|---|
| 1–6、连续性／Brief／锁 | Stage 0 |
| 7–15、原文回取与精读 | Stage 1 |
| 16–20、处理／容量／互动／审计区 | Stage 2 |
| 21、最终执行区 | Stage 3 |
| 22 前的闸门自检 | Stage 4 |
| 22 正文执行 | Stage 4 PASS 之后 |

Capacity／Novelty／Interaction 等补丁规则仍有效；它们在 **Stage 2 决策**与 **Stage 4 检查**中执行，**不得**在 Stage 3／4 反过来抹掉 Stage 1 的 Source Mapping。

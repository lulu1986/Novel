# READING CHAIN SCHEMA｜v1.16（T0 v1.16.2 · SCENE ENGINE v1.16.3）

挂在 `ACTIVE_PIPELINE_MANIFEST.md`。  
不替代 Fact／Function／Process／Drama／Emotion／Texture。  
只规定：**读者是怎样一步一步读完这个 Scene 的。**

核心原则：字数、段落数、功能标签都不是保真单位。  
保真单位＝**Effective Turn + Reading Chain + Rhythm + Aftertaste**。  
重大状态跃迁另加 **T0＝事件启动原因**（v1.16.2／A45）。T0 可以在前章、桥梁轻点、或 HOLD，但流水线必须有归属。源有 T0、Target 从召见（T2／T3）才起＝`REFERENCE_CAUSAL_LOSS`。不得因 T0 不在本章正文就从 Audit 删除。升级章的 T0 必须指到具体表现和谁看见了，不能只写「教练注意到他」。参考结局更高时，链上标 OUTCOME GAP，见 A48。

---

## 1. EFFECTIVE TURN

一个 Turn 必须至少满足以下一种：

1. 球权状态变化  
2. 人物站位变化  
3. 防守判断变化  
4. 主角意图发生可见变化  
5. 对方误判加深  
6. 新信息进入  
7. 情绪方向变化  
8. 对话改变关系或决定  
9. 动作结果尚未落地但局面进一步变化  
10. 结果落地  
11. 结果后的余味继续影响人物  

不算 Effective Turn：

- 同义重复  
- 作者解释同一个概念  
- 单纯重复「他还在跟」  
- 无新变化的环境描写  
- 无功能的看台叫喊  
- 重复确认同一事实  

禁止把「球员拿球、转身、射门、进球」算一个 Turn。  
参考原文有几层真正阅读状态变化，就记几个 Turn。

---

## 2. SOURCE READING CHAIN（Stage 1）

每个最终 SELECT 的主要 Scene 必须生成。

```text
SOURCE EFFECTIVE TURN COUNT = X
SOURCE CORE TURNS = X
SOURCE OPTIONAL TURNS = X

（重大跃迁）SRC-T0
发生什么：事件为什么在这个时间点启动
标签：CAUSE
作用：WHY NOW。不得因不在当前章正文而省略。

SRC-T01
发生什么：
标签：ACTION / OBSERVATION / INNER / REACTION / DIALOGUE / DELAY / TURN / PAYOFF / AFTERTASTE
作用：

SRC-T02
发生什么：
标签：
作用：
```

标签可多选，但每个 Turn 必须是一次真正的阅读状态变化。

Optional Turns 可以删：看台、解说、多余庆祝、纪录、非法人物、非法系统、高辨识事件、论坛、世界杯、一线队、无效 Reaction、重复解释。

删除后必须判断：**剩余链是否仍有完整阅读过程？**  
判断标准不是固定 Retention 百分比，而是：

- 起点是否成立  
- 中间是否至少存在一次真实变化  
- 结果是否经过过程到达  
- 是否存在必要的误判、阻力、停顿  
- 是否从「动作」直接跳到「结果」  

---

## 3. TARGET READING CHAIN（Stage 2）

```text
SOURCE EFFECTIVE TURNS: N
TARGET EFFECTIVE TURNS: M
TURN RETENTION: M/N（诊断，不是机械 KPI）

TARGET-T0
来源：SRC-T0
处理：KEEP / ADAPT / HOLD（标注归属章）
作用：目标故事的启动原因。从召见才起且源有 T0＝REFERENCE_CAUSAL_LOSS

TARGET-T01
来源：SRC-T01
本书写法：
保留 / 替换 / 重建 / 删除

TARGET-T02
来源：SRC-T02
...
```

Drama / Inner / Emotion / Texture 必须引用 Turn：

```text
INNER 挂 TARGET-T04
TURN 挂 TARGET-T06
```

禁止在正文生成阶段凭空补 Reaction。

---

## 4. SCENE MOTION

所有比赛 Scene，以及重要训练动作 Scene，必须额外生成：

```text
M1 初始位置
M2 第一次移动
M3 对手响应
M4 主角第二次变化
M5 空间改变
M6 球开始移动
M7 对手追赶 / 门将动作
M8 结果
```

足球 Scene 不得只写动作名称。  
禁止：假回撤 → 折返 → 斜塞 → 进球。  
必须写成人怎么动、对手怎么判断、空间何时出现。

---

## 5. CAPACITY BY TURN

```text
3–4 Turns   短 Scene
5–7 Turns   中短 Scene
8–12 Turns  完整中 Scene
13+ Turns   大 Scene
```

不要机械换算固定字数。  
必须判断：当前 Turn 数量是否足以支撑预计正文容量？  
有效变化只有 3–5 个时，禁止要求大体量。

---

## 6. AFTERTASTE FUNCTION

高潮或重要结果后：

```text
AFTERTASTE REQUIRED? YES / NO

Carrier: 门将 / 中卫 / 队友 / 教练 / 主角 / 环境
Function: 刚才结果留下什么残留影响？
Allowed Beat: ...
```

余味必须有功能（判断残留、关系余波），禁止为 Texture 而 Texture。

---

## 7. PART B 白名单模板

正文模型只执行 PART B。  
禁止 PART B 大量重复：不要／禁止／不得／不写／不补／FAIL／DELETE／REJECT。  
这些留在 PART A。

每个 CORE Unit 必须含 `RHYTHM`。

```text
CHAPTER HARD FACTS

SCENE 1

SOURCE ROLE:
A24 / C13 / Bxx

AUTHORIZED READING CHAIN:
T01 ...
T02 ...
T03 ...

SCENE MOTION:
M01 ...
M02 ...

RHYTHM:
起步：中
诱导：慢
误判：稍停
真正动作：突然加快
球送出后：连续
结果落地：短
余味：慢下来

AUTHORIZED DIALOGUE:
...

AUTHORIZED INNER:
仅中卫 1 次，位于 T04

AUTHORIZED REACTION:
...

AFTERTASTE:
...

STOP:
...
```

未授权内容默认不存在。  
EXPECTED NATURAL RANGE 或 CAPACITY: Short／Medium／Long。  
DO NOT PAD TO RANGE.

---

## 8. Stage 5 REFERENCE LOSS AUDIT

正文生成后，将正文回拆：

```text
PROSE-T01
PROSE-T02
...

SOURCE TURNS:
TARGET TURNS:
PROSE TURNS:
```

比较 SOURCE READING CHAIN × TARGET READING CHAIN × ACTUAL PROSE READING CHAIN。

检查：

0. （重大跃迁）源是否有 T0／WHY NOW？正文是否只剩召见表面、桥梁是否替决策人拍板？命中＝`CAUSAL_LOSS`／`REFERENCE_CAUSAL_LOSS`。只改 Audit／执行归属或已授权轻点，禁止发明新伤病／报价。  
0b. （升级或用人决定）删掉解释旁白后，只靠动作、对白和即时反应，读者能否看出决定原因？不能＝`DECISION_EVIDENCE_LOSS`。只补这一段，不加比赛和进球。  
1. 参考 Scene 是不是完整场景？  
2. Target 是否已经压缩？  
3. Prose 是否进一步压缩？  
4. 是否有两到三个 Target Turn 被一句话吃掉？  
5. 是否有必要停顿消失？  
6. 是否有对手误判直接被作者解释替代？  
7. 是否有 Reaction Chain 被写成一句总结？  
8. 是否有 Texture 成为重复模板？  
9. 是否有同一个概念重复解释？  
10. 是否有无新变化的重复动作？  
11. 是否出现 Reference = Scene，Prose = Summary？

Fail 后只允许回到缺失的 TARGET TURN，局部重写对应 Unit。  
禁止增加新剧情、新人物、新系统、新比赛结果。  
禁止整章重生成。

---

## 9. 新错误代码

| 代码 | 定义 |
|------|------|
| `REFERENCE_PROCESS_LOSS` | 参考和 Target 都有完整过程，正文把多个关键 Turn 压成结果摘要 |
| `TURN_COLLAPSE` | 两个以上必要 Turn 被一句说明性句子合并 |
| `CONCEPT_DUPLICATION` / `SYSTEM_CONCEPT_DUPLICATION` | 同一观点／能力原理被换词重复解释 |
| `LOW_CHANGE_PADDING` | Scene 有效变化不足，却靠重复动作、心理、看台、对白扩容 |
| `TEXTURE_TEMPLATE_REPEAT` | 多章重复拍地、摊手、抱、点头、回头等固定 Reaction 模板 |
| `NEGATIVE_PROMPT_COMPRESSION` | PART B 禁项过多，正文模型只做事实最小化输出 |
| `REFERENCE_CAUSAL_LOSS` | 源有 T0／WHY NOW，Target 或正文从召见／签约表面才起 |
| `CAUSAL_GAP` | 重大跃迁没有已授权的「为什么现在」，禁止发明触发器 |
| `CAUSAL_LOSS` | Stage 5：只复制上调形式，或桥梁拍板，或 FORM 连 FUNCTION 一起删 |
| `ENGINE_LOSS` | 参考发动机在，正文只剩 logistics／事件列表 |
| `DRAMA_LOSS` | EVENT 有，HUMAN／DRAMA 链缺失 |
| `RELATIONSHIP_LOSS` | 关系链未落地或全员 NPC 化 |
| `CARRY_OVER_LOSS` | 章间无具体承接 |
| `LOGISTICS_ONLY_SCENE` | 职业球员一天流水账 |
| `FUNCTIONAL_DIALOGUE_OVERLOAD` | 功能对白占比过高 |

与旧码关系：`REFERENCE_REALIZATION_UNDERFILL`／`PROCESS_BEAT_UNDERFILL` 仍有效；新码专门标「阅读过程被压扁」。  
`REACTION_TEMPLATE_REPEAT`（v1.15.9）与 `TEXTURE_TEMPLATE_REPEAT` 同类；审计时两者都可标，修法相同。

---

## 10. SYSTEM SCENE CAP

开箱／发卡／属性／技能绑定／系统奖励：  
同一个系统能力原理只允许显性解释一次。  
后续只能通过画面、数字、体感、下一场实际运用体现。

---

## 11. CHANGE DENSITY CHECK（训练 Scene）

必须回答：

1. 第一次训练动作带来什么变化？  
2. 对手有没有调整？  
3. 调整后有没有不同结果？  
4. 如果没有第二层变化，是否应降低章长？  
5. 是否正在用重复动作填充？  

禁止「跟／继续跟／又跟／再跟」无新变化填充。

---

## 12. SCENE ENGINE / RELATIONSHIP / CARRY-OVER（v1.16.3 · A46）

**顺序：** Process Skeleton → **SCENE ENGINE 块** → Reading Chain → PART B。

### Audit 必填（重要 Scene）

```text
REFERENCE SCENE ENGINE：（须回连续原文，禁只从摘要猜）
TARGET SCENE ENGINE：

RELATIONSHIP CHAIN
R0 起始
R1 …
R4 场景结束后的关系状态

SOCIAL ROLES
SR1｜… 允许：… 禁止升级：…

EVENT CHAIN：E1 …
HUMAN / DRAMA CHAIN：D1 …（必须与 EVENT 并存）

CARRY-OVER（章末）：本章哪件具体事使下一章自然发生
```

### Stage 5 增查

| 代码 | 定义 |
|------|------|
| `ENGINE_LOSS` | 参考有明确发动机，正文只剩事件流程 |
| `DRAMA_LOSS` | 只有 EVENT CHAIN，无 HUMAN／DRAMA CHAIN |
| `RELATIONSHIP_LOSS` | 人物反应全变匿名 NPC，无 R4 微变化 |
| `CARRY_OVER_LOSS` | 应用 CARRY-OVER 却只用「又一天」连接 |
| `LOGISTICS_ONLY_SCENE` | LOGISTICS-ONLY CHECK 第3或4项答不出 |
| `FUNCTIONAL_DIALOGUE_OVERLOAD` | 对白约70%+为教练指令／信息传达 |
| `NPC_LOSS_WARNING` | 连续匿名「有人／老队员」无 continuity |

与 A45 并存：FACT／WHY NOW／Reading Chain 不替代 ENGINE／关系／承接。

Stage 5 另问（不新开错误码）：删掉教练口令和旁白解释句后，读者还能不能从动作和人物反应看懂这一章的变化。看不懂则补动作，不补结论。

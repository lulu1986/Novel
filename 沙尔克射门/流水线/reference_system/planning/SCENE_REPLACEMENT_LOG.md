# SCENE_REPLACEMENT_LOG｜删除 C 完整场景后的替代登记

v1.9 起必须同时有：体量账 + Interaction Type + Interaction Density + Interaction Deficit + Scene Texture + Dialogue Volume。

v1.10 起每个候选/替代场再记：Character Constraint Level、Unlock Needed、Unlock Range、Interaction Gain、Continuity Risk、Future Plot Risk。并附 Character Constraint Ledger。

v1.11 起每个被删 Scene 再记：Scene Form、Scene Function、Form Transferable、Functional Compensation、Compensation Coverage、Character Unlock、Anonymous Functional Role。状态用 DIRECT_MATCH / FUNCTIONALLY_COMPENSATED / UNRESOLVED。

v1.12 起 HIGH Interaction Scene 再记：Source Interaction Beats、Target Interaction Beats、Beat Coverage Ratio、Effective Turns、Information Dump Risk、Interaction Payload Match、Life Interaction Score、Interaction Deficit（Beat 版）。四档 Scene Match。详见 `INTERACTION_BEAT_LEDGER.md`。

---

## 本书第14章｜v1.9 互动重审

C锚定章：C第13章。被删：C13-S1。

### 原场 Interaction Type（C13-S1）

```text
TWO_PERSON_LIFE_INTERACTION 35%
TWO_PERSON_DIALOGUE 25%
EXTERNAL_FEEDBACK 20%
PUBLIC_OPINION 15%
TIME_PROGRESSION 5%
```

Texture：生活感 + 轻松/小冲突 + 外部热闹。  
Density：对白交换约 12；观点变化 2；阻力 3；反应 6；情绪变化 2；外部反馈 8。  
Complexity：L4。Dialogue Exchange ≥ 8。高互动。

### 当前替代（v1.8 指令，体量账保留对照）

| 场 | Interaction Type | Texture | 互动交换 | 预计字 | 互动？ |
|---|---|---|---:|---:|---|
| 门卫记本 | PROFESSIONAL_PROCESS + SOLO_ACTION | 安静职业 | 0 | 200 | 否 |
| 更衣室分背心 | PROFESSIONAL_PROCESS + SOLO_ACTION | 安静职业 | 0 | 350 | 否 |
| 办公室判断 | TWO_PERSON_PROFESSIONAL_INTERACTION + CONFLICT_DIALOGUE + DECISION_SCENE | 职业感/争论 | 5 | 590 | 是 |

Dialogue Volume Forecast（办公室）：有效对白交换 5 轮；对白实质段约 6；动作穿插 4；态度变化 2；预计正文约 400 字对白+动作。Beat 条数不是字数。

互动正文约 590 / 替代合计 1140 ≈ **52%**。高互动场要求 ≥ 60%。`互动密度不足`

Scene Texture：原场生活+外部热闹；替代几乎全是安静职业流程 + 一场内部争论。`Scene Texture严重失配`

### Interaction Deficit Ledger

| 原功能 | 原强度 | 当前替代 | 状态 |
|---|---:|---|---|
| 双人生活互动 | 高 | 无 | ❌ |
| 双人对白来回 | 高 | 洛伦索+助理职业对谈 | 🟡 部分（类型偏职业，轮次偏少） |
| 观点差 | 中高 | 办公室有 | ✅ |
| 外部反馈 | 高 | 无合法传播源，未补 | ❌ |
| 多观点反应 | 高 | 无 | ❌ |
| 第三方反应（非教练组） | 高 | 无 | ❌ |
| 时间推进 | 中 | 有 | ✅ |
| 职业流程 | 低 | 门卫+背心+摊纸 | ⚠️ 过量 |

门卫本、分背心：只能算 PROFESSIONAL_PROCESS 连接。**不能再当高质量替代。** v1.8 把它们计入「替代完成」作废。

### 本轮 A/B/C/D/E 互动型候选（前50）

1.  
来源：C  
章节：14  
Scene ID：C14-S2  
Interaction Type：TEAMMATE_INTERACTION / THIRD_PARTY_REACTION  
可迁移功能：队友误判主角懒、电话短互动  
预计实质段：6｜预计字：280｜互动交换：4｜独立 Scene：是  
状态：❌ 不用。抢第15章集合/到场误判。

2.  
来源：C  
章节：16  
Scene ID：C16-S2  
Interaction Type：TWO_PERSON_LIFE_INTERACTION / FAMILY_INTERACTION  
可迁移功能：前辈拉进生活场景  
预计实质段：8｜预计字：400｜互动交换：8  
状态：❌ 不用。夫妻链、女主风险、阶段偏赛前。

3.  
来源：C  
章节：11  
Scene ID：C11-S5  
Interaction Type：COACH_STAFF_INTERACTION  
可迁移功能：教练组看材料内部评价  
预计实质段：5｜预计字：250｜互动交换：4  
状态：🟡 与现有办公室同类型，可加密度，**不补缺的类型**。

4.  
来源：E  
章节：17  
Scene ID：E17-S1  
Interaction Type：TEAMMATE_INTERACTION / THIRD_PARTY_REACTION  
可迁移功能：队友找第三人看回放，观点不一样  
预计实质段：7｜预计字：350｜互动交换：6  
状态：❌ 不用。需要队友+分析师；后接广告女主。

5.  
来源：E  
章节：1  
Scene ID：E01-S1  
Interaction Type：PUBLIC_OPINION / EXTERNAL_FEEDBACK  
可迁移功能：论坛/解说多观点  
预计实质段：8｜预计字：400｜互动交换：多帖  
状态：❌ 不用。无合法传播源；高辨识。

6.  
来源：D  
章节：9  
Scene ID：D09 网上视频  
Interaction Type：EXTERNAL_FEEDBACK  
可迁移功能：外部开始传主角  
状态：❌ 不用。本书无视频源。

7.  
来源：E  
章节：7  
Scene ID：更衣室瓦尔迪闲聊  
Interaction Type：TEAMMATE_INTERACTION / TWO_PERSON_LIFE_INTERACTION  
可迁移功能：更衣室生活口吻  
状态：❌ 不用。白名单无该队友；近集合。

8.  
来源：B  
章节：前50 更衣室/队友  
Interaction Type：TEAMMATE_INTERACTION  
状态：❌ 多用在比赛章，本清晨无合法在场队友。

9.  
来源：已有角色解锁  
Scene：门卫与洛伦索短对白  
Interaction Type：TWO_PERSON_PROFESSIONAL_INTERACTION（弱生活）  
可迁移功能：门口两句来回，不是记本  
预计实质段：3｜预计字：150｜互动交换：2  
状态：🟡 须批准「门卫开口」。仍补不了 EXTERNAL / 多观点。

10.  
来源：Character Expansion Proposal  
Scene：匿名器材工作人员与助理交接背心  
Interaction Type：TWO_PERSON_PROFESSIONAL_INTERACTION / 弱 LIFE  
可迁移功能：更衣室有第二张嘴，背心从单人流程变成短互动  
预计实质段：5｜预计字：280｜互动交换：4  
状态：🟡 须批准匿名角色。不能起名、不能给重要评价。仍补不了 EXTERNAL / PUBLIC_OPINION。

### Character Availability

```text
互动替代失败原因：
当前角色白名单过窄。
本清晨只允许林浩、洛伦索、助理；门卫规定不说话。
生活互动、队友反应、外部多观点在现有名单下找不到合法承载人。
```

Character Expansion Proposal（未批准，不得写进正文）：

- 允许门卫开口 1—2 轮短对白，不记名字。
- 允许一名匿名器材/青训工作人员，只交接装备，不评价林浩。
- 不允许纳乔/其他青年队员提前到场（抢第15章）。
- 不允许食堂师傅再出场（抢餐厅）。
- 不允许记者、论坛、视频。

即便批准前两项：EXTERNAL_FEEDBACK、PUBLIC_OPINION 仍可能 ❌。须再找队内第三种声音，或把外部反馈推迟到有合法信息源的章。

### 最终状态

核心互动仍有 ❌。  
v1.8「替代完成」作废。  
**不生成、不沿用第14章最终执行区写正文。**

---

## 本书第14章｜v1.10 人物约束审查

触发：被删 C13-S1 高互动；核心项仍 ❌；门卫在场被禁言；Deep Library 有同类型场因白名单无法用；只能靠流程填字。

### Character Constraint Ledger

| 人物 | 当前状态 | 限制级别 | 缺口 | 是否建议解锁 | 解锁范围 |
|---|---|---|---|---|---|
| 林浩 | 在场 | 无 | SOLO | 已承担 | 清晨空门 |
| 洛伦索 | 在场 | 无 | COACH | 已承担 | 再发现+办公室 |
| 助理 | 在场 | 无 | COACH | 已承担 | 可略扩工作口吻 |
| 门卫 | 在场，不说话 | BEHAVIOR_LOCK | THIRD_PARTY_REACTION | 是 | 1—3句；不夸天才；不评球 |
| 纳乔等队友 | 不在场 | 抢第15章视同 HARD | TEAM / LIFE | 否 | — |
| 记者/论坛 | 不在场 | HARD_LOCK | PUBLIC | 否 | — |
| 家里电话 | 不在场 | SOFT_LOCK | LIFE | NOT_SELECTED | 拼接感；主线弱 |

### 候选人物检查（门卫短互动）

```text
Required Characters: 门卫 + 洛伦索（或门卫独白对林浩不在场的反应）
Current Available Characters: 门卫已在场
Character Conflict: 仅「不说话」临时限制
Unlock Needed: 是
Unlock Range: 1—3句第三方日常反应
Unlock Cost: Low
Interaction Gain: High（补 THIRD_PARTY；仍补不满 PUBLIC）
Continuity Risk: 低
Future Plot Risk: 低
Character Constraint Level: BEHAVIOR_LOCK
```

### 下一轮替代方向（尚未执行，不生成最终执行区）

| 场 | 处理 | Unlock Needed | Interaction Gain |
|---|---|---|---|
| 清晨空门 | 保留 | 无 | SOLO |
| 洛伦索再发现 | 保留 | 无 | 观察升级 |
| 办公室 COACH | 保留；加厚阻力（C14-S1 / E08-S1 / B36-S1） | 无 | High（职业争论） |
| 门卫记本 | 删除或大幅压缩纯流程 | 是，改 THIRD_PARTY | High（相对记本） |
| 数背心 | 删除或大幅压缩纯流程 | 否 | 不作为替代 |
| 家里电话 | 不用 | NOT_SELECTED | — |

PUBLIC / 多观点：门卫解锁后仍可能 ❌。不得用门卫一句话结案。可推迟到有合法信息源的章。

**最终状态：** Character Constraint Review 已做。门卫建议部分解锁，尚未写入新执行区。核心 LIFE / PUBLIC 未完全补回。**不生成第14章最终执行区。**

---

## 本书第14章｜v1.11 形式/功能补偿（规划，未写执行区）

### C13-S1 Form vs Function

```text
FORM: 蒿家夫妻、电脑发帖、论坛评论、进名单喷茶
FUNCTION: 双人生活、双人对白、不同观点、第三方注意、外部反馈、多观点、信息升级、结果变化
Form Transferable: 论坛/记者/夫妻/蒿 = 否 → PUBLIC FORM_NOT_TRANSFERABLE；家庭电话 NOT_SELECTED
```

### Character Unlock

门卫 BEHAVIOR_LOCK → 建议 1—3 句。  
Anonymous Functional Role：匿名早班工作人员（不起名，只与门卫短互动）。  
家里电话：NOT_SELECTED。

### Compensation Coverage

| 原阅读功能 | 替代位置 | 状态 |
|---|---|---|
| 双人生活互动 | 门卫+匿名早班 | 🟡 规划未进指令 |
| 不同观点 | 门卫 vs 工作人员 | 🟡 规划未进指令 |
| 第三方注意 | 门卫 | 🟡 规划未进指令 |
| 信息升级 | 洛伦索亲眼确认 | ✅ DIRECT 结构 |
| 职业结果变化 | 办公室抽页盯着 | ✅ DIRECT_MATCH |
| 多观点热闹（论坛） | 工作人员一小部分 + 教练组；不声称全补 | 🟡 FUNCTIONALLY_COMPENSATED 上限 / 未落地 |
| 论坛 FORM / 夫妻 FORM | — | FORM_NOT_TRANSFERABLE，不搜同 FORM |

分背心、记本：CLUB_PROCESS，不计入 C13-S1 互动替代量。

**最终状态：** 补偿方案已写入 `流水线/logs/指令_第14章_天亮他还在射_逐段.md`（MASTER v1.11）。记本/数背心不再计入 C13-S1 互动替代。门卫短对白 + 匿名早班已进执行区。家里电话仍不用。正文旧第十四章仍作废，待按新执行区另写。

---

## 本书第15章｜v1.11

C锚定章：C第14章。被删 FORM：室友电话。

```text
FORM: 打电话、听筒里在吃饭、旧室友因懒被遣散
FUNCTION: 队友担心、误判懒惰、集合前互动、时间压力
Form Transferable: 电话 = 否（正文无人互留号码）
```

补偿：纳乔问匿名队员「林浩呢」→ 宿舍 vs 餐厅还坐着。GROW-120。

其余 C14（吃饭、迟到、不罚、对抗、最后几分钟）DIRECT。  
C14-S1 办公室推分组：第14章已用，本章不重复，只升级为场边「最后几分钟」。  
C15 念名单：不迁，抢第16章。

**最终状态：** 已写入 `流水线/logs/指令_第15章_别练得太狠_逐段.md`。

---

## 本书第16章｜v1.11

C锚定章：C第15章。被删 FORM：三十二人离队；C16蒿家晚饭（功能补偿，不整章跟C16）。

```text
C15 离队／学徒：FORM 否。FUNCTION：没念到的脸、等待最后一名 → 场 3 DIRECT（无离队）
C16 蒿家：FORM 否。FUNCTION：前辈叮嘱 → 武磊走廊 🟡 FUNCTIONALLY_COMPENSATED
黄背心对抗／下午停训：留给第17章
```

**最终状态：** 已写入 `流水线/logs/指令_第16章_最后一个名字_逐段.md`。

---

## 本书第21章｜v1.12 Interaction Beat 审查

C锚定：C28-S1 家庭电话（FORM 保留）。B15 报纸为辅。

### Scene 1 电话

| 字段 | 值 |
|---|---|
| Source Interaction Beats | 10 |
| Target Interaction Beats | 13（v1.11 旧版为 5，已作废） |
| Beat Coverage Ratio | 1.30 |
| Effective Turns | Source 6 / Target 7 |
| Information Dump Risk | NO |
| Interaction Payload Match | ✅ |
| Life Interaction Score | 11 / 12 |
| Scene Match | ✅ FULL_DIRECT_MATCH |

v1.12.3：C28-S2 HIGH Payload 删除后由 Scene 3 补 6 Units。C28-S3 对比不补偿。执行区 94 段。`CHAPTER_PAYLOAD_COLLAPSE` = NO。

### Scene 4 报纸

甜→压成立。不扩写。

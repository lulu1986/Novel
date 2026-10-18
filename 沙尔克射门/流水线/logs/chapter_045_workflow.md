# chapter_045_workflow.md

> 章：第四十五章 · 周末还有一场  
> 规则：MASTER v1.13.7。正文模型只读 `指令_第44至45章_最终执行区.md`。S0A.01 和 S4.02 的字数不得再当作依据。审计包在本文件末尾。

## CURRENT VERSION TABLE

| Stage | Current | STATUS | LOCKED |
|---|---|---|---|
| 0A | S0A.02 | PASS | YES |
| 0B | S0B.02 | PASS | YES |
| 1 | S1.02 | PASS | YES |
| 2 | S2.03 | PASS | YES |
| 3 | S3.03 | PASS | YES |
| 4 | S4.04 | PASS | YES |
| 5 | — | PENDING | — |

## S0A.01

上章计划结尾：训练解散，林浩和纳乔离开训练场，还没进食堂。若第 44 章正文结尾不同，追加 S0A.02。

## S0B.01

| 项 | 内容 | 来源 |
|---|---|---|
| 功能 | 看见周末还有一场青年队比赛。饭桌上把昨天那个球的功劳说开，不升队 | 第 44 章吹停句「周末照常比赛」；大纲无签约 |
| 公告 | 有日期和开球时间，没有对手队名 | 本书青年赛此前不新起队名。星期六下午四点是本章为了公告能被念出来而写的具体时间，大纲无此行，可改 |
| 禁 | 无报道、无武磊、无论坛、不再问近角、不把第 43 章整场复述一遍 | 近章已交 |

## S1.01–S4.01

场面是公告、食堂、宿舍，不是比赛。参考层次是赛后队友一句和日常收束，不搬一线队报道。

对白三句：纳乔念时间，林浩应周末会到，丹尼尔和纳乔把拉球和推射各说一半。中间有吃饭，避免问答回声。

Target 1500–1900。Stage 4 PASS。

Stage 5 前不更新全局账本。

## S0A.02

第 44 章现行计划结尾：对抗三比零，轻松活动后离开训练场，没有进食堂。第 45 章从第二天早晨写起。若第 44 章正文结尾不同，再追加 S0A.03。

## S0B.02

> SUPERSEDES S0B.01 的饭桌复盘和宿舍。那些没有参考过程。

| 项 | 内容 | 来源 |
|---|---|---|
| 功能 | 看见下场青年队比赛的时间，然后吃早餐去训练 | 比赛仍在青年队：第 41–43 章；早餐过程：参考 |
| 公告 | 星期六下午四点，主场，无队名 | 时间是为了栏上有一行可看的字。大纲没有这一行，可改。只许一行，不许扩成一场 |
| 禁 | 无报道、无武磊、不复盘第 43 章那脚 | 近章已交 |

## S1.02

三个候选：

| 候选 | Span | 过程 | 不用／用 |
|---|---|---|---|
| C8 | L1687–1713 | 一线队餐厅，蒿俊闵发午餐、留电话 | 不用。一线队和校友饭局 |
| C31 | L6754–6784 | 午饭时电话夸球，接着上车去家里吃 | 不用。升一线队的话，和本章功能相反 |
| C33 | L7086–7094 | 室友已经起了，一起去食堂，面包和牛奶，吃完按点走 | 用。做 PRIMARY |

C33 后面 L7092 起是热身、点名对手、大巴。那些不进本章。主源停在 L7094。

SECONDARY：NONE。公告是几十字用户硬事实，不配一场辅源。

容量大约 500–800 字。原目标 1500–1900 标 TARGET_VOLUME_REFERENCE_MISMATCH，已降字数。

## S2.02

MODE B。

- U01 公告：USER-FACT，过渡，几十字。不是主体。
- U02 早餐：REF-ADAPT，C33 L7086–7094。纳乔替换室友。面包和牛奶保留。催他按点走：参考里「赶紧收拾，八点半的训练少不了」，FRAME，不是逐句搬。
- 删：功劳对半、宿舍、窗外、另一道菜。

覆盖：早餐这场的过程 Beat（人在、坐下、吃、离开）都来自 C33，约 80%。公告不计入参考覆盖，也不算无参考主体。

Target：500–800。

## S3.02

Model View：执行区第四十五章。U02 有 SOURCE BOUNDARY。

## S4.02

早餐有连续主源，覆盖约 80%，过普通生活 70% 的线。公告是允许的短用户事实。Bridge 只有坐下和拿早餐。字数已降。汇总 PASS。

Stage 5 前不更新全局账本。Ledger 仍是 PLANNED。

## AUDIT｜REFERENCE USAGE LEDGER（PLANNED）

| 字段 | U01 | U02 |
|---|---|---|
| SCENE ROLE | 过渡 | 主体 |
| PRIMARY | NONE（短 USER-FACT） | C33 L7086–7094 |
| SECONDARY | NONE | NONE |
| SUPPORT | NONE | NONE |
| FUNCTION | 信息一行 | Process + 生活动作 |
| MAPPING | USER-FACT | REF-ADAPT |
| TARGET COVERAGE | 星期六下午四点，主场，无队名 | 人已经在，面包牛奶，吃完按点离开 |
| NON-REFERENCE | 整段就是这一行事实 | 坐下、拿自己那份：BRIDGE |
| COVERAGE | 不适用（不是主体） | 80% |
| RISK | LOW | LOW |

## CHAPTER REFERENCE SUMMARY

主体 Unit：1。辅助：0。过渡：1。

高覆盖：1。中：0。低：0。无参考主体：0。

A：0。B：0。C：1 个主源（第 33 章）。D：0。E：0。

Primary：1。Secondary：0。

Core Reference Coverage：约 80%（只算早餐这场）。

Bridge Load：约 15%。

User-Fact Load：公告一行。

Reference Coverage Risk：LOW。

Target Volume Risk：LOW。字数已降到 500–800。

结论：PASS。

> 上面 S4.02 的 80% 和 500–800 字，在 v1.13.7 下作废。早餐原文只有几段，350–550 字要靠添动作才写得满。以下 TRACE PACK 取代它。状态仍是 PLANNED。

## S2.03–S4.03

见下面的 REFERENCE TRACE PACK。Model View 的早餐改为 220–320 字，全章 300–420 字。S4.03 结论 PASS。

# REFERENCE TRACE PACK（PLANNED）

## A. CHAPTER REFERENCE PLAN

章节：第四十五章

章节主体功能：看见下场青年队比赛的时间，吃完早餐去训练。

Scene ID：S01
Scene Role：TRANSITION
Target Function：公告栏上有一行时间。
Target Process Needed：路过 → 看见星期六下午四点、主场 → 继续走。
Target Interaction Needed：无
Target Reaction Needed：无
Target Rhythm Needed：一两句。
Target Capacity：LOW
Reference Priority：无。这是用户硬事实，不假装有参考。

Scene ID：S02
Scene Role：CORE
Target Function：和队友吃面包、牛奶，按点离开。
Target Process Needed：人已经起来 → 一起去食堂 → 面包和牛奶 → 吃完按点走。
Target Interaction Needed：低。一句催。
Target Reaction Needed：无
Target Rhythm Needed：两三句写完吃和走。
Target Capacity：LOW
Reference Priority：C

## B. SOURCE CANDIDATE REVIEW

S01 不是 CORE，不配三个候选。它只有一行字。

## Scene S02 Candidate Review

### Candidate 1

来源：C《满级传球》第 8 章
原文范围：从被人拉去坐下吃饭开始，到吃完拿包去找教练结束。
Scene Span：一场一线队餐厅。
Source Function：老乡发午餐、留电话。
Source Process：P01 坐下 → P02 接过午餐 → P03 吃完 → P04 留下号码后对方去上课 → P05 下楼找教练。
Source Interaction：高
Source Reaction：对方要走
Source Rhythm：吃是概括，话多。
Source Capacity：MEDIUM
Compatibility：LOW
Reject Reason：一线队餐厅和校友，本章不升队。

### Candidate 2

来源：C《满级传球》第 31 章
原文范围：从中午接到电话开始，到车上谈一线队结束。
Scene Span：不是食堂过程，是电话和上车。
Source Function：被人夸、被说可以上一线队。
Source Process：P01 接到电话 → P02 夸上一场 → P03 约去家里吃饭 → P04 车上谈一线队。
Source Interaction：高
Source Reaction：推辞运气
Source Rhythm：对话长。
Source Capacity：MEDIUM
Compatibility：LOW
Reject Reason：功能相反，会写出升队。

### Candidate 3

来源：C《满级传球》第 33 章
原文范围：从室友已经在刷牙、催他收拾开始，到两人吃完面包牛奶、按点赶到训练场结束。热身和点对手队名不在这段里。
Scene Span：L7078–7090。大约五步。
Source Function：比赛日早晨不加练，一起吃完就走。
Source Process：
P01 室友已经起来，笑他没早起
P02 他说今天有比赛，不能练脱力
P03 室友催他收拾，训练点不能迟到
P04 两人去食堂
P05 早餐是面包和牛奶
P06 吃完，按点去训练场
Source Interaction：低，两句招呼。
Source Reaction：无
Source Rhythm：短对话，然后两三句吃完就走。
Source Capacity：LOW。大约 220–320 字。
Compatibility：MEDIUM。吃饭的过程能用。比赛日理由不能用，因为本章早晨不是比赛日。
Select Reason：这是一段连续的早餐，不是一句「去吃饭」。

最终选择：
PRIMARY SOURCE：Candidate 3
SECONDARY SOURCE：NONE
SUPPORT SOURCE：NONE

为什么：前两个候选会把一线队写进来。第 33 章的早餐够短，也够完整。比赛日那句删掉以后，吃和走还在。

## C. SELECTED SOURCE SPANS

### S01

PRIMARY SOURCE：NONE
Span：无
这是一行用户事实，角色是 TRANSITION。

### PRIMARY SOURCE S02

书：C《满级传球》
章节：第 33 章
Scene：赛前早餐
Span Start：室友已经起来，催他收拾
Span End：吃完面包和牛奶，按点往训练场走
热身、对手队名、大巴：HOLD，不进本章。

合法保留：
- P03 催他，训练点快到了（意思，不搬原句）
- P04 一起去食堂
- P05 面包和牛奶
- P06 吃完按点离开

替换：
- 室友 → 纳乔

删除：
- P01 的玩笑原话
- P02 今天有比赛所以不早起。本章不是比赛日早晨

HOLD：
- L7092 之后的热身和对手段

Source Capacity：LOW
Source Rhythm Pattern：一句催 → 去食堂、吃、离开写成两三句

## D. SOURCE → TARGET PROCESS MAP

S01

| Target Beat | 本章内容 | Origin | Source |
|---|---|---|---|
| T01 | 公告栏写着星期六下午四点，主场 | USER-FACT | 大纲没有这一行。只保留一行，时间可改 |

S02

| Target Beat | 本章内容 | Origin | Source |
|---|---|---|---|
| T02 | 纳乔已经起来，两人去食堂 | REF-ADAPT | C33 P04，人已经在来自 P01 |
| T03 | 早餐是面包和牛奶，吃完 | REF-ADAPT | C33 P05–P06 |
| T04 | 纳乔催他按点走 | REF-ADAPT | C33 P03 |

坐下不单列。它没有新的阅读变化。

# NON-REFERENCE CONTENT

USER-FACT-01：公告栏那一行时间。整段大约 60–100 字，自己成不了一场主体。

BRIDGE：坐下，含在吃饭里，不另写。

没有宿舍、窗外、另一道菜。不标 BRIDGE_OVERLOAD_FAIL。

## E. REFERENCE USAGE LEDGER

### U01

SCENE ROLE：TRANSITION
PRIMARY REFERENCE：NONE
SECONDARY：NONE
SUPPORT：NONE
REFERENCE FUNCTIONS：无
MAPPING TYPE：USER-FACT
REFERENCE-BACKED BEATS：无
USER-FACT BEATS：T01
BRIDGE BEATS：看完继续走，不另算阅读变化
NON-REFERENCE CONTENT：整段就是这一行
CORE COVERAGE：不算主体
计算依据：角色不是 CORE。字数 60–100。若扩成讨论首发或复盘，就变成无参考主体，不得通过。
RHYTHM COVERAGE：不适用
CAPACITY MATCH：GOOD
COVERAGE RISK：LOW
NOTES：允许留下，因为它不承担这一章的重量。

### U02

SCENE ROLE：CORE
PRIMARY REFERENCE：C 第 33 章，从催收拾到吃完按点走
SECONDARY：NONE
SUPPORT：NONE
REFERENCE FUNCTIONS：Process、生活动作、一句互动
MAPPING TYPE：REF-ADAPT
REFERENCE-BACKED BEATS：T02–T04
USER-FACT BEATS：无
BRIDGE BEATS：无
NON-REFERENCE CONTENT：无
CORE COVERAGE：高
计算依据：3 个有效变化，3 个都来自这段早餐。没有把拿面包、喝牛奶拆成额外的拍。
RHYTHM COVERAGE：高。两三句写完。
CAPACITY MATCH：GOOD（按降字数之后）
COVERAGE RISK：LOW
NOTES：220–320 字。上一版 350–550 字会逼出原文没有的动作。

低于 70% 的 Unit：无。U01 不是 CORE。

## F. CAPACITY / VOLUME CHECK

### U01

Reference Process Beats：0
Estimated Legal Prose Capacity：约 60–100 字
Stage 3 Target Volume：60–100 字
Verdict：PASS
Reason：一行事实。上一版上限 150 字，容易多写一句讨论。收到 100 字。

### U02

Reference Process Beats：3
Interaction Load：LOW
Reaction Load：LOW
Rhythm Load：LOW
Estimated Legal Prose Capacity：约 220–320 字
Stage 3 Target Volume：220–320 字
Verdict：PASS
Reason：原文从起身到吃完只有几段。350–550 字对不上。
Recommended Adjustment：已从 350–550 降到 220–320。

### 整章

Chapter Target Volume：300–420
Estimated Legal Reference Capacity：220–320
User-Fact Capacity：60–100
Bridge Capacity：含在吃饭里
Total Legal Capacity：300–420
Verdict：PASS

上一版 500–800 是 TARGET_VOLUME_REFERENCE_MISMATCH，已经改掉。

## G. CHAPTER REFERENCE SUMMARY

章节：第四十五章
CORE Scene 数：1
SUPPORT Scene 数：0
TRANSITION Scene 数：1
PRIMARY SOURCE 数：1
SECONDARY SOURCE 数：0
SUPPORT SOURCE 数：0
主要参考书：
A：0
C：1（第 33 章早餐）
其他：0
高覆盖 Unit：U02
中覆盖 Unit：无
低覆盖 Unit：无
无参考 CORE Unit：NONE
Core Reference Coverage：早餐 3 个有效变化都来自 C33
Rhythm Coverage：催一句，吃和走两三句
Interaction Coverage：原文两句招呼里，留下催训练点这一句
Bridge Load：没有单独的桥
User-Fact Load：公告一行
AI-Free Core：NONE
Reference Fragmentation Risk：LOW
Target Volume Risk：LOW（降字数之后）
整体判断：PASS

## H. STAGE 4 REFERENCE VERDICT

Reference Source Complete：PASS（早餐有连续范围；公告写明没有来源）
Candidate Search Complete：PASS（早餐 3 个候选）
Source Span Traceable：PASS
Source → Target Map Complete：PASS
Usage Ledger Complete：PASS
Core Coverage：PASS
Capacity / Volume：PASS（已降字数）
Bridge Load：PASS
AI-Free Core：PASS
Rhythm Mapping：PASS
Final：STAGE 4 PASS

若把 U02 恢复到 350–550 字且不加新的参考段，Capacity / Volume 为 FAIL。现行执行区用的是降过的字数。

## S4.04

v1.13.8：TRACE PACK 仍留在本文件。六块审计已写入 `指令_第44至45章_最终执行区.md` 的 PART A。PART B 没有改。本阶段 PASS。账本仍是 PLANNED。

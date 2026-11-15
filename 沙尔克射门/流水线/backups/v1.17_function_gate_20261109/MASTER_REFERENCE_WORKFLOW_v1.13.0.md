# MASTER_REFERENCE_WORKFLOW｜足球网文参考选择与逐段指令生成总规则
版本：v1.13.0（规则归一化＋Stage 边界重构）
适用范围：本书第12章开始
本文件取代 v1.12.24 的执行口径。v1.2 至 v1.12.24 文件保留不改，只作历史。

> **v1.16.2 因果发动机（A45 · 选材／Audit Owner＝本文件）**  
> 重大状态跃迁在 Stage 1–2 必须填 `## CAUSAL TRIGGER / WHY NOW`：①REFERENCE WHY NOW ②TARGET EQUIVALENT ③CAUSAL FUNCTION（去人名队名伤员合同后的推动力）④GAP STATUS＝PASS／ADAPT／HOLD／CAUSAL GAP。  
> FORM 不可迁 ≠ FUNCTION 可删。信息桥梁 ≠ 决策来源 ≠ 触发来源。PRIMARY 只覆盖召见／报道／签约本体时，另记 CAUSAL REF（更早章或另一参考的发动机）。`CAUSAL_GAP` 不得出 Final Execution；不得为补原因发明伤病、报价、新管理层。T0 格式 inherit Schema。CAUSAL LOCK inherit Execution Master。
>
> **填表（重大跃迁 Stage 1–2 必填）**
> ```text
> ## CAUSAL TRIGGER / WHY NOW
> PRIMARY SCENE REF：
> CAUSAL REF：
> SCENE FUNCTION：怎么发生
> CAUSAL FUNCTION：为什么现在发生
> REFERENCE WHY NOW：
> TARGET EQUIVALENT：
> GAP STATUS：PASS / ADAPT / HOLD / CAUSAL GAP
> BRIDGE SOURCE：
> DECISION SOURCE：
> TRIGGER SOURCE：
> T0 归属：前章 / 本章轻点 / HOLD 章号
> REF START STATE：
> REF EVIDENCE：
> REF END STATE：
> TARGET END STATE：
> OUTCOME：PASS / OUTCOME GAP
> ```
> 场景相似不够。REF END STATE 明显高于 TARGET END STATE，必须标 OUTCOME GAP。过程可以借，匹配不算成功，目标结局不得抬高。
>
> **Promotion Gate（只在身份、机会或地位升级时填，挂在同一张因果表上）**
> ```text
> EVIDENCE：已发生的具体表现（章号）
> DECISION KNOWLEDGE：谁看见了哪一件
> NEED：球队为什么现在要决定
> COMPARISON：相对其他人的具体差别
> GATE：PASS / CAUSAL INSUFFICIENT
> ```
> 禁止用「表现不错／潜力很大／进步明显」代替证据。同一目标连续几章时，另写本章新证据、谁看见、判断变成什么、够不够推下一章。只重复同一展示且判断没变＝EVIDENCE STAGNATION。
> 两码都在 Final Execution 之前判。先在已授权事件里补动作、反应和因果。仍不够＝需修改上游大纲，不得定稿。不得新增正式比赛、进球、系统奖励、伤病、转会。已有硬事实不改。细则 A48。
>
> 禁止因参考 FORM 不可迁就把因果功能一起删除。只能用目标故事已有或用户授权的事实重建 TRIGGER。
>
> **v1.16.3 场景发动机（A46 · Audit Owner＝本文件）**  
> 重要 Scene 在 Process Skeleton **之后**、Reading Chain **之前**填 REFERENCE／TARGET **SCENE ENGINE**、**RELATIONSHIP CHAIN**、**SOCIAL ROLES**、**EVENT＋HUMAN CHAIN**；章末 **CARRY-OVER**。PART B 用 LOCKED／FREE 对白栏。禁止无授权仇恨／陷害。FORM 不迁 ≠ ENGINE 可删。字段 inherit `READING_CHAIN_SCHEMA_v1.16.md` §12；执行 inherit EXECUTION_MASTER。
>
> **v1.16.0 执行声明（最高优先，先读这一段）**
> Cursor 流程第一步先读 `ACTIVE_PIPELINE_MANIFEST.md`。禁止按文件名判断哪个版本更新。
> 当前执行只认 Manifest 列出的现行文件，不再以「新增 PATCH」方式叠规则：
> - `MASTER_TABLES_v1.13.0.md`（内部 v1.17）：仲裁表 A1–A49、术语表、Stage 职责矩阵（0A–5）、MODE 审计矩阵、出口闸门矩阵、章工作流格式、Model／Audit 两份视图、Supersession Register、Open Items
> - `READING_CHAIN_SCHEMA_v1.16.md`：SOURCE／TARGET READING CHAIN、EFFECTIVE TURN、T0、SCENE ENGINE §12、LOSS AUDIT
> - `FOOTBALL_WEBNOVEL_EXECUTION_MASTER_v1.15.md`（内部 v1.17）：正文执行＋CAUSAL LOCK＋SCENE ENGINE＋Capacity Gate 之后的 PART B
> - `REFERENCE_REGISTRY.md`：唯一参考书登记表
> **与母表冲突时，以母表 A49 和本文件六步为准。** 旧 0–90 节已移出，不继续执行。§83–§87 也不再当现行。
>
> **Rule Owner（Manifest）：** 参考选择／Scene 分析／Function Recovery＝本文件。Pipeline Gate＝MASTER_TABLES。正文＝EXECUTION_MASTER。Reading Chain 字段格式＝`READING_CHAIN_SCHEMA_v1.16.md`。字数＝Tables A3／A44，此处不另定最低字数。
> 旧 PATCH_* 与旧 MASTER_REFERENCE_WORKFLOW_v1.2–v1.12.24 已移出现行目录，历史只在 Git。禁止再读 PATCH 文件。
冻结范围：第1—11章
维护原则：选场问题优先改本文件；阶段／Fail 改 MASTER_TABLES；正文问题改 EXECUTION_MASTER。记一笔到 `WORKFLOW_CHANGELOG_v1.13.0.md`。禁止新开 PATCH。

---

# 现行容量层级（v1.16 · 覆盖本文件旧比例门槛）

**Effective Turn / Reading Chain ＞ Scene Replacement Ratio ＞ Word Forecast**

Scene Replacement Ratio、Paragraph Coverage、Word Volume、Chapter Volume **只做 Stage 2 风险提示**，不得覆盖 EFFECTIVE TURN CAPACITY（母表 A44）。

- Turn 不够：降容量档，禁止为比例／字数补低信息内容。
- 重要场景若低于原参考阅读重量：必须检查是否存在 Reading Process Loss。
- 若 Target Reading Chain 已完整：允许替代比例低于 1.0，也允许低于 0.8，不得为了比例灌水。
- 「体量不足必须继续搜索／真实覆盖率不达标不得进入最终执行区」不再作为硬闸门。

新开指令只走下面六步，不再走 0A、0B、MATCH-0 那一套。正文执行内部步骤叫 **E1–E9**，见 EXECUTION_MASTER。禁止把 E5 当成 Pipeline Stage 5。平常章不填文首那张因果大表。只有召见、签约、进一线队、换帅才填。

# v1.17｜新开指令的六步（覆盖「只标功能层就能进执行区」）

已发出的第48–57章执行区不回炉。从第58章起，新开 Final Execution 按这六步。作者大纲和已写正文里的硬事实优先。参考小说只提供这段怎么推进。比分、进球数、助攻数认母表 A30，不在这里另定。

1. **Scene Search。** 用四项找场景，不拿章标签当结论。  
   - Form：场面形态，例如训练、更衣室、替补席、贴人。  
   - Function：这一段在叙事上做什么。  
   - Beat：连续动作，谁把球给谁、谁挡住、球去了哪。  
   - Payload：能迁到本章的事实，以及必须删掉的结果。  
   每一类场面，一条因果对得上的连续原文就够。主题相近、动作对不上的，记一笔后停。不要求同一类凑满三个。  
   一整场不能只交进球这一类。一线队比赛先走下面「一场检索清单」，清单没填完，不得写 PART B。  
   原场景的事实不能用时，先跑 `流水线/function_search.py`。它只查 Deep Scene Library 里已经写明的 `core_function` 和 `map_engine.py` 里登记过的片段，不发明功能标签。jsonl 里功能仍是「无」的段不进这次检索。命中只说明字段里有这几个字，必须打开原文再决定用不用。候选不采用，要写下 scene_id、行号和原因。没跑检索就写「无对应原文」＝`NARRATIVE_MAP_MISSING`。
2. **Reference Reading。** 打开原文，读入选的连续段。中间夹着不能用的解说，写下跳过的段落号和原因。没读到连续段，这个候选停。没读原文就写入选＝`REFERENCE_UNREAD`。
3. **Narrative Map。** 每一段记下：原文路径、章节、段落 ID、行号、叙事功能、具体动作、上一段为什么接到这一段、新信息、视角、这段汉字数、对应本章哪一件事、不能搬的内容。段落 ID 用 `足球网文精读Map` 的 jsonl。功能字段是「无」的，回到原文再填。只有「借鉴某一层」、没有段落号＝`NARRATIVE_MAP_MISSING`，不能进下一步。合并或拆开要写原因。
4. **Capacity Gate。** 在 Final Execution 定稿前做。先按下文「章节边界」看这段过滤后还够不够成章，再决定本书从哪里断开。列出有效事件、独立动作链、新的阻力与反应、重要互动、新信息、重复事件、这段场面自己能撑的篇幅。这是编辑判断，不是公式，也不是物理上限。动作链里还有具体攻防时，可以写得比当时的估计更长。环境、心理重复、把同一脚再讲一遍，不计入。续读之后仍不够，再给出 A（展开已有动作）、B（挪到邻章，事实仍在）、C（请作者补一个新事件）。A 和 B 都改变不了「只有一件小事」，标 `CAPACITY_GATE_HOLD`。不得为了区间改硬事实，也不得叫正文模型凑字。作者已经定下的章数不能当作容量通过。定稿前跑 `py -3 流水线/capacity_gate.py <指令文件>`。退出码不是 0，这份指令不得交给正文模型。已锁定的章号不并章、不改日期。`写完即停` 如果把边界前面的过程也删掉，按 `NEGATIVE_PROMPT_COMPRESSION` 处理。通知然后应答然后结束，单独成章，按 `LOGISTICS_ONLY_SCENE`。
5. **Final Execution。** PART A 先放「一场检索清单」的结果，再留来源、读过的行号、Map、容量结论。清单上标了「原文有」的场面，要么写进这批，要么写明落在哪一批；空白等于没检索完，不得定稿。PART A 里每一段借用都必须有下文「REFERENCE MAP」。没有原文时，先有检索记录，再写无对应原文。STOP 只限制不能写过的那一件事，不把这件事之前已经成立的动作删成一句。PART B 只留衔接、动作链、互动、已授权对白、关键事实、不要偏离的事、这一段的篇幅、EXACT STOP。未通过的章，PART B 写明本章不写正文，等待决定。PART A 的原文情节不能写成林浩的情节。系统任务、完成提示、奖励、开箱、看面板的位置跟参考 A，认执行母表「系统出现位置」。A 的对应段没有系统，PART B 不补。
6. **Post-write QA。** 正文写完后核对：硬事实、动作是否接得上、有没有把同一件事再解释一遍、和上一章结尾是否接得住。扫描不能把未通过的章填满。

旧容量比例表已移出，不回读。容量不够时降档或标 HOLD，不靠比例门槛把人挡在定稿外面。

## 一场检索清单（Owner＝本段。其他文件只要求填完，不另列一套。）

一线队一场，先在《国足开除》和《满级传球》里把下面每一类打开看。每一类只记一条连续原文。三类结果只许写一种：原文有（书、章、行号）、原文写明没有、前面某份指令已经写过。

1. 赛前发布会。教练答记者。主角可以不在台上。
2. 去球场。大巴、到达、热身。
3. 对手跟主角。盯人、说话、等他扑上来再传球，都算。只写贴住、没有对手的话或动作反应，这一类不算找完。
4. 队友跟主角。赛前、场上进球之后、更衣室，至少留下一处有对白的。
5. 比赛过程。被盯、球怎么走、换踢法，不能只留射门那一下。
6. 赛后发布会。带谁去、记者问什么、主角留在哪里。
7. 采访。记者当场问，或被拦住，或约到后面。和发布会不是同一类。
8. 通道和更衣室。离开球场时队友、教练各说了什么。
9. 领奖。这场若有箱子，第二天坐下才领。原文这一段没有系统，就不在这里补。

青年队原文写明没有发布会的，第 1 类或第 6 类标「原文写明没有」。一线队不得沿用青年队这个结论。

标了「原文有」却没有落进任何一份指令，不得定稿。三章装不下的，写明下一批写哪一类，不能因为这三章已经有进球就删掉。女主、解约金、经纪人整段跳过，跳过要写原因，不能把同一段里的发布会和队友对话一起跳掉。

场地对不上的功能，挪到后面第一场对得上的客场或主场，不删。场次号只锁比分、进球和箱子，不决定这段还在不在。

## REFERENCE MAP（Owner＝本段。其他文件只要求出现，不另写格式。）

新开指令的 PART A，每一段借用都写一块。没有原文时，先留下 `function_search.py` 的检索候选和不用的原因，再写「无对应原文」。不得编一条假参考。

```text
REFERENCE MAP：
参考书：《国足开除》
参考章节：第XX章
原文行号：LXXXX–LXXXX
映射段落：本章 U01 / U02
借用功能：跑位 → 防守反应 → 传球 → 进球
替换内容：本书球员、技能、进球方式
删除内容：不适用的进球、比分、系统奖励
```

借用功能按这一段原文的实际顺序写，不套示例里的四个词。替换内容只写换成了本书的谁、哪张卡、哪种进球。删除内容写本段不搬的进球、比分和系统奖励。

## REFERENCE EVIDENCE GATE（Owner＝本段。其他文件只要求先过门，不另写一套。）

比赛、训练、报道、场外、系统奖励、媒体、更衣室、签约、赛后过渡，都先读原文，再写 PART B。禁止先把目标场面写好，再找一章主题相近的当出处。

顺序：找出连续原文 → 核对原文里真有这个推进 → 拆成参考 Beat → 改成林浩的场面 → 再写 PART B。PART B 已经写好、只是回头挂出处的，停，回到找原文，重做。

一段要标成参考拆出来的，五条都要有：

1. 写明书、章、连续行号。不能只写章名。
2. 原文里真的发生了要借的那一串动作。主题都和上一场有关，动作对不上，不算。
3. 写下参考里实际发生了什么，再写下本书改成什么。
4. 留下推进：谁先出现、谁先说话、谁打断、谁离开、信息的先后。只剩「有人采访，被拦住」而原文是记者先问、队友接话、俱乐部的人插进来、本人不答、人被带走、记者留在后面，这块 Map 就不完整。
5. 对不上就降级，不许为了 Map 看起来完整硬挂。

四种来源分开写：

- 参考拆出来的：原文有连续动作，可以写进正文段落。
- 本书自己的：大纲、已经写过的正文、用户指定的动作。没有直接原文。
- 只借一部分：写清参考只提供哪一步，哪一步是本书自建。
- 只定节奏：例如《国足开除》第89章到第97章只说明一场踢完不要立刻开下一场。这种大段不能当某一段正文的出处。

球迷讨论、新闻报道、酒吧聊天，不能拿来当训练场的出处。参考如果只是一条标题亮出来，就只映射标题亮出来。后面的划掉、回消息、睡觉，标成本书自己的。

两本主参考里找不到连续原文，就标本书自己的。没有参考可以。假参考不可以。

新开指令的每一块 Map 在上面的短格式之外，再写：来源类型、参考 Beat、本书 Beat、留下的顺序、不搬的原话和原冲突。来源不是「参考拆出来的」时，可以不写行号。

## 章节边界（Owner＝本段。其他文件只引用，不另写一套。）

参考小说的一章，不必对应本书的一章。先看过滤后的连续内容够不够自然成章，再决定这些段落分给本书哪一章。

允许三种对应：

- 参考小说一章里的一段，对应本书一章。
- 参考小说连续两章或多章，对应本书一章。
- 参考小说一章里的内容够用时，按阅读效果拆成本书多章。

选定的连续片段保持原来的推进顺序。硬事实过滤掉不能用的情节之后，剩下的如果撑不起一章，不要硬写、注水，也不要把同一件事再解释一遍。接着读参考小说后面的连续段落，跳过不适合本书的部分，直到这一章有推进、人物互动、阅读回报，或一个自然的章末停点。不适合的段落记下编号和跳过原因。不得为了凑篇幅另造剧情。

章与章在哪里切开，看本书读起来哪里该停，不看参考小说原来的章名。

同时遵守：

1. 大纲、LOCK_FACT、LOCK_TEXT、HOLD、STOP 优先。不得为了把参考章并进本书一章，提前写出还没授权的进球、奖励、名单或终场。
2. 已经发出的第48–57章不合并、不重编号、不回炉。Stage 2 禁止自行并章，仍指不得改已定的本书章号。
3. 不规定每章必须写到多少字。内容短，不等于必须并进邻章。
4. 短章本身有完整的反转、高潮或章末停点，可以单独成章。
5. 多章参考并进本书一章时，人物反应、比赛动作、场外互动、系统出现位置仍逐段写进 Map。不得压成剧情摘要。系统何时出现，仍认执行母表「系统出现位置」。

# 旧流程不在本文件

自「0. 总定位」起的旧 0–90 节已移到同目录 SUPERSEDED_WORKFLOW_BODY.md。那个文件禁止当现行。

和文首六步、证据门、一场检索清单、章节边界冲突时，以文首为准。

已废条款的历史原文仍在 流水线/archive/workflow_history/。现行流程禁止读取 archive。

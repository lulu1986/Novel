# MASTER_TABLES｜规则归一化母表

版本：内部 **v1.17**（文件名保持 v1.13.0 以免断链）  
ACTIVE STATUS：以 `流水线/reference_system/ACTIVE_PIPELINE_MANIFEST.md` 为准。Cursor 流程第一步先读 Manifest，禁止按文件名判断新旧。  
性质：**规则归一化 + Stage 边界重构。不是补丁。**  
地位：本文件是当前执行的**唯一裁决依据**（Manifest 之下）。`MASTER_REFERENCE_WORKFLOW_v1.13.0.md` 正文里的旧条款继续保留为历史，但凡与本文件冲突，以本文件为准；被取代的条款见 §8 Supersession Register。  
参考书范围、代号、检索义务：见 `REFERENCE_REGISTRY.md`（唯一来源）。  
v1.16 增量：A44 阅读过程保真。v1.16.2：A45 因果发动机／WHY NOW。v1.16.3：A46 场景发动机／关系链／承接。v1.16.5：A48 挂在 A45 上，查结局差、升级够不够、跨章证据有没有变。v1.17：A49 检索四项、连续原文、段落 Map、Capacity Gate、Final Execution、写后核对。禁止继续堆 PATCH 文件。已发出的执行区不回炉。

本文件包含：

1. Arbitration Table（仲裁表）
2. Terminology Registry（术语表）
3. Stage Responsibility Matrix（Stage 职责矩阵，Stage 0A–5）
4. Mode Audit Matrix（MODE A/B/C 审计矩阵）
5. Exit Gate Matrix（出口闸门矩阵）
6. Chapter Workflow File（章工作流文件格式、追加式版本）
7. Model Execution View／Audit View（Stage 3 两份产物）
8. Supersession Register（被取代条款登记）
9. Open Items（未解决冲突与需人工拍板）

不改第 1–11 章，不改第 40／41 章正文，不改参考小说，不重跑任何章节，不重新设计剧情。

---

## 1. Arbitration Table（仲裁表）

固定优先级（不变，沿用 MASTER §1）：
**本章事实与硬钉子 ＞ 禁止项 ＞ Scene／Interaction 关键功能 ＞ 人物连续性 ＞ 自然语言与网文阅读感 ＞ 段落粒度 ＞ 指标分数 ＞ 参考文具体事实**

| ID | 冲突点 | 旧说法 | **裁决** |
|---|---|---|---|
| A1 | 叙述句长、段落密度 | MASTER §82：句约 18–40 字、段 2–4 句；`plain-sparse-dialogue.mdc`：一句一事、段通常 1–2 句，且为最高权重 | **以参考书密度为默认**（§82 成为唯一口径）。普通叙述与比赛过程用较完整的句子；普通句约 18–40 字；普通段 2–4 句。强拍（进球、哨、比分）、短对白、停顿、急喊、章尾允许独段。同一动作链里连续的两到三拍，主语和因果清楚时合成一句或两句，不要为了「每句交代一件事」拆开（v1.13.5，见 A25）。`plain-sparse-dialogue.mdc` 降级为**三条局部约束**，不再有压过参考密度的全局优先级：①一句里不塞三件以上互不相连的独立动作或不同主体的反应（同一主语的连续动作链可以合句）；②不用说明腔，不把功能当台词说出来；③单句失控要拆（初始阈值：单句超过约 60 字，或逗号串起 4 个以上分句）。该文件里的铁律二（禁电报半截）、铁律三（大白话）、铁律四（禁转述对白）**继续有效**，因为它们管的是「说清楚」，不是「密度」 |
| A2 | 编号、单位、一编号对多少正文 | §47「默认一段」、§67「下游不能拆编号」「一编号多拍＝HIGH」、§68「可轻度拆合」、v1.12.24 r1 的第三条 | **只保留一个核心执行单位：Prose Unit。** 它是一个核心正文功能单元，不等于固定一段，也不规定必须几段。同一 Prose Unit 在正文里可以自然落成一个或少数几个自然段。**不同核心 Interaction Beat 不得被错误合并**（提问、回答、反转是不同 Beat）；Unit 也不得被拆成一句一段的碎块。删除「一编号必等于一段」「下游绝不能拆编号」。Stage 3 序列化时的单位数量与边界以 Stage 2 的 Planned Unit Structure 为准，正文模型只享有 §68 的自然语言自由（见 A7） |
| A3 | 字数优先级 | 写作宪法字数底线、v1.12.22 的 TARGET 可降、各章自设范围 | **合法信息容量 ＞ 章节功能完整 ＞ EFFECTIVE TURN 是否撑得住容量档 ＞ 本章字数预测。** 合法内容不足时：①先查有没有漏掉参考的 Function、Scene、Relationship、Feedback、Process、**Reading Chain**；②再查是否把合法场景压扁；③仍不足才允许下调容量档。**禁止为凑字数硬填 Low-info filler。** **v1.16 修订：** 字数是预测不是任务；EXPECTED NATURAL RANGE／CAPACITY: Short／Medium／Long 替代「必须写到 1500–2000」；正文模型不得把最低字数当完成条件。宪法数字仍是警戒线，不是灌字指标。低于警戒线先查 Reading Chain 是否被压扁，不是先加填充 |
| A4 | 并章权限、短章 | 各处零散提到「并章」「短刀」 | **已写进正文的章，AI 不得自行并章。** 未写进正文的指令：删掉的参考情节找不到同等替换时，先审计剩下的情节撑不撑得起单独一章。撑不起就把这几章并成一章。点太少仍单独写成一章，就是注水。这是 2026-11-14 用户授权。短章标记 `AUTHORIZED_SHORT_CHAPTER` 仍要有授权来源。无来源 → 该标记无效 |
| A5 | MODE A/B/C 与 Stage 2 字段 | §70 说 MODE A 里 Payload／Beat／Granularity 只做诊断；v1.12.24 Stage 2 却要求每块填 20 项 | **改为审计矩阵（§4）**。各 MODE 只填矩阵要求的项。MODE A 不是放松事实与连续性，而是减少不必要的重构 |
| A6 | 禁项如何呈现 | v1.12.22「HOLD／BAN 是后台」；v1.12.24 Stage 3 把「后台禁写说明」放进模型要读的区域 | **Stage 3 拆成两份产物（§7）。** Model Execution View 只给正文模型，尽量纯正向，用白名单代替黑名单；Audit View 只留工作流，正文模型不看 |
| A7 | 对白谁是权威 | §68「执行区不是台词脚本」；v1.12.24 r1「关键对白句写死」；Stage 3 可自写示例 | **Stage 2 唯一定对白分级：LOCK／FRAME／FREE／SILENT。** Stage 3 只照 Stage 2 序列化，不重新写一套权威台词。FRAME 与 FREE 的措辞归正文模型（受 §68 约束） |
| A8 | Stage 1 能不能做取舍 | v1.12.24：Stage 1「禁止决定 KEEP／REPLACE／DELETE」，但 54.1 又把查 Usage Log、查同构、查高辨识放进 Stage 1 | **Stage 1 可以做候选筛除（EXCLUDE），依据限于 §3 列出的九类客观理由；不能决定「删掉后本书应该改成什么」。** KEEP／REPLACE／DELETE／HOLD 的正式 Transformation Decision 只在 Stage 2 做 |
| A9 | 粒度检查放在哪 | 54.1 把 19r 归 Stage 2，但编号要到 Stage 3 才有 | 三层检查：**Stage 2 只做 Planned Unit Structure；Stage 3 序列化完成后做 Serialized Unit Granularity Check；Stage 4 复核；真正的 Actual Paragraph Granularity（实际自然段）在 Stage 5。** 不在 Unit 尚未生成时检查「编号粒度」 |
| A10 | 参考书范围 | MASTER 写 A–E 五本；`ref-module-db.mdc` 写 A–G 七本必读；字母含义不一致 | **以 `REFERENCE_REGISTRY.md` 为唯一来源。** 「七本已入库」≠「每章重读七本」：每章先查完整 Scene Map／模块库，只对 Stage 1 最终选中的 REF 回取原文精读。字母冲突不由 AI 自行统一 |
| A11 | 账本何时登记 | 计划阶段就写进 Usage Log、选用记录、GROW 等 | **计划阶段不得把"计划要用"登记成"已经发生"。** 全局账本只在 Stage 5 PASS 后更新（见 §3 Stage 5）。计划阶段只能在 `chapter_XXX_workflow.md` 里写 `PLANNED_USE` |
| A12 | FAIL 标签在哪一阶段判 | 多个标签只能在写完正文后判断，却挂在写正文之前的闸门上 | 标签按**可判断的阶段**分到 Stage 4（指令层）或 Stage 5（正文层），见 §5.3 |
| A13 | Capacity 与 Volume | v1.12.24 后曾建议合并字段 | **不合并，必须区分。** 字数多不代表容量高；容量高也不等于一定字数长（定义见 §2） |
| A14 | 本书内容类禁令 | 写作宪法五硬条、禁词表、无女主、论坛规则等 | **继续有效，不受本次归一化影响。** 归一化只改密度、单位、字数、阶段、参考范围、账本时机 |
| A15 | Unit 的来源（追加条款，第 41 章重跑时发现缺口） | 「E→T→REF 可追踪」默认每个 Unit 都落在某个 REF 上；但入口、过渡、章末收束这类 Unit 往往不借参考，来源是 0B 的起点或结束点 | **Unit 的来源可以是 REF，也可以是 0B 的起点／结束点。** 来源是 0B 的 Unit 必须在追踪表里明写「0B 起点」或「0B 结束点（无参考借用）」；不得为凑追踪而硬挂一个不相干的 REF |
| A17 | Beat 与台词的关系（v1.13.1） | 上游 Interaction Beat 被 Stage 3 逐项翻成一句对白，正文模型再逐句执行，出现「就看？／就看。／现在没有别的安排。」「照常？／照常。／该怎么用就怎么用。」式的流程腔 | **Interaction Beat 是结构单位，不是台词单位。Beat Coverage ≠ Dialogue Line Coverage。** 一个 Beat 可以由对白、动作、停顿、上一句的含义、默认共识共同完成。禁止默认「1 Beat = 1 句对白」。Stage 2 必须为每个 Beat 标注 Realization Type（SPOKEN／EMBEDDED／ACTION／IMPLICIT／SILENT_RESPONSE），Stage 3 只按该计划序列化（见 §7.5） |
| A18 | FRAME 的写法（v1.13.1，修订 A7／§7.3） | FRAME 曾被写成「逐项信息清单」，同样诱导逐句念 | FRAME 只写**核心意思**加**语气**，不得写成分号串起来的信息清单；由正文模型自行决定一句还是两句说完 |
| A19 | 对白冗余闸门（v1.13.1） | 原 Stage 3／4 只查「信息有没有」，不查「是不是被念出来」 | Stage 3 输出前必须跑 DIALOGUE REDUNDANCY CHECK（§7.5），Stage 5 增 DIALOGUE REALIZATION QA；任一 HIGH 则 Stage 3 不得 PASS |
| A20 | 对白压缩与场景压缩（v1.13.2） | v1.13.1 压台词后，进入、察觉、停顿、确认、立场、离开可能被一起压成「有人来了、说完走了」 | **Dialogue Compression ≠ Scene Compression。** 可压缩的是对白句数、同义复述、机械问答。不得因此压缩动作过程、观察、停顿、人物反应、立场变化、行为结果、场景进入与离开、合法 Process Beat。三个量分开记：DIALOGUE VOLUME（可降）、PROCESS SPAN（无理由不得降）、SCENE CAPACITY（与对白句数不等价） |
| A21 | 过程骨架（v1.13.2） | Stage 1 只有 SOURCE METHOD 与 Scene Function，Function 概括盖过「这件事怎么发生完」 | 每个最终采用的参考 Scene 必须另出 PROCESS SKELETON（只留真正有效的变化）。Stage 2 必须做 SOURCE PROCESS → TARGET PROCESS 映射，每步标 KEEP／REPLACE／DELETE／MERGE。MERGE 只允许表达上合并，功能仍须可见；DELETE 必须说明删了以后场景为什么不变薄 |
| A22 | 场景变薄时先补什么（v1.13.2） | 章节偏薄时容易加新人物、新谈话、新心理、新系统、新训练项 | 补充顺序：①被压掉的合法 Process Beat ②参考里仍合法的反应与反馈 ③动作后的结果 ④有实际功能的进入、离开、过渡 ⑤最后才判断要不要新 Payload。先把已批准的场景写完整 |
| A23 | 场景级连续推进（v1.13.3） | 每个 Unit 自己都有动作→反应→调整→结果→反馈，连起来却是若干合格例子并排；中后段用「后面几组继续／之后也是一样／接下来照旧」把连续训练收成摘要 | 主要训练场、比赛场除了查单个 Unit，还要查多个 Unit 是否同一场往下推。中后段连续用这类压缩、使场景从连续过程退化为动作样例集合，标 `SCENE_SEQUENCE_THIN_FAIL`。补法：从已批准的过程里恢复**一个**完整后续回合。不新增训练项目，不新增剧情 |
| A24 | 场景流动（v1.13.4） | Unit 完整、场景也有进有出，相邻两脚之间仍靠「随后／下一轮／过了一会／上半场后段／之后」跳到下一次主角触球，读起来像集锦 | 另查 SCENE FLOW，与 Unit 完整性、Scene Span 分开。正式比赛、训练赛、队内对抗、连续训练：上一波的球权、站位和对手变化要能接到下一脚。缺了标 `SCENE_FLOW_UNDERFILL`。只补已有过程里的球权转换、队友下一步、对手站位变化、主角无球移动。不新加射门、犯规、进球、人物、战术、系统 |
| A25 | 句群节奏（v1.13.5） | 事实、过程和球权都对，正文仍像把执行稿逐句展开：连续短句、每动一句、进球和普通传球一个节奏、关键结果后没有回声 | 参考文还提供句群怎么组织。Stage 1 记 PROSE RHYTHM（句群形状、长短、爆点、回声、切镜），不抄原句。Stage 2 做 SOURCE RHYTHM → TARGET RHYTHM。Stage 3 在主要比赛 Unit 写 RHYTHM。迁移长短、爆点位置、反馈顺序；不迁移措辞、比喻、口头禅、解说句。废止「每句交代一件事」：同一动作链可合句；短句只用于重音、转折、哨声、比分、结果、情绪爆点、停顿 |
| A31 | 正文扩写、压扁与碎句（v1.14.1） | 执行区外自补总结／反应；或把已授权链压成一句摘要；或把动作链拆成一句一拍的短句提纲 | **EXECUTION STRICTNESS GATE。** 未授权不补。已授权过程必须写满。**短句是高潮标点，不是正文默认句型。** 普通过程 18–40 字完整句；连续动作 1–3 句写完一条链。短句锁节奏／停顿／句长，不锁「球进／1-1」标签。碎成「接球。转身。过人。起脚。」标 `ACTION_CHAIN_FRAGMENTATION_FAIL`／`OVER_SHORT_SENTENCE_DENSITY`／`PROSE_OUTLINE_EFFECT`。压成「过人后射门得分」标 `AUTHORIZED_PROCESS_UNDERWRITTEN`。已有较厚旧稿：只删越界句、合并碎短句，不得再整章缩写。详见 §7.15 |
| A32 | 事件标签泄漏（v1.14.4） | PART B 把 Beat 词「球进。1-1。」「门柱。」「哨响。」当作必须逐字转写的正文 | **ABSORBED v1.15 E6。** 执行区事件词只锁功能。Fail 仍有效。现行：`FOOTBALL_WEBNOVEL_EXECUTION_MASTER_v1.15.md` |
| A33 | 系统奖励场景被压成表（v1.14.5） | 球星卡／宝箱只剩卡名＋数字＋半句体感 | **ABSORBED v1.15 E5。** Fail 仍有效。现行：执行母表 SPECIAL SCENE。E5 ≠ Pipeline Stage 5 |
| A34 | 自然对白与采访问答（v1.14.6） | Payload 拆阶段被写成一句一事实；记者抛空问题；导演说明变台词 | **ABSORBED v1.15 E4。** Fail 仍有效。现行：执行母表 |
| A35 | 场景跨度与已授权过程（v1.14.7） | 事实齐全，正文只剩节点摘要；重复事件一句总结；活球切场 | **ABSORBED v1.15 E3。** Fail 仍有效。现行：执行母表 |
| A36 | 正文执行母表（v1.15） | 补丁平级互斥：一边展开一边压短；或审计锁／二次解释进正文 | **现行正文生成流程。** E1–E9：LOCK→MODE→SPAN→对白→专用场→ANTI-LABEL→生成→DE-AI→QA。E8＝SHOW ONCE，不删过程。Span 压过 DE-AI。MODE A 压过统一洗稿。E 段 ≠ Pipeline Stage 0A–5。不为普通文风再开独立 Patch。Fail 见执行母表。详见 `FOOTBALL_WEBNOVEL_EXECUTION_MASTER_v1.15.md` |
| A37 | 人物闲话／态度反应（v1.15.3） | 所有对白只传递剧情事实；或把人物猜测写成旁白确认；或借闲话加新事实 | **ABSORBED v1.15 E4；密度改由 E6.5。** 允许 CHARACTER REACTION。不算新增硬事实。人物可说错。旁白不得坐实。禁止每场配额硬塞。详见执行母表 E4／E6.5 |
| A38 | 审计结构粒度（v1.15.4） | 升版只留句子、把七层 Audit 压成 PRIMARY＋过程跨度 | **ABSORBED v1.15 PART A SCHEMA PRESERVE。** 内容保留不够，字段也不得降级。P-ID／候选 REJECT 原因／逐拍对照／无参考清单／Unit 账本／PASS／FAIL 旧版有则必须还在。未授权简化＝`AUDIT_SCHEMA_REGRESSION_FAIL`。详见执行母表 |
| A39 | 认知差／反应链密度（v1.15.5） | 每场硬塞闲话；或多人同夸；或误判无落点；或反应明显多于参考 | **ABSORBED v1.15 E6.5。** 完整 Reaction Chain 跟参考计数。Micro 不算整链。必须认知差＋payoff。`REACTION_DENSITY_MISMATCH`／`MISDIRECTION_WITHOUT_PAYOFF`／`REACTION_PATTERN_OVERUSE`／`HUMAN_NOISE_OVERUSE`。详见执行母表 |
| A40 | 比赛参考戏剧链（v1.15.6） | 有完整戏剧推进的 Reference Match 被压成接球→过人→回做→射门→补射；或把队友第一脚改成主角连射；或把假结束压成普通第二点；或把前置认知差全挪到进球后庆祝 | **ABSORBED v1.15 E3.5。** 同时保存 ACTION CHAIN 与 DRAMA CHAIN。ACTION ROLE 锁死。FAKE END 必须可见。反应位置跟参考。禁止旁白盖章「重视／低估」。Fail：`ACTION_ONLY_REFERENCE_MATCH`／`DRAMA_CHAIN_LOSS`／`ACTION_ROLE_DRIFT`／`FAKE_END_LOSS`／`SECOND_BALL_FLATTENING`／`DRAMA_RELEASE_LOSS`／`REACTION_PLACEMENT_DRIFT`。优先级：HARD FACT＞ACTION ROLE＞DRAMA CHAIN＞执行＞穿插反应＞句长／De-AI。详见执行母表 |
| A41 | 关键观察者短心理（v1.15.7） | 比赛正文只剩动作和对白；或人人轮流想一遍；或写成人生总结／作者讲道理 | **ABSORBED v1.15 E6.6。** 参考有心理链才写。每 Scene 通常 0–1 人，1–3 句。只围当前担心／怀疑／误判／松气／不服／改判断。6.5＝谁看法不同；6.6＝其中一人为什么。Fail：`MATCH_REPORT_DRYNESS`／`INNER_REACTION_OVERUSE`／`EVERYONE_HAS_THOUGHTS`／`AUTHORIAL_OVEREXPLANATION`。详见执行母表 |
| A42 | 情绪起伏与误判兑现（v1.15.8） | 动作链对，正文一路平推；心理只有结论；第一脚被扑立刻补射；反转时解释；进球后人人同一情绪 | **ABSORBED v1.15 E6.7。** 保留预期→自我安慰→误判→假释放→快反转。心理要摆动。轻视用动作不是标签。BUILD SLOWER／PAYOFF FASTER。Fail：`FLAT_INNER_REACTION`／`FAKE_RELIEF_LOSS`／`PAYOFF_OVEREXPLANATION`／`SECOND_RISE_TOO_SLOW`／`REACTION_UNIFORMITY`／`LINEAR_MATCH_PROSE`。详见执行母表 |
| A43 | 现场人味与余味（v1.15.9） | 五层都有仍像精修录像；进球后立刻指中圈；章章拍地摊手抱点头；系统章卡名＋数字；并句时把余味删掉 | **ABSORBED v1.15 E6.8。** Human Texture 不改剧情。动作完成≠场景结束。Sentence Span 后置。系统章 EXPECTATION SHIFT。Fail：`ACTION_ONLY_DRYNESS`／`SCENE_TOO_CLEAN`／`HUMAN_TEXTURE_LOSS`／`SCENE_AFTERTASTE_LOSS`／`REACTION_TEMPLATE_REPEAT`／`SYSTEM_REPORT_DRYNESS`／`TRAINING_REPORT_DRYNESS`。详见执行母表 |
| A44 | 参考阅读过程保真（v1.16.0） | 事实／功能／Drama／Texture 保住了，读者经历场景的过程被压成摘要；PART B 禁项过多导致最小化输出；字数当完成条件导致重复解释／重复跟防 | **现行。** 每个 SELECT Scene：Stage 1 出 SOURCE READING CHAIN＋EFFECTIVE TURN COUNT；Stage 2 出 TARGET READING CHAIN＋SCENE MOTION；Drama／Inner／Emotion／Texture 必须挂 TARGET-Txx。PART B 白名单＋每 CORE Unit 必有 RHYTHM。字数＝预测不是任务。系统原理只显性解释一次。训练查 CHANGE DENSITY。Stage 5 增加 REFERENCE LOSS AUDIT（正文回拆 PROSE-T）。Fail：`REFERENCE_PROCESS_LOSS`／`TURN_COLLAPSE`／`CONCEPT_DUPLICATION`／`SYSTEM_CONCEPT_DUPLICATION`／`LOW_CHANGE_PADDING`／`TEXTURE_TEMPLATE_REPEAT`／`NEGATIVE_PROMPT_COMPRESSION`。Schema：`READING_CHAIN_SCHEMA_v1.16.md`。**容量层级：** Effective Turn / Reading Chain ＞ Scene Replacement Ratio ＞ Word Forecast。比例与字数只做 Stage 2 提示，不得覆盖 Turn 容量。**修订 A3：** 合法信息容量仍最高，但「本章 Target 字数」降为预测区间；不得为达标填充。Process Skeleton 仍保留，Reading Chain 是更高层时间线 |
| A45 | 因果发动机／WHY NOW（v1.16.2） | Audit／执行只保「场景怎么发生」，漏掉「为什么偏偏现在」；FORM 不可迁时连因果一起删；桥梁角色替决策人拍板；突然有人注意到主角 | **现行。** 重大状态跃迁（青年→一线、替补→首发、续约、转会／提拔、核心地位、国家队、球探／主帅关注、系统高阶奖励、媒体突然放大、突然改用人）进入 Final Execution 前，Audit 必答：REFERENCE WHY NOW／TARGET EQUIVALENT／CAUSAL FUNCTION／GAP STATUS（PASS／ADAPT／HOLD／CAUSAL GAP）。FORM 与 CAUSAL FUNCTION 分开。Reading Chain 必须有 T0＝事件启动原因；源有 T0 而 Target 从召见才起＝`REFERENCE_CAUSAL_LOSS`。BRIDGE SOURCE ≠ DECISION SOURCE ≠ TRIGGER SOURCE。PRIMARY 只覆盖召见本体时须另记 CAUSAL REF。重大跃迁 PART B 前必须有 **CAUSAL LOCK**，缺则 Stage 4 不得定稿。Stage 5 增 CAUSAL LOSS AUDIT。禁止为补 Why Now 凭空造伤病／冲突／合同／管理层／媒体／球探／报价；现有事实不足＝`CAUSAL_GAP`，交上游，不由正文模型发明。选材细则 inherit WF；T0 格式 inherit READING_CHAIN_SCHEMA；CAUSAL LOCK 执行 inherit EXECUTION_MASTER。升级够不够、参考结局差、跨章证据见 A48，不另开流程 |
| A47 | Beat 来源＋一线队实名（v1.16.4） | 只标 Scene／FUNCTION，中间 Beat 全靠模型自由写；一线队连续角色长期叫「替补前锋／右中卫／主教练」 | **现行。** 重要 Scene 每个核心 Beat 填 REFERENCE PARAGRAPH MAP（REF-DERIVED／USER-DERIVED／USER-ADAPT／BRIDGE）。对不上连续原文就标 USER-ADAPT，禁止假参考。BRIDGE 只连接时间地点，不承担新冲突、新关系、新转折。真实俱乐部一线队：连续两章、对位两次、说话两次、态度有变化、或承担竞争／熟人功能的人必须实名，优先当时真实名单；名字随动作出现，禁止名单灌输，禁止借真名发明性格、恩怨、伤病。CAST BINDING 写明参考功能由谁承担。真实教练、球员、转会、伤病必须对上本章故事日期；对不上就换人，日期无法确认则标待核实，禁止编造任期。主帅日历见 `设定_沙尔克壳.md`。执行与第41–43章范例 inherit 该章执行区。Fail：`SCENE_LEVEL_REFERENCE_ONLY`／`ANONYMOUS_CONTINUING_CAST`／`HISTORICAL_DATE_MISMATCH` |
| A48 | 结局差／升级门槛／证据递增（v1.16.5） | 场景像就判参考匹配成功；有原因就放行升级；连续几章重复同一脚表现，判断却跳一档 | **现行。挂 A45，不替代 WHY NOW／Scene Engine／Reading Chain／MODE。** 参考匹配时另填四格：REF START STATE、REF EVIDENCE、REF END STATE、TARGET END STATE。两端结果明显一高一低＝`OUTCOME_GAP`：过程可借，不得把这次匹配判成成功，不得把目标结局抬到参考结局。实质性身份、机会、地位升级才开 Promotion Gate，四项都要引用已发生章节或本章授权事实：能力证据、决策者看见了什么、球队为什么现在要决定、相对其他人的具体差别。抽象的「不错／有潜力／进步明显」不算证据。缺一项＝`CAUSAL_INSUFFICIENT`。同一目标连着写时，每章要有新证据、谁看见、判断具体变成什么、够不够推下一章。只重复同一展示且关系或决定没变＝`EVIDENCE_STAGNATION`。两码都在 Final Execution 之前判。先只在已授权事件里补动作、反应和因果；仍不够就标需修改上游大纲，Stage 4 不得定稿。禁止为过关新增正式比赛、进球、系统奖励、伤病、转会或其他硬事实。已有硬事实不因审计失败改写。正文后：删掉解释旁白，只留动作、对白和即时反应，读者仍看不出决定原因＝`DECISION_EVIDENCE_LOSS`，只局部改这一段。字段放进现有 CAUSAL TRIGGER／CAUSAL LOCK，不另起表 |
| A49 | 检索、段落 Map、容量门（v1.17） | 只写「借鉴某一层」就进执行区；用主题相似的场景凑数；容量不够仍要求正文模型写满区间 | **现行。不替代 A44／A45／A48，不回炉已发出的执行区。** 新开指令按 Workflow 文首六步。Scene Search 用 Form／Function／Beat／Payload。每一类场面一条因果对得上的连续原文即可，不设每类三个候选。一场比赛不能只交进球这一类，清单见 Workflow「一场检索清单」。A27 里「至少 3 个候选」这一句由此改为记录实际读过的数量。没打开原文＝`REFERENCE_UNREAD`。Narrative Map 缺段落编号、功能、动作、因果、信息增量、字数或对应的本书动作＝`NARRATIVE_MAP_MISSING`。Capacity Gate 在 Final Execution 定稿前做，数字是编辑判断，不是物理上限，也不是最低字数。未通过标 `CAPACITY_GATE_HOLD`，PART B 不得要求凑字。Final Execution 保留 PART A、PART B、EXACT STOP。写完核对硬事实、动作逻辑、重复解释、章节衔接。作者已定的比分、进球、技能、名单不得为过门而改。参考小说的章名不决定本书章界，见 Workflow「章节边界」，本行不重复。细则：Workflow 文首和「REFERENCE EVIDENCE GATE」；执行：EXECUTION_MASTER v1.17 块 |
| A46 | 场景发动机／关系链／承接（v1.16.3） | FUNCTION＋Reading Chain 保住后正文仍像流程记录：报到换衣跟练收工；人物全变匿名 NPC；章与章只有「又一天」 | **现行。** 重要 Scene（报道、跟练、签约、更衣室、食堂、宿舍、场外、训练、队内对抗）在 Process Skeleton 之后、Reading Chain 之前填 **REFERENCE／TARGET SCENE ENGINE**（删人名后仍值得读的压力／关系／竞争／误判）。另填 **RELATIONSHIP CHAIN** R0–R4、**SOCIAL ROLES**、**EVENT CHAIN** 与 **HUMAN／DRAMA CHAIN** 并存；缺 Drama＝`DRAMA_LOSS`。PART B 核心 Scene 写 CARRY-IN／CARRY-OUT、RELATIONSHIP EXIT。章末 **CARRY-OVER**（具体事件接下一章，禁只写「第二天继续」）。**SOCIAL ROLE AUTHORIZATION** 提前授权谁可反应到什么程度。禁无授权仇恨／陷害／种族冲突。连续「有人／老队员」只传话抢球＝`NPC_LOSS_WARNING`，须绑定 1–2 个重复匿名位或已有人物。PART B：**LOCKED DIALOGUE**＋**FREE INTERACTION SPACE**（可当场招呼／吐槽／抱怨，禁新合同伤病名单承诺战术事实）。Stage 4／5：**LOGISTICS-ONLY CHECK**；Stage 5 增 `ENGINE_LOSS`／`RELATIONSHIP_LOSS`／`CARRY_OVER_LOSS`／`LOGISTICS_ONLY_SCENE`／`FUNCTIONAL_DIALOGUE_OVERLOAD`。正文优先动作证明，禁 Audit 结论腔（「这就是一线队／他终于明白差距」叠在已写动作后）。字段格式 inherit Schema §12；执行 inherit EXECUTION_MASTER |
| A30 | 正式比赛整场模板（v1.14.0；比分条款 2026-11-03 收紧） | 用真实赛果写比分；或把参考 A 的比分、进球数、进球顺序原样抄过来；或连续几场都是主角一球、球队 1比0；或正文阶段自己加进球 | **Owner＝本行。** 正式比赛先选一整场过程模板，再拆章。模板只提供过程、动作节奏和爽点怎么展开。本书是架空，不按真实赛果写。也不机械复制参考 A 的比分、进球数量和进球顺序。每场的比分、主角进球数、助攻数，在规划阶段确认后写入指令。正文阶段不得自行加进球，不得改已经锁定的结果。连续比赛不能长期重复「主角进一球、球队 1比0」。对照参考 A、B 的爆发强度，交替安排普通进球、梅开二度、帽子戏法、助攻、逆转和其他高光。主角拿到强力技能之后，比赛里要让读者看见这张卡改变了处理或完成了进球。不得为了制造困难，连续多章只写接球失败、跑位无果。分钟可调。已锁定的进球改成射偏或扑出：`MATCH_RESULT_OVERRIDE_FAIL`。A 提供射手过程，B 提供高光强度，C 的传球主导不能当林浩的主模板。一场只用一个过程模板。训练赛仍可用场面块。场外流程不变。详见 §7.14 |
| A29 | 参考重量保留（v1.13.9） | 覆盖率只看留下来的 Target。删掉场边回声、互动、人物反应后，分母变小，覆盖率反而变高。非法事实被整拍删除，合法功能一起没了 | 覆盖率和重量保留分开算。覆盖：Target 里有多少来自参考。保留：原 Span 的有效阅读重量还剩多少。删拍时拆开事实和功能。事实冲突可以删；场边反馈、互动、态度回声、节奏停顿若仍合法，要保留、改写，或搜辅源。找不到替代才整拍放弃，并写进审计。覆盖高但互动／反应／人物／节奏被掏空，标 `SOURCE_PAYLOAD_RETENTION_LOW`。连续删合法功能且未搜替代，标 `FUNCTION_LOSS_AFTER_DELETION`。只靠缩小分母得到高覆盖，标 `SHRUNK_DENOMINATOR_COVERAGE_RISK`。不得用模型自补主体。详见 §7.13 |
| A28 | 执行稿内嵌参考审计（v1.13.8） | Trace Pack 只在工作流里。用户打开最终交付文件，只能看见怎么写，看不见参考了哪一段、覆盖怎么算、字数为什么够 | 最终交付文件必须先写 PART A 参考审计，再写 PART B 执行指令。只交 PART B，标 `INLINE_REFERENCE_AUDIT_MISSING`，Stage 4 不得 PASS。来源必须写到书名、章节、连续范围和这段提供什么。只写「训练段」「比赛节奏」「某次直塞」，标 `REFERENCE_SOURCE_TOO_VAGUE`。CORE Unit 没有主源，标 `CORE_REFERENCE_MISSING`。正文模型只执行 PART B。无法从技术上拆开两个视图时，PART A 顶部标明不得当作正文素材，PART B 顶部标明执行从这里开始。详见 §7.12 |
| A27 | 参考来源可视化（v1.13.7） | v1.13.6 的覆盖率和账本写在工作流后部，只看执行区无法核对 Stage 4 为什么 PASS。百分比可以靠拆微动作凑出来 | Stage 3 之前必须有完整 REFERENCE TRACE PACK，放 Audit View，不交给正文模型。八块缺一不可：章节参考计划、至少 3 个候选的连续范围、选定 Span、逐拍来源表、无参考清单、Usage Ledger（百分比要写计算依据）、容量对字数、章节汇总、Stage 4 参考结论。没有这份包，标 `REFERENCE_TRACE_PACK_MISSING`，Stage 4 不得 PASS。只写书名、只抽一个动作、Function 相似但没有过程跨度、原文一个动作却扩成一场，标 `PSEUDO_REFERENCE_FAIL`。有效 Beat 必须是新的阅读变化；走路、抬头、停一下不得拆开来凑覆盖率。详见 §7.11 |
| A26 | 参考覆盖（v1.13.6） | 找到一个功能相近的参考，正文主体仍由模型补训练、生活、互动、心理和字数。Reference Match 被当成 Reference Coverage | **REFERENCE HEAVY + WORDING ORIGINAL。** 主体的发生方式来自参考，句子原创，不逐句仿写。来源只允许 REF-DIRECT、REF-ADAPT、REF-COMBINE、USER-FACT、BRIDGE。主体 Scene 要有 PRIMARY（连续 Scene Block），容量不够才加 0–1 个 SECONDARY；SUPPORT 只补局部，不能冒充主体来源。覆盖按有效 Beat、Process、Payload、Interaction、Rhythm 算，不按句子算，不按文字相似度算。BRIDGE 不计入覆盖。门槛：核心比赛／训练 ≥80%，重要场外 ≥75%，普通生活 ≥70%，纯过渡 ≥50%。低于门槛标 `REFERENCE_COVERAGE_UNDERFILL`。合法参考容量高于目标字数：容量只能撑住约 1000–1300 字时，不得为 1500–1900 去补吃饭、收衣服、看窗外、空聊、空回合、重复心理。详见 §7.10 |
| A16 | Model View 里的角色台词内容（追加条款） | 「Model View 纯正向」曾被理解为连人物台词里的「不是／没有」也要删 | **人物台词的信息点是对白内容，可以含否定。** Model View 禁的是对正文模型的禁令，以及「没发生什么」的事件级否定。Stage 4 实测时，否定词命中项须逐条归类：格式字段／自然语言场面描写／人物台词内容／违规 |

---

## 2. Terminology Registry（术语表）

当前执行以本表为准。

**单位链：Scene ＞ Section／Block ＞ Prose Unit ＞ Paragraph ＞ Sentence**

| 术语 | 定义 |
|---|---|
| Scene | 独立场景（时间、地点、在场人物构成一个连续场面） |
| Section／Block | Scene 内部的阶段。同一间办公室里的几个阶段是同一个 Scene 的几个 Block，不是几个 Scene |
| **Prose Unit** | **最终执行的核心正文功能单元。** 一个 Unit 承担一个核心阅读功能。不等于固定一段，不规定必须几段；正文里可自然落成一个或少数几个自然段 |
| Paragraph | 正文中实际的自然段 |
| Sentence | 句子 |
| Interaction Beat | 人物之间**一次有效的关系、态度或信息变化**（例：提出→被挡→追加理由→仍被拒）。不等于编号，不等于段落，不等于对白句数 |
| Effective Point | 一次有效的阅读变化（读者知道了新的事、关系变了、状态变了） |
| Payload | 一个 Scene 实际承载的信息、关系、状态变化的内容 |
| **Capacity** | 一个 Scene／一章**合法可承载的总阅读量**（有多少层合法功能、过程、关系、反馈可写）。定性判断，不是字数 |
| **Volume** | **预计或实际的正文体量**（字数与段数）。Planned Volume 在 Stage 2 估，Actual Volume 在 Stage 5 量 |
| Density | 单位文字里的信息或动作密度（句长、段落句数、每段推进几件事） |

**Capacity ≠ Volume。** 字数多不代表容量高（可能是 Low-info filler）；容量高也不等于一定字数长（高容量场景可以写得紧）。判断「写够了没有」看 Capacity 是否被合法层次覆盖，不看字数。

补充术语：

| 术语 | 定义 |
|---|---|
| Planned／Actual | Planned＝Stage 2 的计划；Serialized＝Stage 3 的序列化结果；Actual＝Stage 5 看到的真实正文。三者不得混用 |
| Planned Unit Structure | Stage 2 产出：本章分几个 Unit、每个 Unit 的功能、合并与拆分边界、承载的 Beat |
| MODE A／B／C | 参考场景的使用模式，见 §4 |
| Dialogue Class | 对白分级：LOCK／FRAME／FREE／SILENT，见 §7.3 |
| ACTION LOCK | Stage 2 产出：关键足球动作、行为结果、会影响后文反馈的关键句，各只留**一个**答案 |
| EXCLUDE | Stage 1 对候选的筛除记录（理由限于 §3 的九类）。与 Stage 2 的 DELETE 不同 |
| Model Execution View | Stage 3 产物 A，只给正文模型 |
| Audit View | Stage 3 产物 B，只留工作流 |
| Exit Gate | 每个 Stage 自己的出口自检，不过不得标 PASS |
| STALE | 上游版本更新后，下游自动失效的状态 |
| SUPERSEDED | 同一 Stage 被新版本取代的旧版本 |
| PLANNED_USE | 计划阶段记在本章文件里的「打算使用」，**不是**全局账本里的「已使用」 |
| REF_KEY | 参考书唯一身份，见 `REFERENCE_REGISTRY.md` |
| EFFECTIVE TURN（v1.16） | 一次真正的阅读状态变化（球权／站位／判断／意图／误判加深／新信息／情绪方向／对话改变决定／局面未落地但变化／结果落地／余味）。同义重复、重复解释、无新变化跟防／环境／看台不算 |
| SOURCE READING CHAIN | Stage 1：把选中参考 Scene 拆成 SRC-T01…，并计 SOURCE EFFECTIVE TURN COUNT／CORE／OPTIONAL |
| TARGET READING CHAIN | Stage 2：SRC-T → TARGET-T，标保留／替换／重建／删除。TURN RETENTION 是诊断不是 KPI |
| SCENE MOTION | 比赛／重要训练动作的位置—响应—空间—出球—结果链。禁止只写动作名称 |
| AFTERTASTE FUNCTION | 高潮后残留影响：谁承载、留下什么判断、允许哪一拍。禁止无功能 Texture |
| REFERENCE LOSS AUDIT | Stage 5：比较 Source Chain × Target Chain × 正文回拆 PROSE-T |
| T0（v1.16.2） | 重大跃迁的事件启动原因。可在前章、桥梁轻点或 HOLD，流水线必须有归属 |
| CAUSAL TRIGGER / WHY NOW | Stage 1–2 四问：REFERENCE WHY NOW／TARGET EQUIVALENT／CAUSAL FUNCTION／GAP STATUS |
| CAUSAL LOCK | 重大跃迁 PART B 之前的执行锁：WHY NOW／TRIGGER／BRIDGE／DECISION SOURCE／FORM DELETE／FUNCTION PRESERVE／HOLD |
| CAUSAL LOSS AUDIT | Stage 5：对照 T0／WHY NOW 与正文，查突然注意到、桥梁拍板、只抄召见表面 |
| SCENE ENGINE | 删人名后场景仍值得读的原因：压力、关系、竞争、误判、期待 |
| RELATIONSHIP CHAIN | R0 起始 → R4 场景结束后的关系微变化 |
| CARRY-OVER | 本章哪件具体事使下一章自然发生（非「又一天」） |
| SOCIAL ROLE AUTHORIZATION | Audit 授权人物功能与禁止升级边界 |
| LOGISTICS-ONLY CHECK | 到达换衣训练喝水离开流水账且无 ENGINE／关系／承接 |

---

## 3. Stage Responsibility Matrix（Stage 职责矩阵）

**新开指令的路径见 A49：Workflow 文首六步。** 下面 0A–5 只用来读旧执行区里的 Stage 名字，不要求新章再走一遍。

通用原则：

- 后一 Stage 只读前一 Stage，不得修改。
- Stage PASS 即 LOCKED；发现上游问题只能 `BLOCKED + RETURN_TO_STAGE_X`。
- 上游新版本追加后，下游自动 STALE。
- 每个 Stage 有自己的 Exit Gate（§5），不过不得标 PASS。
- 版本记录采用追加式（§6）。

| Stage | 名称 | 输入 | 产出 | 允许 | 禁止 |
|---|---|---|---|---|---|
| **0A** | 事实输入 | 正史、上一章正文、账本 | 上章结束点；当前属性、技能、卡；人物状态；已发生事实；账本摘要（近 3 章已交 Payload、Usage Log 摘要、关系连续性） | 记录**已发生**的事实 | 做参考选择；做本章设计；把计划当已发生 |
| **0B** | 本章规划边界 | 0A，加上用户、大纲、正史、上一章 | 本章结束点；下一章第一拍；HARD／SOFT／BEHAVIOR LOCK；用户指定禁项；章节功能；是否 `AUTHORIZED_SHORT_CHAPTER` | 抄录并标注来源 | **每一项必须标来源（用户／大纲／正史／上一章）。没有来源，不得 AI 自拟，只能 BLOCKED 并请示**。**正式比赛不得在未选 Primary Match Template 时自拟比分轨迹（v1.14.0）** |
| **MATCH-0** | Match Template Selection（仅正式比赛） | 0A、0B、赛季图、A/B/C 比赛目录 | 至少 3 个整场候选（实质字段，见 §7.15）；PRIMARY MATCH TEMPLATE；MATCH STATE SEQUENCE；MATCH PROGRESSION MAP；MATCH→CHAPTER SPLIT；Local Support 若用则带真实 Span | 换人物、主客、分钟、合法动作；Local Support 只换所列那一类动作 | 先定上下半场再找参考；把参考进球改成高出／扑出；把逆转改成小胜；一场拼多本不同比赛；三行 REJECT／SELECT；无源 Local Support |
| **1** | Reference Evidence／Candidate Qualification | 0A、0B、`REFERENCE_REGISTRY.md` | 候选清单；EXCLUDE 记录；选中 REF 块（REF_KEY、章、Paragraph IDs、原文范围、SOURCE METHOD 具体推进链、**PROCESS SKELETON（v1.13.2）**、**SOURCE READING CHAIN＋EFFECTIVE TURN COUNT（v1.16）**、重大跃迁另填 **CAUSAL TRIGGER／WHY NOW＋CAUSAL REF＋T0 归属（v1.16.2）**、Dialogue Dynamics、Action Chain、Scene Function／Payload／Texture、Prose Pattern、Density、Scene Result） | 先查完整 Scene Map／模块库；对选中的 REF **回取原文精读**；筛除候选；把参考拆成 Effective Turns；重大跃迁向前追溯最近一条启动前因 | 写本书最终对白；写最终执行区；决定「删掉后本书改成什么」；用 Function 概括替代 SOURCE METHOD；把拿球—转身—射门—进球算一个 Turn；把不可迁 FORM 连 CAUSAL FUNCTION 一起删 |
| **2** | Mapping & Decision（**唯一决策层**） | 0A、0B、1 | MODE 判定；SOURCE／SOURCE METHOD／TRANSFORMATION／TARGET MAPPING 四层；**TARGET READING CHAIN＋SCENE MOTION（v1.16）**；重要 Scene 填 **TARGET SCENE ENGINE＋RELATIONSHIP CHAIN＋SOCIAL ROLES＋HUMAN CHAIN（v1.16.3）**；章末 **CARRY-OVER**；重大跃迁 **TARGET 含 T0**＋GAP STATUS；KEEP／REPLACE／DELETE／HOLD 与原因；Drama／Inner／Emotion／Texture 挂 TARGET-Txx；Cross-Chapter Ledger；ACTION LOCK；Dialogue Class；**Dialogue Beat Map＋BEAT REALIZATION PLAN（含 Beat Compression，v1.13.1）**；**PROCESS MAPPING＋SCENE_SPAN_RECHECK（v1.13.2，对白压缩不得连带删过程）**；Planned Unit Structure；CAPACITY BY TURN；Planned Volume＝预测区间不是任务；STOP | 决定 Unit 怎么划、哪些可合并、对白分级、关键动作是否锁死；合法删除后检查剩余链是否仍有完整阅读过程；有效变化不足则下调容量档；FORM 删、CAUSAL FUNCTION 重建或 HOLD；ENGINE／关系／承接一并重建 | 改 S0／S1；只写功能概括；留二选一动作；自行并章；把计划登记进全局账本；**用对白压缩顺手删掉 Process Beat（v1.13.2）**；把完整 Scene 压成事件摘要；为凑字数发明第二层变化；为补 Why Now 发明伤病／报价／新管理层；只留 EVENT 链删 HUMAN 链 |
| **3** | Serialization | 0、1、2 | **Model Execution View**＋**Audit View**（§7）；E→T→REF 可追踪 | 照 Stage 2 序列化；按 Stage 2 已批准的 EMBEDDED／ACTION／IMPLICIT 合并实现；输出前跑 DIALOGUE REDUNDANCY CHECK；PART B 顶部写正文模型角色 | 重选参考；**自行删 Beat；把每个 Beat 逐项翻成一句台词；把 FRAME 写成逐项信息清单；按剩下的台词倒推一个更短的场景（v1.13.2）**；改 SOURCE METHOD；重新合并、拆分 Unit；重新设计；重写一套权威台词；自行补事实；把黑名单写进 Model View；把「制胜球／Peak」等审计词写进 PART B。信息不足只能 `BLOCKED → RETURN_TO_STAGE_2` |
| **4** | Pre-generation Validation | 0–3 | 逐项检查结果（§5.2）与 FINAL_STATUS | 只检查**指令理论上是否正确**；跑 EXECUTION STRICTNESS 与 Local Support 来源 | 改任何前置 Stage；修正文；评判尚未生成的正文 |
| **（正文）** | 正文生成 | **仅 Stage 4 PASS 后的 Model Execution View** | 正文 | 只改措辞；执行区已有的动作、结果、授权反应写成小说句 | 看 Audit View；超出 Model View 的事实、总结、心理、反应、比赛状态、收尾句 |
| **5** | Post-generation Prose QA | 真正生成的正文＋Stage 3 Audit View＋Target Reading Chain | 验收结果；**REFERENCE LOSS AUDIT（v1.16）**＋**CAUSAL LOSS AUDIT（v1.16.2，重大跃迁）**；通过后更新全局账本 | 先 DELETE，再 SHORTEN，再 LOCAL REPLACE；`REFERENCE_PROCESS_LOSS` 只局部重写缺失 TARGET TURN 对应 Unit；`CAUSAL_LOSS` 回 Audit／执行补 T0 归属，不发明触发器；`RETURN_TO_STAGE_X` | 改 Stage 0–4 已 LOCKED 的内容；因一句多余总结重写整场；为过程丢失或 Why Now 新增剧情／人物／系统／比赛结果／伤病／报价；在 PASS 之前更新任何全局账本 |

### Stage 1 允许的 EXCLUDE 理由（限这九类，每条须引用台账或锁）

1. Usage Log（已用、达上限）
2. 同构风险（近期章节重复同一种场面）
3. 高辨识风险（读者一眼认出是参考书名场面）
4. HARD_LOCK
5. 连续性冲突
6. 时间阶段不符
7. 前置条件缺失
8. 未来剧情泄露
9. 系统／人物机制不兼容

Stage 1 可以写「该候选不进入证据池，理由是第 N 类，依据 XXX」；**不得**写「应改成 XXX」。

### Stage 5 通过后才更新的账本

- `REFERENCE_USAGE_LOG.md`
- 关系连续性账本（Relationship Last Appearance）
- Cross-Chapter Payload Ledger（实际已交）
- `章节选用记录.md`
- 模块库的已用章／次数（`速查_本书已用章.csv`）
- GROW／TMK／BRO 等已用登记
- 其他「实际发生」账本

Stage 5 FAIL 或 REWRITE 期间，以上账本不动。

---

## 4. Mode Audit Matrix（MODE A/B/C 审计矩阵）

**MODE 在 Stage 2 判定**（依据 §70：高匹配参考场能直接逐段迁移→A；需补丁→B；需重构→C）。

图例：**必填**＝缺则 Stage 2 不得 PASS；**诊断**＝要看、要记，但不通过也不阻断，写入 WARN；**可选**＝需要时才做；**—**＝不启用。

**MODE A 不是放松事实与连续性。** MODE A 里「事实锁、禁项、连续性、跨章重复」全部必填；放松的只是「不必要的重构」。

| 审计项 | MODE A | MODE B | MODE C |
|---|---|---|---|
| SOURCE（REF_KEY、章、Paragraph IDs） | 必填 | 必填 | 必填 |
| SOURCE METHOD（具体推进链） | 必填 | 必填 | 必填 |
| 必要 Transform（KEEP／REPLACE／DELETE／HOLD） | 必填（只写确有改动的） | 必填 | 必填 |
| TARGET MAPPING | 必填 | 必填 | 必填 |
| 删改原因（DELETE／REPLACE 理由） | 必填 | 必填 | 必填 |
| STOP 条件 | 必填 | 必填 | 必填 |
| 连续性（上下章边界、人物、属性、技能、比分、系统） | 必填 | 必填 | 必填 |
| 禁项、HARD_LOCK、Ban-to-Prose 归 Audit View | 必填 | 必填 | 必填 |
| Cross-Chapter Novelty／Payload Ledger | 必填 | 必填 | 必填 |
| ACTION LOCK（无二选一） | 必填 | 必填 | 必填 |
| Dialogue Class（有对白时） | 必填 | 必填 | 必填 |
| Planned Unit Structure | 必填 | 必填 | 必填 |
| Relationship Continuity（涉及重要关系人物时） | 必填 | 必填 | 必填 |
| Planned Volume 与 Target（含 A3 检查记录） | 必填（简） | 必填 | 必填 |
| Capacity（合法功能层数、Function Audit） | 诊断 | **必填** | **必填** |
| Interaction（Type、Beat、Turn） | 诊断（有连续对白时） | **必填**（高互动场） | **必填** |
| 必要 Patch（对 A 直接迁移的局部修补） | — | **必填**（有补丁时） | — |
| Payload 审计、Payload Compensation | 诊断 | 诊断 | **必填** |
| Form／Function 拆分、Functional Compensation Map | — | 可选 | **必填** |
| Reconstruction chain（完整重构链、Scene Replacement Search） | — | 禁止整场推倒 | **启用** |
| Prose Volume Simulation | 诊断 | 诊断 | **必填** |
| Post-Match Impact Audit（满足触发条件时） | 按触发 | 按触发 | 按触发 |
| Reference Logic 完整性（§88 的每几段新信息、关系前进、外部露头） | 诊断 | 必填 | 必填 |

**升级规则：** MODE A 的诊断项若暴露「Capacity 明显变薄」「Beat 被压成播报」，不得硬过；必须在 Stage 2 升到 B（或回 Stage 1 换候选），升级后按 B 的必填列补齐，并追加新版本。MODE B 同理升 C。**降级不自动发生。**

**Stage 4 与 MODE 的关系：** Stage 4 的 CAPACITY、INTERACTION、PAYLOAD 检查，MODE A 只报 WARN，MODE B／C 判 FAIL。

---

## 5. Exit Gate Matrix（出口闸门矩阵）

**任何 Stage 自检不过，不得标 PASS。** Exit Gate 写在该 Stage 区块末尾，逐项 `[x]` 并附一句依据。

### 5.1 各 Stage 出口闸门

| Stage | 出口检查（全部通过才可标 PASS） |
|---|---|
| **0A** | ①上章结束点、属性、技能、卡、人物状态齐 ②「已发生事实」均来自正史或上一章正文，没有计划内容 ③账本摘要已列（近 3 章已交 Payload、Usage Log 摘要、关系连续性） |
| **0B** | ①每一项都标了来源（用户／大纲／正史／上一章） ②没有 AI 自拟项 ③`AUTHORIZED_SHORT_CHAPTER` 若出现，已附授权来源 ④用户指定禁项已原样抄录 |
| **1** | ①已按 Registry 核对参考范围，用 REF_KEY 记录 ②已查完整 Scene Map／模块库（含已用章／次数／上限） ③每个选中 REF 都回取了原文，有 Paragraph IDs 与具体 SOURCE METHOD ④EXCLUDE 只用九类理由并引用台账或锁 ⑤没有写「应改成什么」 ⑥**每个最终采用的参考 Scene 另有 PROCESS SKELETON，不只留 Scene Function（v1.13.2）** ⑦**主体 Scene 有 REFERENCE SOURCE BUNDLE，并做过容量比较；主源偏薄时至少比较过 3 个候选块（v1.13.6，§7.10）** ⑧**重大跃迁已填 CAUSAL TRIGGER 四问＋CAUSAL REF＋T0 归属；GAP＝CAUSAL GAP 不得出闸（v1.16.2）** |
| **2** | ①MODE 已判，并按 §4 填齐该 MODE 的必填项 ②SOURCE／SOURCE METHOD／TRANSFORMATION／TARGET MAPPING 四层齐 ③**无 unresolved action option**（ACTION LOCK 无「或／可选／三选一」） ④Dialogue Class 已定（LOCK 句原文已写出） ⑤Cross-Chapter Ledger 已过 ⑥Planned Unit Structure 已完成 ⑦Target 字数已按 A3 检查，没有未授权并章 ⑧HOLD／BAN 只出现在 Audit 侧字段 ⑨**每个 Dialogue Beat 都标了 Realization Type，并做过 Beat Compression**；EMBEDDED 的 Beat 写明与哪个 Beat 合并（v1.13.1） ⑩**PROCESS MAPPING 完成，SCENE_SPAN_RECHECK 已做**；对白压缩后有效 Process Beat 减少超过约 30% 的，已复核并写明保留或删除理由（v1.13.2） ⑪**每个有效 Beat 有 Reference Origin；主体 Unit 有 Primary；Coverage 达 §7.10 门槛；Audit View 有 PLANNED Reference Usage Ledger 和 Chapter Reference Summary（v1.13.6）** ⑫**REFERENCE TRACE PACK 八块齐全，且先于 Stage 3（v1.13.7，§7.11）** ⑬**每个 DELETE 拆过事实／功能；重量保留达标，或已写明找不到替代（v1.13.9，§7.13）** |
| **3** | ①没有改变 Stage 2 的任何决策 ②Unit 数量与边界符合 Planned Unit Structure ③无二选一动作 ④**Model View 与 Audit View 已分离**，Model View 不含黑名单、不含「没发生」类否定事件 ⑤对白完全照 Stage 2 分级，没有新写权威台词 ⑥Serialized Unit Granularity 合格（每个 Unit 一个核心功能；不同核心 Beat 未被合并；没有碎成一句一段） ⑦E→T→REF 可追踪（Unit 来源可为 REF 或 0B 起点／结束点，见 A15；**主体 Unit 仍须有 Primary，A26 修订 A15**） ⑧INPUT 版本等于上游当前版本 ⑨**DIALOGUE REDUNDANCY CHECK 无 HIGH**（§7.5）；FRAME 为核心意思＋语气，不是信息清单；没有 Beat 与台词一一对应的序列化（v1.13.1） ⑩**每个重要 Unit 同时有动作过程与对白计划**；Process Beat 没有因为台词变少而从「写」里消失（v1.13.2） ⑪**主体 Unit 有 SOURCE BOUNDARY；完整 Ledger 只在 Audit View（v1.13.6）** |
| **4** | 见 §5.2 全部项 PASS |
| **5** | 见 §5.4 全部项 PASS |

### 5.2 Stage 4 检查项（指令层，正文生成前）

| 项 | 检查 |
|---|---|
| TRACEABILITY | Model View 的 Unit → Stage 2 Target → Stage 1 REF（含 Paragraph IDs） |
| REFERENCE_MAPPING | 四层齐；SOURCE METHOD 不是 Function 概括 |
| TRANSFORMATION | DELETE 有原因；REPLACE 有替代；HOLD 未泄入 Model View |
| CROSS_CHAPTER_NOVELTY（Planned） | 计划交付的 Payload 不与近 1–3 章已交重复；层级升级带 Consequence／Status／Action |
| CAPACITY | 按 MODE（A 诊断；B／C 判定）；无 Single-Function Overexpansion 的计划；Target 不依赖填充 |
| INTERACTION | 按 MODE；Beat 与 Turn 合理；对白不是信息播报 |
| PROSE_SKELETON | 保留参考的段落推进；不是纯剧情提纲 |
| CONTINUITY | 上下章边界、人物、属性、技能、比分、系统 |
| VIEW_SEPARATION | Model View 无黑名单、无否定事件；Audit View 含 BAN／HOLD／DELETE |
| STALE_CHECK | 每个下游 INPUT 版本等于上游 Current Version |
| NEGATIVE_EVENT_TO_PROSE（指令层） | Model View 没有「没复盘／没人追问／不叫助理开会」类编号 |
| DIALOGUE_OVEREXPLICIT | 同一对白功能压成少数自然 Unit（通常 2–4 个）；无训话清单、无 FUNCTION-SPEAK；超出须 Stage 2 说明理由 |
| BEAT_REALIZATION_PLAN（v1.13.1） | Stage 2 每个 Dialogue Beat 有 Realization Type；Beat Coverage 只查功能（推进、态度变化、阻力、回应、结果），不查「每个 Beat 有没有一句台词」 |
| DIALOGUE_REDUNDANCY（v1.13.1） | 对 Model View 里每段对话跑 §7.5 五项（QUESTION-ECHO／NEGATION STACK／EXPLANATION STACK／INFORMATION MIRROR／BEAT RECITATION），无 HIGH |
| SCENE_THICKNESS（v1.13.2） | 每个主要 Scene：有发生过程，不只是事件结果；至少一次人物反应变化；有进入和退出；有动作结果或关系结果；没有因为压缩对白而删掉过程。本应展开的 Scene 若只剩触发→信息→结果，标 `PROCESS_BEAT_UNDERFILL` |
| SCENE_SEQUENCE（v1.13.3） | 主要训练场、比赛场：多个 Unit 连起来是同一场往下推，不是若干合格动作案例并排。中后段若用「后面几组继续／之后也是一样／接下来照旧」把连续过程收成摘要，标 `SCENE_SEQUENCE_THIN_FAIL` |
| SCENE_FLOW（v1.13.4） | 比赛与连续训练：相邻核心 Unit 之间有球权、站位、对手变化和时间上的连接，不是靠「随后／下一轮／之后／后段」跳到下一次主角触球。每个 Unit 都完整、整场仍像集锦，标 `SCENE_FLOW_UNDERFILL` |
| PROSE_RHYTHM（v1.13.5） | 主要比赛 Scene 有 SOURCE／TARGET RHYTHM，Stage 3 写了 RHYTHM，关键结果有爆点位置和合法回声，没有「每句一动作」的硬性提示。缺了标 `PROSE_RHYTHM_MAPPING_UNDERFILL` |
| REFERENCE_COVERAGE（v1.13.6） | §7.10 的十二项。任一项失败，Stage 4 不得 PASS |
| REFERENCE_TRACE_PACK（v1.13.7） | §7.11 八块齐全，逐拍表和容量结论能对上 Model View 的字数。缺包、假参考、用微动作凑百分比，Stage 4 不得 PASS |
| INLINE_REFERENCE_AUDIT（v1.13.8） | 最终交付文件含 PART A 六块和 PART B。来源写到书、章、连续范围。CORE 有主源。覆盖率有依据。字数不大于容量。只交执行稿，Stage 4 不得 PASS |
| SOURCE_PAYLOAD_RETENTION（v1.13.9） | 原 Span 的互动、反应、人物、节奏是否还在 Target 里。覆盖高但原场被掏空，Stage 4 不得 PASS |
| MATCH_TEMPLATE（v1.14.0） | 正式比赛有 Primary Match Template；比分轨迹、半场、进球顺序、胜平负与参考场一致；一场一个主模板。缺模板、进球改成高出／扑出、半场状态被改、多场拼接，Stage 4 不得 PASS |
| EXECUTION_STRICTNESS（v1.14.1） | PART B 顶部有正文模型角色；无「可以自然补反应」式开口；无审计词漏进 PART B；Local Support 有真实 Span 且与 Primary 拆拍；候选比较不是三行。缺源标 `LOCAL_SUPPORT_SOURCE_MISSING`。糊成「REF-ADAPT+Local Support」且未拆拍，Stage 4 不得 PASS。候选三行结束标 `CANDIDATE_REVIEW_FORMALITY_ONLY`。PART B 写「这是制胜球」标 `AUDIT_LANGUAGE_LEAK_TO_PROSE` |
| PROSE_UNIT_FRAGMENTATION | Unit 未碎成一句一段，也未吞并不同核心 Beat |
| UNRESOLVED_ACTION_OPTION | 全文无二选一动作、行为结果、关键反馈句 |
| GRANULARITY_RECHECK | 复核 Stage 3 的 Serialized Unit Granularity 自检 |
| VOLUME_FEASIBILITY | Target 在合法 Capacity 之内；低于警戒线时有 A3 记录或授权。v1.16：对照 EFFECTIVE TURN 档，不得把字数当完成条件 |
| READING_CHAIN（v1.16） | 每个 SELECT 主 Scene 有 SOURCE READING CHAIN＋TURN COUNT；Stage 2 有 TARGET READING CHAIN＋（比赛／重要训练）SCENE MOTION；CORE Unit 有 RHYTHM；Drama／Inner／Emotion／Texture 挂 TARGET-Txx。缺了标 `READING_CHAIN_MISSING`。PART B 负向禁项堆砌标 `NEGATIVE_PROMPT_COMPRESSION`（计划层） |
| CAUSAL_LOCK（v1.16.2） | 重大跃迁：PART A 有四问与 T0 归属；PART B 之前有 CAUSAL LOCK。缺＝Stage 4 不得定稿。GAP＝CAUSAL GAP 不得 PASS。源有 T0、Target 从召见才起＝`REFERENCE_CAUSAL_LOSS`。桥梁写成拍板＝FAIL |
| PROMOTION_GATE（v1.16.5） | 仅身份／机会／地位升级。CAUSAL LOCK 内四项都引用具体章事件。抽象评价或证据不够＝`CAUSAL_INSUFFICIENT`，Stage 4 不得定稿。参考两端结果差未标＝不得判匹配成功。同目标连章无新证据＝`EVIDENCE_STAGNATION`。处理见 A48。已发出的执行区不回炉 |
| SCENE_ENGINE（v1.16.3） | 重要 Scene：PART A 有 REFERENCE／TARGET ENGINE＋RELATIONSHIP CHAIN＋SOCIAL ROLES；EVENT 与 HUMAN CHAIN 并存。PART B 核心 Unit 有 ENGINE 摘要、CARRY-IN／OUT、LOCKED＋FREE 对白。章末 CARRY-OVER。缺 ENGINE＝Stage 4 WARN→重要 Scene FAIL。正文 logistics-only＝`LOGISTICS_ONLY_SCENE` |

只有 **Stage 4 FINAL_STATUS = PASS**，Model Execution View 才可交给正文模型。

### 5.3 FAIL 标签归属（按可判断的阶段）

| 阶段 | 标签 |
|---|---|
| **Stage 4（指令层）** | `REFERENCE_MAPPING_UNDERFILL`、`STAGE_BACKWRITE_FAIL`、`STALE_DOWNSTREAM_OUTPUT`、`TRACEABILITY_BREAK`、`NEGATIVE_EVENT_TO_PROSE_FAIL`、`DIALOGUE_OVEREXPLICIT_FAIL`、`PROSE_UNIT_FRAGMENTATION_FAIL`、`UNRESOLVED_ACTION_OPTION_FAIL`、`DIALOGUE_BEAT_LITERALIZATION_FAIL`（计划层：序列化把 Beat 逐拍显性化）、`INFORMATION_MIRROR_FAIL`（计划层）、`SCENE_SPAN_COLLAPSE_FAIL`、`PROCESS_BEAT_UNDERFILL`、`DIALOGUE_COMPRESSION_OVERREACH`（计划层，v1.13.2）、`SCENE_SEQUENCE_THIN_FAIL`（计划层，v1.13.3）、`SCENE_FLOW_UNDERFILL`（计划层，v1.13.4）、`PROSE_RHYTHM_MAPPING_UNDERFILL`（计划层，v1.13.5）、`REFERENCE_SOURCE_MISSING`、`REFERENCE_COVERAGE_UNDERFILL`、`REFERENCE_CAPACITY_UNDERFILL`、`TARGET_VOLUME_REFERENCE_MISMATCH`、`BRIDGE_OVERLOAD_FAIL`、`AI_FREE_CORE_FAIL`、`REFERENCE_USAGE_LEDGER_MISSING`、`REFERENCE_ORIGIN_UNCLEAR`、`REFERENCE_FRAGMENTATION_RISK`（计划层，v1.13.6）、`REFERENCE_TRACE_PACK_MISSING`、`PSEUDO_REFERENCE_FAIL`（计划层，v1.13.7）、`INLINE_REFERENCE_AUDIT_MISSING`、`REFERENCE_SOURCE_TOO_VAGUE`、`CORE_REFERENCE_MISSING`（计划层，v1.13.8）、`SOURCE_PAYLOAD_RETENTION_LOW`、`FUNCTION_LOSS_AFTER_DELETION`、`SHRUNK_DENOMINATOR_COVERAGE_RISK`（计划层，v1.13.9）、`MATCH_TEMPLATE_MISSING`、`MATCH_RESULT_OVERRIDE_FAIL`、`MATCH_STATE_MISMATCH`、`HALFTIME_STATE_MISMATCH`、`FINAL_RESULT_MISMATCH`、`GOAL_ORDER_MISMATCH`、`COMEBACK_FUNCTION_MISMATCH`、`PEAK_FUNCTION_MISMATCH`、`PROTAGONIST_ROLE_MISMATCH`、`MATCH_TEMPLATE_FRAGMENTATION_FAIL`、`LOCAL_SUPPORT_OVERREACH`、`SEASON_MATCH_MAP_MISSING`、`HISTORICAL_MATCH_UNAUDITED`（计划层，v1.14.0）、`LOCAL_SUPPORT_SOURCE_MISSING`、`LOCAL_SUPPORT_OVEREXPANSION`、`CANDIDATE_REVIEW_FORMALITY_ONLY`、`AUDIT_LANGUAGE_LEAK_TO_PROSE`（计划层，v1.14.1）；以及计划层的 `CROSS_CHAPTER_PAYLOAD_REPEAT_FAIL`、`REFERENCE_LOGIC_THIN_FAIL`、`LEGAL_CAPACITY_UNDERFILL`；以及 `REFERENCE_CAUSAL_LOSS`、`CAUSAL_GAP`（计划层，v1.16.2）；以及 `OUTCOME_GAP`、`CAUSAL_INSUFFICIENT`、`EVIDENCE_STAGNATION`（计划层，v1.16.5。正确标出结局差且目标结局不抬高，本项可通过） |
| **Stage 5（正文层）** | `AUTHORIZED_PROCESS_UNDERWRITTEN`、`SCENE_SPAN_COLLAPSE_FAIL`、`CAPACITY_UNDERFILL`、`OVER_SHORT_SENTENCE_DENSITY`、`PROSE_OUTLINE_EFFECT`、`ACTION_CHAIN_FRAGMENTATION_FAIL`、`AUTHORIAL_SUMMARY_INSERTION`、`RESULT_RESTATEMENT_FAIL`、`UNAUTHORIZED_REACTION_INSERTION`、`UNAUTHORIZED_PSYCHOLOGY_INSERTION`、`MATCH_STATE_INFERENCE_INSERTION`、`CAUSE_EXPLANATION_OVERWRITE`、`UNAUTHORIZED_CLOSING_SENTENCE`、`BRIDGE_OVERLOAD_FAIL`（正文层）、`LOCAL_SUPPORT_OVEREXPANSION`（正文层）；`BAN_TO_PROSE_LEAK_FAIL`、`BEHAVIOR_EXPLANATION_FAIL`、`LOW-INFO FILLER`、`SINGLE-FUNCTION OVEREXPANSION`、`DIALOGUE_BEAT_LITERALIZATION_FAIL`（正文层）、`DIALOGUE_OVEREXPLICIT_FAIL`、`INFORMATION_MIRROR_FAIL`、`FUNCTION_SPEAK_FAIL`、`SCENE_SPAN_COLLAPSE_FAIL`、`PROCESS_BEAT_UNDERFILL`（正文层，v1.13.2）、`SCENE_SEQUENCE_THIN_FAIL`（正文层，v1.13.3）、`SCENE_FLOW_UNDERFILL`（正文层，v1.13.4）、`PROSE_RHYTHM_FLATTENING_FAIL`、`ACTION_CHAIN_FRAGMENTATION_FAIL`、`PEAK_RHYTHM_FLAT_FAIL`、`REACTION_ECHO_UNDERFILL`、`EXECUTION_VIEW_TO_PROSE_TRACE_FAIL`（正文层，v1.13.5）、`REFERENCE_DRIFT_FAIL`、`REFERENCE_REALIZATION_UNDERFILL`（正文层，v1.13.6）；以及实际层的 `CROSS_CHAPTER_PAYLOAD_REPEAT_FAIL`、`LEGAL_CAPACITY_UNDERFILL`；以及五硬条、宪法禁词类；以及 `REFERENCE_CAUSAL_LOSS`、`CAUSAL_LOSS`（正文层，v1.16.2）；`ENGINE_LOSS`、`DRAMA_LOSS`、`RELATIONSHIP_LOSS`、`CARRY_OVER_LOSS`、`LOGISTICS_ONLY_SCENE`、`FUNCTIONAL_DIALOGUE_OVERLOAD`（v1.16.3）；`DECISION_EVIDENCE_LOSS`（正文层，v1.16.5） |

同一标签在两个阶段各判一次：Stage 4 判「计划」，Stage 5 判「实际」。

### 5.4 Stage 5 检查项（正文层，正文生成后）

输入：真正生成的正文＋Stage 3 Audit View。

| 项 | 检查 |
|---|---|
| BAN_LEAK | 按 Audit View 的 BAN／HOLD／禁项清单扫描，是否泄露（脚本扫字符串＋人工复核） |
| NO_NEW_FACT | 是否新增人物、剧情、系统、属性、数字 |
| REQUIRED_FACTS | Model View 里「必须发生的事实」是否都写到 |
| UNIT_COVERAGE | 每个 Prose Unit 是否都有对应正文，有无漏 |
| CROSS_CHAPTER_PAYLOAD | 实际正文是否复读近 1–3 章已交 Payload |
| LOW_INFO_FILLER | 是否有走路、换衣、喝水、天色、重复前文、否定事件填字 |
| BEHAVIOR_EXPLANATION | 行为变化是否被写成解释性对白 |
| SINGLE_FUNCTION_OVEREXPANSION | 一个薄功能是否被拉得过长 |
| ACTUAL_VOLUME | 实际字数与 Planned Volume／Target／警戒线对照 |
| ACTUAL_PARAGRAPH_DENSITY | 实际段落密度：句长、段落句数，符合 A1 |
| DIALOGUE_NATURALNESS | 对白是否像人说话；LOCK 句是否保留；SILENT 功能是否被写成了对白 |
| PROCESS_REALIZATION_QA（v1.13.2） | 正文是否：每个 Unit 只有一句摘要；对话自然但交流像瞬间完成；足球动作只剩接—传—走；缺对手反应、队友反馈、动作结果、场景进入或退出；执行区有完整过程，正文却压成结果说明。功能齐全但读起来薄 → 先判 `PROCESS_BEAT_UNDERFILL`，按 A22 补过程，不先加新剧情。训练或比赛中后段若用「后面几组继续」一类把连续过程收成摘要 → 另判 `SCENE_SEQUENCE_THIN_FAIL`，只恢复一个已批准的后续回合 |
| MATCH_FLOW_QA（v1.13.4） | 整段比赛连着读：球是否还在场上走；上一波是否影响下一波；对手是否按前面的事改站位；主角是否只在触球时才出现；非主角持球是否完全消失；时间是否靠「随后／之后／后段」硬跳。每一脚都完整但整场不连 → `SCENE_FLOW_UNDERFILL`。先补球权、队友下一步、对手站位、无球移动，不新增射门、犯规、进球、人物、战术、系统 |
| PROSE_RHYTHM_QA（v1.13.5） | 正文：连续「主语加一个动作」像分镜 → `PROSE_RHYTHM_FLATTENING_FAIL`；同一动作链拆成四句以上短句 → `ACTION_CHAIN_FRAGMENTATION_FAIL`；进球、射门、关键传球、扑救与普通传球同一节奏 → `PEAK_RHYTHM_FLAT_FAIL`；关键动作后直接切下一拍、没有合法回声 → `REACTION_ECHO_UNDERFILL`；读起来像在执行 U01、U02 → `EXECUTION_VIEW_TO_PROSE_TRACE_FAIL`。整章再读一遍：长短有没有层次，普通过程和爆点有没有区别，有没有蓄力、释放、回落，去掉 Unit 标题后像不像小说。像指令则 Stage 5 不得 PASS |
| REFERENCE_DRIFT_QA（v1.13.6） | 对照 Stage 3 的 SOURCE BOUNDARY。多出来的训练回合、比赛动作、生活互动、对白、心理、反馈、笑点、战术解释、新信息，标 `REFERENCE_DRIFT_FAIL` |
| REFERENCE_REALIZATION_QA（v1.13.6） | Stage 2 已选的过程、互动、反应、节奏、容量有没有真正进正文。审计表里有、正文只剩结果，标 `REFERENCE_REALIZATION_UNDERFILL`。通过后把 Ledger 从 PLANNED 改成 ACTUAL。正文未写完，不得把 PLANNED 当成已经使用 |
| DIALOGUE_REALIZATION_QA（v1.13.1） | 扫描正文：一问一答机械确认；连续否定；连续解释；同义复述；一人长时间单向训话；把执行指令逐条念出来；Beat 数量与台词数量近乎一一对应。命中且明显 → `DIALOGUE_BEAT_LITERALIZATION_FAIL`（REWRITE，只重写正文该段） |
| STOP_EXECUTED | 是否在 STOP 条件处停住，没有加戏 |
| REFERENCE_LOSS_AUDIT（v1.16） | 回拆正文为 PROSE-T，对照 SOURCE／TARGET READING CHAIN。参考和 Target 都有过程、正文压成摘要 → `REFERENCE_PROCESS_LOSS`。两以上必要 Turn 并进一句说明 → `TURN_COLLAPSE`。同一原理换词再讲 → `CONCEPT_DUPLICATION`／`SYSTEM_CONCEPT_DUPLICATION`。变化不足靠重复跟防／心理／看台扩容 → `LOW_CHANGE_PADDING`。多章同一 Reaction 模板 → `TEXTURE_TEMPLATE_REPEAT`。PART B 禁项堆导致最小化输出 → `NEGATIVE_PROMPT_COMPRESSION`。修复：只重写缺失 TARGET TURN 对应 Unit，不整章重生成，不新增主线 |
| CAUSAL_LOSS_AUDIT（v1.16.2） | 重大跃迁：源有无 WHY NOW；目标有无等价原因；是否只复制召见／上调／签约表面；FORM 是否连 FUNCTION 删掉；是否突然有人注意到；桥梁是否替决策人拍板；有无现实需求或前置压力；T0 是否无归属。任一命中＝`CAUSAL_LOSS`／`REFERENCE_CAUSAL_LOSS`。回 Audit／执行修复，不整章重生成，禁止发明伤病／报价／新管理层 |
| SCENE_ENGINE_AUDIT（v1.16.3） | LOGISTICS-ONLY CHECK 五问。`ENGINE_LOSS`／`DRAMA_LOSS`／`RELATIONSHIP_LOSS`／`CARRY_OVER_LOSS`／`LOGISTICS_ONLY_SCENE`／`FUNCTIONAL_DIALOGUE_OVERLOAD`／`NPC_LOSS_WARNING`（后二者 Stage 4 可 WARN）。修复：补 HUMAN 链／关系微变／承接／绑定重复位，不发明新主线 |
| EXECUTION_STRICTNESS_QA（v1.14.1） | 逐句：总结、复述、无授权反应／心理、比赛状态、因果、收尾、Bridge、Local Support。另查欠写（`AUTHORIZED_PROCESS_UNDERWRITTEN`）与碎句：连续三句以上＜约 12–15 字且非哨／比分／射门结果／对白 → `OVER_SHORT_SENTENCE_DENSITY`／`ACTION_CHAIN_FRAGMENTATION_FAIL`／`PROSE_OUTLINE_EFFECT`。修复已有较厚稿：①删越界句 ②合并碎短句。不得整章再缩。欠写则补全授权链，不新加事实 |
| 本书硬规则报告 | 【模块库】【主题复读】（`scan_theme_repeat.py`）【GROW/TMK/BRO】【五硬条】各一行，沿用 `ref-module-db.mdc` 与 `writing-constitution.mdc` |

结果：`PASS`／`REWRITE`（附具体行与原因；**先删句**，只动正文，不动上游）／`RETURN_TO_STAGE_X`（根因在上游时，追加新版本）。
**只有 Stage 5 PASS 才更新 §3 所列的全局账本。**

---

## 6. Chapter Workflow File（章工作流文件格式与追加式版本）

文件：`流水线/logs/chapter_XXX_workflow.md`。每章一个文件，内部分区，不拆散。

### 6.1 文件顶部：Current Version Table（必须有）

```text
## CURRENT VERSION TABLE
| Stage | Current | STATUS | INPUT versions | LOCKED |
|---|---|---|---|---|
| 0A | S0A.01 | PASS | — | YES |
| 0B | S0B.01 | PASS | S0A.01 | YES |
| 1  | S1.01  | PASS | S0A.01, S0B.01 | YES |
| 2  | S2.02  | PASS | S0A.01, S0B.01, S1.01 | YES |
| 3  | S3.01  | STALE | S2.01 | NO |
| 4  | —      | —    | — | — |
| 5  | —      | —    | — | — |
```

### 6.2 追加规则

- **旧版本保留，新版本追加。** 不覆盖、不删除。
- 新版本区块标题：`## S2.02｜Stage 2｜取代 S2.01｜INPUT: S0A.01, S0B.01, S1.01｜STATUS: PASS`。
- 旧版本区块标题改为：`## S2.01｜Stage 2｜STATUS: SUPERSEDED（被 S2.02 取代）`。其内容原样保留，不得改。
- 每个下游区块都必须记录 `INPUT_STAGE_VERSION`（它读取的上游版本号）。
- **STALE 自动生效：** 若下游 INPUT 记录的上游版本 ≠ Current Version Table 里该上游的 Current 版本，该下游自动 STALE。STALE 的区块不得标 PASS，不得继续往下执行，Model View 不得交付。
- Stage 4 与 Stage 5 必须核对 Current Version Table 与各区块 INPUT 版本。
- 重跑 STALE 区块：追加新版本，不改旧版本。

### 6.3 git

Stage 通过时可以提交 git，便于回看。**git 不是小说流程的硬性 FAIL 条件。** 真正的硬规则是：旧版本保留、新版本追加、下游版本依赖可验证、STALE 自动阻止继续执行。

---

## 7. Model Execution View／Audit View（Stage 3 的两份产物）

### 7.1 A. MODEL EXECUTION VIEW（只给正文模型）

必须**尽量纯正向**：写什么，而不是不写什么。包含：

1. **在场人物白名单**（用白名单代替「谁不要出现」的黑名单）
2. **必须发生的事实**（FACT LOCK，正向陈述）
3. **Prose Unit 列表**：每个 Unit 写功能、承载的 Interaction Beat、正向事件、（可选）Planned Volume
4. **Prose Skeleton**（段落推进的节奏骨架，来自 Stage 1 的 Prose Pattern）
5. **Dialogue Lock／Frame**（见 §7.3）
6. **动作顺序**（只写 Stage 2 已写死的唯一动作）
7. **STOP**（正向写：写到哪里为止）
8. 通用文风规则的极简引用（一句话指向 A1，不复制黑名单）
9. **AUTHORIZED READING CHAIN**（v1.16，每个主要 Scene）
10. **SCENE MOTION**（比赛／重要训练）
11. **RHYTHM**（每个 CORE Unit 必填；不得只留在 PART A）
12. **AUTHORIZED INNER／REACTION／DIALOGUE／AFTERTASTE**（白名单；未写＝不存在）

不得出现：「武磊不要出现」「系统不要弹」「没人来找他」「不要写 XXX」之类黑名单与否定事件。人物当场可见的克制，若有剧情功能，写成正向动作（停住、转身）。

### 7.2 B. AUDIT VIEW（只留在工作流，正文模型不看）

包含：

- BAN／HOLD／DELETE 清单与原因
- Cross-Chapter Payload Ledger（本章禁止再交的内容）
- 本章禁项（含用户指定禁项）
- FAIL 标签与对应检查
- **Stage 5 验收所需的扫描条件**（禁句字符串、必须出现的事实、Unit 覆盖表、Target 与警戒线、STOP 位置）
- 对应的 E→T→REF 追踪表

### 7.3 Dialogue Class（对白分级，在 Stage 2 定级）

| 级别 | 含义 | Stage 3 序列化方式 | 正文模型 |
|---|---|---|---|
| **LOCK** | 原句或核心措辞必须保留。通常只用于后文会引用或极关键的句子，每章尽量少 | 抄 Stage 2 的原文 | 必须原样或几乎原样 |
| **FRAME** | 核心意思和功能必须出现，措辞自由 | **只写核心意思＋语气，不写逐项信息清单（A18）**，不写成稿 | 自己组织语言，一两句说完 |
| **FREE** | 可以自然说，也可以省略 | 可只写一句提示，或不写 | 可说可不说 |
| **SILENT** | 该功能只能通过动作或叙述表达，禁止转成对白 | 写成动作／叙述的正向指令 | 不得写成对白 |

Stage 3 **不得重新写一套权威台词**，不得升降级，不得新增对白。

### 7.4 Prose Unit 条目格式（Model View 中）

```text
U05
功能：（一个核心功能，一句话）
Beat：（承载哪一次有效互动变化，若有）
写：（正向事件、动作顺序）
对白：LOCK「……」 / FRAME[信息点] / FREE[……] / SILENT
体量：约×××字（可选，来自 Stage 2 的 Planned Volume）
```

Audit View 里同一 Unit 的条目：`U05 ← T03 ← REF-XXXX（章、Paragraph IDs）｜BAN：…｜HOLD：…｜扫描：…`。

### 7.5 Dialogue Beat Realization Naturalization（v1.13.1）

核心：**Beat 是结构，不是台词。** 保 Beat，不保台词数量。

**① BEAT REALIZATION TYPE（Stage 2 在完成 Dialogue Beat Map 后，给每个 Beat 标一种）**

| 类型 | 含义 | 适用 |
|---|---|---|
| SPOKEN | 必须由一句实际对白完成 | 新信息必须明确传达；问题必须真的问出来；决定必须明确说出；后文会依赖这句话 |
| EMBEDDED | 不单独成句，嵌入相邻一句对白（须写明与哪个 Beat 合并） | 问题＋简单确认；确认＋附加限定 |
| ACTION | 由动作、停顿、眼神、转身、收起文件承担，不得强行变成台词 | 态度、收束 |
| IMPLICIT | 前一句已足以让读者理解，本 Beat 只在逻辑上存在 | 前文已完成该状态 |
| SILENT_RESPONSE | 有回应，但只用点头、停顿、继续动作完成 | 人物应承而不必开口 |

**② Beat Compression（进入 Stage 3 前，Stage 2 检查连续 2–4 个 Beat 能否自然合并）。** 优先压缩：问题＋简单确认；确认＋附加限定；同一立场连续三句解释；同一意思的否定连续出现；前一句已含后一句主要信息；双方没有新的立场变化；连续短句只为凑 Beat 数。

**③ Stage 3 权限：** 不得自己决定删 Beat；可按 Stage 2 已批准的 EMBEDDED／ACTION／IMPLICIT 合并实现。

**④ DIALOGUE REDUNDANCY CHECK（Stage 3 输出前；任一 HIGH 则不得 PASS）**

| 代号 | 症状 |
|---|---|
| A QUESTION-ECHO | 「照常？」「照常。」后一方没有新增限定、态度或结果 |
| B NEGATION STACK | 连续「不是 A」「也不是 B」「不是 C」，都服务一个功能 |
| C EXPLANATION STACK | 同一人物连续 3 句以上解释同一原则，对方中间无新回应（`DIALOGUE_OVEREXPLICIT_RISK`） |
| D INFORMATION MIRROR | A 刚说完，B 马上换词重复（`INFORMATION_MIRROR_RISK`） |
| E BEAT RECITATION | 明显对应出 Beat1 一句、Beat2 一句、Beat3 一句（`DIALOGUE_BEAT_LITERALIZATION`） |

**⑤ 自然对白七问（重要对话场景完成后）：** 不知道 Beat Map，这段像真人说的吗？有没有「其实不必说出口」的话？有没有连续两句只确认同一个意思？有没有一句可以自然吃掉下一句？有没有动作可以替代一句解释？有没有为保 Coverage 把潜台词写成明台词？删掉一句后信息和关系是否完全不损失？第 2／3／6 明显「是」→ 压缩。

**⑥ 不降低 Interaction Beat Coverage。** 阻力、转折、新信息、态度变化、结果都不得删；只规定它们不必每个单独说一句。Coverage 只查：信息有没有推进、态度有没有变化、阻力有没有存在、回应有没有完成、结果有没有落地。

**⑦ 与 v1.13.2 的仲裁：** 压对白，不压过程。DIALOGUE LINE COUNT 可以下降；PROCESS BEAT COUNT 不能无理由同步下降。见 §7.6。

### 7.6 Scene Span Preservation After Dialogue Compression（v1.13.2）

**三个量分开记**

| 量 | 含义 | 能否因对白压缩而下降 |
|---|---|---|
| DIALOGUE VOLUME | 实际对白句数、轮数 | 可以 |
| PROCESS SPAN | 一件事从开始到结束的有效变化数 | 不可以，除非 DELETE 写明场景不会变薄 |
| SCENE CAPACITY | 该场能承载的动作、信息、关系、反馈、状态变化总量 | 不与对白句数等价。8 句压成 4 句，不代表 8 层过程可以压成 4 层 |

**Stage 1 PROCESS SKELETON：** 每个最终采用的参考 Scene，在 SOURCE METHOD 之外按有效变化列出 P01、P02…（进入、察觉、反应、信息、确认、立场、结果、离场，只留参考里真正有的）。禁止只写 Scene Function。

**Stage 2 PROCESS MAPPING：** SOURCE PROCESS 映射为 TARGET PROCESS，每步 KEEP／REPLACE／DELETE／MERGE。MERGE 是表达上合并，功能仍须在正文可见。Dialogue Compression 只作用在对白层：两句可以并成一句，一个 Process 可以改由动作承担，但不能把四步过程并成一句旁白摘要。

**SCENE_SPAN_RECHECK（对白压缩完成后）：** 压缩前有多少 Process Beat、压缩后还剩多少；进入、察觉、第一反应、确认、立场变化、行为结果、收尾有没有丢；场景有没有退化成「信息通知」或「摘要」。有效 Process Beat 减少超过约 30% 时必须复核。30% 是报警线，不是机械删减额度。

**Stage 3：** 每个重要 Unit 同时读 TARGET PROCESS、DIALOGUE REALIZATION PLAN、动作与反应。职责是留下过程、压自然对白，不是按剩下的台词倒推更短的场景。Model View 里「写」与「对白」分开：谁进入、谁先注意到、谁停下、哪一步先放出信息、哪一步确认、哪个动作表现态度、谁结束这段交流、场景怎么退出。

**训练与比赛同样适用。** 动作链至少保留其中合法的：观察站位 → 调整 → 接球 → 对手反应 → 身体处理 → 出球结果 → 队友或教练反馈。不得为了简洁收成「接→传→走」，除非 DELETE 有理由。

**FAIL**

| 标签 | 定义 |
|---|---|
| SCENE_SPAN_COLLAPSE_FAIL | 原本有完整过程的场，Stage 2／3 或正文里只剩结果摘要 |
| PROCESS_BEAT_UNDERFILL | Scene Function 在，「怎么发生」明显不足 |
| DIALOGUE_COMPRESSION_OVERREACH | 为了少说话，把动作、反应、停顿、观察、结果一并删了 |

**Stage 4 SCENE THICKNESS CHECK：** 是否只有事件结果；是否有发生过程；是否至少一次人物反应变化；是否有进入和退出；是否有动作结果或关系结果；是否因为压对白而删了过程。只剩触发→信息→结果、而映射里明明有更多合法过程的，标 PROCESS_BEAT_UNDERFILL。

**Stage 5：** 见 §5.4 PROCESS_REALIZATION_QA。偏薄时按 A22 的顺序补，不先加新人物、新谈话、新心理、新系统、新训练项、新比赛信息。

### 7.7 Scene-Level Sequence Thickness（v1.13.3）

单个 Unit 合格，不等于整场在往下走。

主要训练场、比赛场要做两层检查：

1. **Unit 层：** 一个回合里是否有动作、对手或队友的反应、本人调整、球的结果、反馈。缺了按 §7.6 判 `PROCESS_BEAT_UNDERFILL`。
2. **Scene 层：** 这些回合连起来，后一个是否接在前一个的结果上。例如：第一脚急了被说，下一脚就先停；让过一次球被点出，再来的球对面贴得更早，这一拍还在，人还往空的一侧走。这是同一堂训练在推进。

以下写法把连续过程收成样例集合，标 `SCENE_SEQUENCE_THIN_FAIL`：

- 「后面几组继续」
- 「之后也是一样」
- 「接下来照旧」
- 以及同等的中后段摘要：只告诉读者「后来都如此」，不写出下一回合怎么发生

处理：从已经批准的过程里恢复**一个**完整后续回合，写清对手怎么变、他怎么接、球到了谁那里。不新开一个训练项目，不另加剧情。一场只补这一个回合，不要把后半段每组都展开。

### 7.8 Scene Flow Continuity（v1.13.4）

三个检查分开：

| 检查 | 问的是 |
|---|---|
| UNIT COMPLETENESS | 这一下动作自己完不完整 |
| SCENE SPAN | 这场从进入到退出完不完整 |
| SCENE FLOW | 相邻两下之间，球、人和时间有没有接上 |

正式比赛、训练赛、队内对抗、连续训练，相邻两个核心动作之间要能看出：上一波怎么结束，球到了谁那里，站位有没有变，对手有没有按刚才的事调整，本方怎么重新把球组织起来，主角怎么再次进入，下一脚为什么出现。不是每项都写长，但不能整段只靠「随后」「下一轮」「过了一会」「上半场后段」「之后」跳到下一次主角触球。

Stage 2 对比赛主体写出 SCENE FLOW PLAN：上一 Unit 怎么结束；球怎么进入下一 Unit；对手或队友有什么看得见的变化；下一次机会为什么出现。不新增事件。

Stage 3 把需要的连接写进 Unit 的「写」。不能留给正文模型自己补。

Stage 4 `SCENE_FLOW_CONTINUITY_CHECK`：相邻 Unit 有没有球权连接；是不是一串主角触球样例；球离开主角后是不是马上消失；对手调整有没有过程；时间是不是靠跳词硬接；整场像不像集锦。Unit 都过、整场仍像片段排列，标 `SCENE_FLOW_UNDERFILL`。

Stage 5 见 MATCH_FLOW_QA。整段连着读，不逐 Unit 打分。

修复顺序：已有的球权转换 → 队友接到以后的下一步 → 对手站位和贴防的变化 → 主角无球移动、再次进入 → 最后才看是不是缺新内容。不新增射门、犯规、进球、人物、战术、系统。

### 7.9 Reference Prose Rhythm Mapping（v1.13.5）

过程决定事情怎么发生。句群节奏决定读者怎么感觉到它发生。两者都要进正文。参考的是组织方式，不是原句。

Stage 1 对重要参考场另记 PROSE RHYTHM PATTERN，五项：句群形状、长短对比、爆点落点、反应回声的顺序、镜头从比赛到场边或从主角到对手再到结果的切换。不保存可替换名字的原句。

Stage 2 写出 SOURCE RHYTHM 和 TARGET RHYTHM，并决定保留、删除、替换。可迁移：长短比例、爆点位置、动作与反馈的顺序、场边切一下再回来、结果单独成句。不可迁移：措辞、比喻、口头禅、解说句、高辨识的固定说法。

Stage 3 的主要比赛 Unit 除了「写」和「对白」，还要有一句 RHYTHM，告诉正文模型这一组怎么组织。例如：接球到出球写成连续动作；结果用短句；紧跟一拍看台或场上反应。

文风：叙述用大白话。一个句子可以承载同一动作链里连续的两到三拍，只要主语、动作和因果清楚。短句只用于重音、转折、哨声、比分、结果、情绪爆点、停顿。普通过程用完整句。一段比赛里要有长短变化，不能全程短句，也不能全程长句。

层级（可按这场调整，不能把射门写成普通传球）：

- 普通推进：一两句写完组织，一句收结果，再进下一轮。
- 射门：机会出现，起脚和球路，门将反应，结果短句。
- 进球：机会，蓄力，起脚和球路，结果单独落下，队友或看台，比赛再开。
- 扑救：威胁，射门，门将动作，结果，下一拍。

参考场本身有反馈层时，Stage 2 要检查这场还能不能留。合法回声：队友一句、对手动作、门将、教练场边、看台短反应、观察者的动作、球重新开出。重要动作不能总是做完就切下一 Unit。清楚优先，但不机械拆句。保留句群结构，不保留原句。删无效重复，不删有效的起伏。

Stage 4：`PROSE_RHYTHM_MAPPING_CHECK`。没有 SOURCE／TARGET RHYTHM、没有 Rhythm 指令、仍写着每句一动作、关键动作没有爆点或回声，标 `PROSE_RHYTHM_MAPPING_UNDERFILL`。

Stage 5：见 PROSE_RHYTHM_QA。逐 Unit 之后再整章读一遍。

### 7.10 Reference Coverage + Usage Ledger（v1.13.6）

Reference Match 只说明找到了功能相近的场。Reference Coverage 说明这场的过程、互动、反应和节奏有多少真由参考提供。句子保持原创，不逐句仿写。

来源只有五种：REF-DIRECT、REF-ADAPT、REF-COMBINE、USER-FACT、BRIDGE。用户硬事实可以没有参考，但要把它扩成一场主体，仍要有参考过程。BRIDGE 只做短连接：捡球、重新站位、走路、坐下、起身、进出门、拿水、拿包。BRIDGE 不新增剧情、人物、判断、足球信息、训练项目、关系、心理、笑点、争执、反馈层或长期设定，也不计入覆盖。

**Stage 1。** 每个主体 Scene 写 REFERENCE SOURCE BUNDLE。PRIMARY 负责过程、跨度、互动、节奏、容量，记下书、章、Scene Span、过程、Payload、节奏。容量不够才写 SECONDARY，否则写 NONE。SUPPORT 只补一个局部动作，不能当成这场的来源。比较来源 Payload 和目标 Payload：动作、互动、信息、反应、人物、时长、环境、节奏。目标明显更大时，不得进 Stage 2，只能再找辅源、缩短场面、降低字数、删掉低价值场，或由用户允许后重分章。禁止交给正文模型补。主源偏短、互动或节奏不合时，至少再比 3 个候选块，记下来源、跨度、过程、容量、互动、节奏、人物是否兼容、前后章是否兼容、用或不用的理由。

**Stage 2。** 每个有效 Beat 标来源。核心比赛动作、核心训练动作、核心对谈、核心生活互动、关键反应、场边反馈、重要心理、关系变化、关键笑点、重要信息，不能完全没有来源。没有就继续搜、缩短、删除，或收成几十字的用户硬事实。覆盖门槛见 A26。USER-FACT 算合法来源，不代替过程。不够时的顺序：补主源或辅源，恢复过程，恢复互动和反应，缩短，降字数，最后才删场。一个主体 Unit 拼 4–5 个不同 Scene 才成立，标 `REFERENCE_FRAGMENTATION_RISK`，改找更完整的一场。PRIMARY = NONE 且角色是主体，标 `REFERENCE_SOURCE_MISSING`，Stage 2 不得 PASS。例外只是几十字的用户硬事实，例如公告栏上的一行时间。

Stage 3 之前，Audit View 必须有 REFERENCE USAGE LEDGER（此时是 PLANNED）和 CHAPTER REFERENCE SUMMARY。字段：UNIT ID、SCENE ROLE（主体／辅助／过渡）、PRIMARY、SECONDARY、SUPPORT、REFERENCE FUNCTION、MAPPING TYPE、TARGET COVERAGE、NON-REFERENCE CONTENT、CORE COVERAGE ESTIMATE、COVERAGE RISK、NOTES。汇总：主体／辅助／过渡 Unit 数；高／中／低覆盖；无参考主体；A–E 各用了多少；Primary 数、Secondary 数；Core Coverage；Bridge Load；User-Fact Load；Coverage Risk；Target Volume Risk；结论 PASS 或 REFERENCE_COVERAGE_UNDERFILL。

目标字数大于合法参考容量时，标 `TARGET_VOLUME_REFERENCE_MISMATCH`，把字数降到容量以内。优先级：合法参考容量，章节功能完整，目标字数，统一篇幅习惯。

**Stage 3。** 每个主体 Unit 给正文模型一段 SOURCE BOUNDARY：必须写的过程，允许的短连接，不能新增的内容。不把完整 Ledger 放进 Model View。没有来源、用户硬事实或允许的 Bridge，就不得为了字数、丰富、自然、完整或节奏往外加。

**Stage 4 不得 PASS，若：** 主体没有 Primary；Primary 不是连续块；Payload 不够又没有 Secondary；核心 Beat 没有来源；存在无来源的主体核心；Bridge 承担了主体容量；覆盖低于门槛；目标字数超过参考容量；Ledger 或汇总缺失；汇总不是 PASS；有「为了自然所以自己补」的主体。

**Stage 5。** 对照 SOURCE BOUNDARY 查擅自扩展（`REFERENCE_DRIFT_FAIL`）。再查选定的过程、互动、反应、节奏是否真的进了正文，有没有被收成结果（`REFERENCE_REALIZATION_UNDERFILL`）。PASS 之后 Ledger 改为 ACTUAL。

训练章要找连续训练块：进场、一轮、反馈、调整、再动作、收束。不能只用一次触球，剩下让模型补。公告、食堂、宿舍、通道、办公室若只有看一眼、说个时间、走开，容量就是这么小，不得撑大。生活感只来自参考里已有的生活动作、过程必需的动作、用户已给的事实、极短 Bridge。一个连续高匹配场，优先于两个互补场，优先于一堆碎片。

Stage 4 前先问：删掉所有模型自补的连接之后，主体骨架还在不在。不在，就是覆盖不够。

### 7.11 Reference Trace Pack（v1.13.7）

Stage 4 的 PASS 必须能被别人核对。Stage 3 之前，Audit View 写出 REFERENCE TRACE PACK。不放进正文模型看到的执行区。执行区仍只有事实、Unit、写、对白、Rhythm、Source Boundary、结束点。

顺序：Stage 2 决策 → Trace Pack → Stage 3 执行区 → Stage 4。缺这份包，标 `REFERENCE_TRACE_PACK_MISSING`。

八块依次都要有：

1. CHAPTER REFERENCE PLAN：每个 Scene 的角色（CORE／SUPPORT／TRANSITION）、要的过程、互动、反应、节奏、容量、优先参考书。
2. SOURCE CANDIDATE REVIEW：每个 CORE Scene 至少 3 个候选。每个候选写连续范围的起止动作、过程骨架、互动、反应、节奏、容量、兼容、用或不用。最后写选中的主源、辅源、支撑源。
3. SELECTED SOURCE SPANS：保留、替换、删除、HOLD 的过程编号，以及来源节奏。
4. SOURCE → TARGET PROCESS MAP：每个有效阅读变化一行，来源只允许 REF-DIRECT、REF-ADAPT、REF-COMBINE、USER-FACT、BRIDGE。后面单独列出全部无参考内容。这些内容自己能凑成一场，标 `BRIDGE_OVERLOAD_FAIL`。
5. REFERENCE USAGE LEDGER：每个 Unit 的主源跨度、哪些拍、覆盖比例和**计算依据**。CORE 低于 70% 必须说明为什么还留；理由只是「过渡」的，角色改成 TRANSITION。主体说不清的，不得 PASS。
6. CAPACITY／VOLUME CHECK：每个主体 Unit 和整章都写参考过程能撑多少字、执行区目标是多少、结论。撑不住就降字数或补辅源，不能 PASS 之后交给正文模型补。
7. CHAPTER REFERENCE SUMMARY：场景数、来源数、高低覆盖、三项覆盖、Bridge、User-Fact、有没有无来源核心、碎片风险、字数风险、PASS 或 FAIL。
8. STAGE 4 REFERENCE VERDICT：十项各 PASS／FAIL，最后是 STAGE 4 PASS 或 FAIL。FAIL 要指出 Unit。

以下不算参考：只写训练感、只写某一脚、只有一句相似动作、只有功能没有过程跨度、原文一个动作却扩成一场、账本和逐拍表对不上。标 `PSEUDO_REFERENCE_FAIL`。

有效 Beat 是新的阅读变化。编号、走动、抬头、把球停一下，不单独计入覆盖。

### 7.12 Inline Reference Audit（v1.13.8）

工作流里的 Trace Pack 继续保留，用来比较候选。用户打开的那份最终文件不能只有执行指令。

文件顺序固定：

1. PART A：第 44 章审计，第 45 章审计。每章六块：选定来源、过程骨架及采用／改写／删除／HOLD、逐拍对照、无参考清单、每个 Unit 的账本（覆盖率要写依据）、容量对字数、本章结论。
2. PART B：两章执行指令。

过程骨架只写摘要，不贴参考原文。PART A 用来核对来源是否存在，不交给正文模型改写。正文模型只执行 PART B 里已经映射好的目标过程。

过渡 Unit 可以没有主源，但要写明角色是过渡、来源是用户事实或短连接、合法字数，以及为什么它不占这一章的重量。CORE Unit 没有连续主源，Stage 4 不得 PASS。

来源不写到书名、章节和连续范围，标 `REFERENCE_SOURCE_TOO_VAGUE`。最终文件没有 PART A，标 `INLINE_REFERENCE_AUDIT_MISSING`。

Stage 4 同时要看到：审计已展示、主源明确、范围连续、逐拍对得上、覆盖达标、字数不超过容量、没有无来源的主体、执行区与审计区隔开。执行稿看起来完整，不能单独当作 PASS。

### 7.13 Source Payload Retention（v1.13.9）

覆盖率回答：留下来的内容有没有参考。保留率回答：原参考场有没有被删薄。

Stage 2 对每个 DELETE 写两行：删掉的事实；这拍还承担什么功能（场边回声、互动、态度、节奏、人物）。功能仍合法则不得整拍删除。顺序：保留功能并改事实 → 搜辅源 → 用本书合法事实替换 → 写明找不到再放弃。禁止交给正文模型补主体。

Stage 4 比较原 Span 与 Target 的过程、动作、互动、反应、人物、信息、时长、节奏。覆盖高、互动／反应／人物／节奏明显变薄，标 `SOURCE_PAYLOAD_RETENTION_LOW`。短过渡章允许保留率低于训练章，但要写明。

审计里要能看出：原有效拍数、保留、适配、替换、无替代删除。不得只报覆盖百分比。

### 7.14 Match Template First（v1.14.0）

正式比赛先定整场参考，再拆章。产物在 `流水线/reference_system/match_template/`。

优先级：本书长期硬事实 ＞ 主模板 ＞ 比分状态序列 ＞ 比赛功能 ＞ 过程 ＞ 局部动作 ＞ 旧章结构 ＞ 旧执行区 ＞ 旧正文。

A 优先提供射手进球、先丢后追、扳平、反超、绝杀。B 优先高比分、多次扳平。C 传球主导、队友包办进球的，不能当林浩主模板，可降为局部或场外。

Target 必须保持参考场的胜平负、半场状态、谁先进球、扳平、反超、绝杀。分钟可改。进球不得改成射偏或扑出。冲突时换模板，不改参考结果。

一场一个 PRIMARY MATCH TEMPLATE。Local Support 只换射门／过人等动作，不换比分节点。连续多场同一比分形状要换。

历史正式比赛先编目录、再 KEEP／PATCH／REBUILD，做连续性检查，用户确认后才改正文。第 46–47 章旧方案（C19 进球改高出）作废，重新选模板。

### 7.15 Execution Strictness（v1.14.1）

完整条文已吸收进 `FOOTBALL_WEBNOVEL_EXECUTION_MASTER_v1.15.md`。摘要：

正文模型只转写 PART B。未授权不得补作者总结、结果复述、反应、心理、比赛状态、因果解释、章末句。**已授权的动作链、球路、空间移动、防守／门将反应、授权反应、参考节奏必须写足。** 禁止把执行区链条收成一句剧情摘要。Beat 完成后立刻下一拍。Bridge 一句且不带新信息。Local Support 必须有书／章／Span，并拆成 Primary 拍与 Support 拍。候选比较必须实质字段。PART B 不写审计词。Stage 5 先删后改。删的是总结句，不是授权过程。

PART B 顶部必须有【正文模型角色】。章末必须 EXACT STOP。

**ANTI-FRAGMENTATION：** 执行区「动作链」是内容清单，不是一句一步的分段命令。同一链原则上 1–3 个完整句。短句锁节奏、停顿、句长，不锁通用事件措辞。原则：短句是高潮标点，不是正文默认句型。Stage 5 对已有较厚稿：删越界句＋合并碎短句，不再重新缩。

**正文生成（v1.15–v1.16）：** E1–E9＋E6.5 见 `FOOTBALL_WEBNOVEL_EXECUTION_MASTER_v1.15.md`。E 段 ≠ Pipeline Stage。v1.15.3 HUMAN NOISE。v1.15.5：完整反应链跟参考密度，禁止每场硬塞认知差。

---

## 8. Supersession Register（被取代条款登记）

状态说明：**SUPERSEDED**＝不再执行，保留为历史；**AMENDED**＝保留，但按本表修改的部分执行；**ABSORBED**＝内容并入本表，原条款不再单独执行。  
下表里的 `PATCH_*.md`／旧 MASTER 文件名是**历史名称**。现行目录已删除对应文件，只在 Git 可查。禁止把它们当 ACTIVE READ。

| 旧条款 | 状态 | 现由何处裁决 |
|---|---|---|
| MASTER §3「五本参考书的定位」中的参考范围、代号 | **AMENDED** | `REFERENCE_REGISTRY.md`；§3.1–3.6 的用途描述保留为历史说明 |
| MASTER §47「一条编号＝一个核心事实／功能单元（默认对应正文一段）」 | **SUPERSEDED** | §1 A2、§2 Prose Unit |
| MASTER §67「一编号一段的前提」「下游不能拆编号，上游就必须提前拆好」「一编号多拍风险＝HIGH 不得输出最终执行区」 | **SUPERSEDED**（其中「一条编号只承担一个主要阅读功能」「不同 Beat 不得并」精神保留） | §1 A2、A9；§5.1 Stage 3 出口 |
| MASTER §68 Authorial Freedom | **AMENDED**（v1.14.1 再收窄） | 对白受 Dialogue Class（A7）。自然语言自由**只等于措辞**。不得补执行区没有的事实、总结、反应、心理、比赛状态。见 A31、§7.15 |
| MASTER §82 Sentence Density Alignment | **保留并升格为唯一密度口径** | §1 A1 |
| MASTER §54.0「v1.12.24 强制顺序」、§54.1 的 Stage 映射 | **SUPERSEDED** | §3 Stage Responsibility Matrix。§54.1 旧步骤 1–23 仍是 Stage 内操作清单，但按 §3 重新归属：19r（粒度）→Stage 3 序列化后；20（备料审计区）→Stage 2 决策输出；21（最终执行区）→Stage 3 的两份视图；22→Stage 4 PASS 后；新增 Stage 5 |
| MASTER §70 MODE A／B／C | **AMENDED** | §4 Mode Audit Matrix |
| MASTER §88（v1.12.22）关于 TARGET 字数的部分 | **AMENDED** | §1 A3、A4。§88 其余（FACT≠FUNCTION≠LOGIC≠CAPACITY、行为变化 ACTION CONTRAST 优先、HOLD／BAN 为后台）保留 |
| MASTER §90 全部（90.1–90.5，含 v1.12.24 r1 四条修正） | **SUPERSEDED / ABSORBED** | §3 Stage 矩阵；r1 四条已吸收为 §5.1／§5.2 的检查项和 §7 的两份视图规格；r1 的「Prose Unit 默认独立／可轻度合并」表述由 §2 取代；r1 把「后台禁写栏」放在 Stage 3 同区的做法由 A6 取代 |
| `PATCH_STAGED_IMMUTABLE_WORKFLOW.md`（v1.12.24） | **SUPERSEDED**（文件顶部已加横幅） | 本文件 |
| `PATCH_FINAL_EXECUTION_GRANULARITY.md`、`PATCH_AUTHORIAL_FREEDOM.md` | **AMENDED** | A2、A7、A9 |
| `PATCH_HIGH_MATCH_DIRECT_MAPPING.md`（MODE A/B/C 定义） | **AMENDED** | §4 |
| v1.12.24 Stage 0「只记录输入」 | **SUPERSEDED** | Stage 0A／0B 拆分 |
| v1.12.24 Stage 1「禁止决定 KEEP／REPLACE／DELETE」 | **AMENDED** | A8：允许 EXCLUDE，仍禁止决定替代方案 |
| v1.12.24 Stage 3「普通句 18–40 字；段 2–4 句」 | **保留** | 与 A1 一致 |
| `.cursor/rules/plain-sparse-dialogue.mdc` 的「最高权重」「铁律一：一句一事·信息量放稀」「一段通常 1–2 句」 | **AMENDED** | A1：降为三条局部约束；铁律二、三、四继续有效 |
| `.cursor/rules/writing-constitution.mdc`「字数底线」「句子细则以 plain-sparse 为准」 | **AMENDED** | A3、A1 |
| `.cursor/rules/ref-module-db.mdc`「A–G 七本参考全部必读，禁止标选读跳过」 | **AMENDED** | A10、`REFERENCE_REGISTRY.md` |
| `参考模块数据库/章级精读入库说明.md` 的「七本全部必读」 | **AMENDED** | 理解为**入库义务**，不是每章检索或回取义务（A10） |
| 计划阶段直接登记 `REFERENCE_USAGE_LOG`／`章节选用记录`／GROW 的做法 | **AMENDED** | A11：Stage 5 PASS 后才登记 |
| A15「入口、过渡、章末可以没有参考」 | **AMENDED**（v1.13.6） | 过渡和几十字用户硬事实仍可以。主体 Unit 必须有 Primary，见 A26、§7.10 |
| 「这一章参考了某书」即可视为用了参考 | **SUPERSEDED**（v1.13.6） | A26：要算覆盖，并留下 Usage Ledger |
| v1.13.6 只在工作流末尾写覆盖百分比、不展示连续范围和逐拍表 | **AMENDED**（v1.13.7） | A27、§7.11：Stage 3 前必须有 REFERENCE TRACE PACK。百分比没有计算依据，或用微动作凑比例，不得 PASS |
| v1.13.7「审计包不放进最终执行文件」 | **AMENDED**（v1.13.8） | A28、§7.12：最终文件必须含 PART A。正文模型仍只执行 PART B |
| 「事实不能用就可以整拍删除」 | **AMENDED**（v1.13.9） | A29、§7.13：先拆功能。覆盖高不能代替重量保留 |
| 正式比赛先拆章再找局部动作；把参考进球改成高出／扑出 | **SUPERSEDED**（v1.14.0） | A30、§7.14：MATCH TEMPLATE FIRST |
| §68「执行区不是台词脚本、模型可自由补全阅读感」被读成可补总结／反应 | **AMENDED**（v1.14.1） | A31、§7.15：只改措辞 |
| Local Support 只写「改成适合主角的动作」 | **SUPERSEDED**（v1.14.1） | §7.15：必须有真实 Span |
| Stage 5 默认整段重写 | **AMENDED**（v1.14.1） | DELETE-FIRST |
| 字数范围（1500–2000 等）当作正文完成条件；Process Skeleton 可替代阅读过程 | **AMENDED**（v1.16.0） | A44：字数＝预测；SOURCE／TARGET READING CHAIN 是更高层时间线；`REFERENCE_PROCESS_LOSS` 只局部重写缺失 Turn |
| 继续新增 PATCH_v1.15.10+ | **SUPERSEDED**（v1.16.0） | 新规则改 Master；patch 目录 HISTORICAL |
| A22 补场景时先补过程 | **AMENDED**（v1.13.9） | 删拍时同样先保功能，再决定是否真删 |
| v1.13.4 的 SCENE FLOW（查球怎么接上，不查句子怎么组织） | **AMENDED**（v1.13.5） | A25、§7.9：另查句群节奏；废止「每句交代一件事」 |
| v1.13.3 的 SCENE_SEQUENCE（查是不是同一场在推进，不查两脚之间球怎么走） | **AMENDED**（v1.13.4） | A24、§7.8：另查 SCENE FLOW；`SCENE_FLOW_UNDERFILL` |
| v1.13.2 的 SCENE THICKNESS（只查单场有没有过程，不查多 Unit 是否连续推进） | **AMENDED**（v1.13.3） | A23、§7.7：另查场景级连续推进；`SCENE_SEQUENCE_THIN_FAIL` |
| v1.13.1 的 Beat Compression（只约束对白，未约束过程） | **AMENDED**（v1.13.2） | A20–A22、§7.6：压对白，不压 Process Span |
| v1.13.0 §7.3 对 FRAME 的「只写信息点」表述；v1.13.0 Stage 2 的 Dialogue Class 单表（只有 LOCK／FRAME／FREE／SILENT，没有 Beat Realization） | **AMENDED**（v1.13.1） | A17–A19、§7.5：FRAME 改为核心意思＋语气；Stage 2 增 BEAT REALIZATION PLAN |
| 旧版 MASTER v1.2–v1.12.24、各 PATCH、各 CHANGELOG | **保留为历史**，不改动内容 | 冲突时以本文件为准 |
| `PATCH_v1.14.1` ANTI-LABEL／碎句、`PATCH_v1.14.5`、`PATCH_v1.14.6`、`PATCH_v1.14.7` 作为平级外挂 | **ABSORBED**（v1.15） | `FOOTBALL_WEBNOVEL_EXECUTION_MASTER_v1.15.md` E3–E6、E8。补丁文件已删，只溯源 |
| A31／§7.15「未授权不得补反应、心理」被读成场上无人可评 | **AMENDED**（v1.15.3） | 禁作者总结与未授权心理。已授权人物对已发生事件的吐槽／误判见 A37、执行母表 E4 |
| v1.15.2「保内容」被读成可改写成 PRIMARY＋过程跨度 | **AMENDED**（v1.15.4） | A38：内容＋结构都保留。第12–17章 PART A 以 v1.14.2 七层为最低粒度 |
| v1.15.3「每个 Scene 通常 1–3 个 Human Noise Beat」 | **AMENDED**（v1.15.5） | A39、E6.5：完整链跟参考密度，禁止每场配额 |

---

## 9. Open Items（未解决冲突与需人工拍板）

### 9.1 需要你拍板

| 编号 | 事项 | 说明 | 我的倾向 |
|---|---|---|---|
| H1 | 参考书字母体系是否统一 | WF 与 DB 对 B／C／D 指不同的书，G 与 D 指同一本。本次只用 REF_KEY 与命名空间桥接，未改任何字母（见 `REFERENCE_REGISTRY.md` §3） | 暂不统一，靠命名空间规则运行；若要统一，需一次性改 `reference_map`、`chapters_craft`、精读文件名、历史章节引用，代价大 |
| H2 | REF-BIJIN、REF-ADLN 的调用方式 | MASTER 没收录这两本，WF 也无 Scene Map。我登记为「不必每章检索，仅缺口调用，经模块库」 | 保持，除非你要给它们建 WF Scene Map |
| H3 | 已有的第 40／41 章账本登记 | 第 40／41 章在计划阶段已写入 `REFERENCE_USAGE_LOG`、`章节选用记录`、GROW-131／132。按 A11，这些应为 PLANNED_USE。我没有动 | 回退成 PLANNED，待 Stage 5 通过再正式登记；或你认为已采用即保留 |
| H4 | A1 的「单句失控」阈值 | 初始值为单句约 60 字、或逗号串 4 个以上分句 | 先用这个值，用一两章看误判率再调 |
| H5 | 对白功能「通常 2–4 个 Unit」的数值 | 这是你上一轮提出的要求，我保留在 Stage 4 检查里，并允许 Stage 2 说明理由后超出 | 保持 |

### 9.2 已知但本次不处理的

- ~~第 40／41 章工作流与最终执行区是 v1.12.24 格式~~ **已处理：** 第 40、41 章已按 v1.13.0 重跑 Stage 0A–4。第 40 章 S0B.02 起追加（终点改为训练区出口，与第 41 章起点衔接）；第 41 章 S0A.01 起新写。`指令_第40至41章_最终执行区.md` 已换成 Model Execution View；旧版备份为 `指令_第40至41章_最终执行区_v1.12.24_SUPERSEDED.md`，不得交给正文模型。Stage 5 仍待正文生成后执行。
- 第 41 章对第 40 章结尾的依赖是 PROVISIONAL（取自第 40 章计划结尾）。第 40 章 Stage 5 若发现结尾改动，需追加第 41 章 S0A.02。
- H1–H5 在重跑时按「我的倾向」执行（H3：账本回退为 PLANNED_USE）。你若有不同决定，说一声即可调整。
- **MASTER 正文约 4000 行的旧条款没有逐条改写。** 我的做法是：不改旧文，而是在 §8 登记被取代项，并在副本里给冲突章节加横幅。未被登记、也不与本表冲突的旧条款（如 §83–§87 的场外容量、赛后影响、关系连续性）继续按原文执行。
- 第 12–39 章已完成的旧格式指令不追溯。
- WF 的 D／E 在第 51 章以后没有 Block Map（见 Registry §4）。

### 9.3 本次未发现的冲突

对 §1 列出的 A1–A14，当前没有发现尚未裁决的冲突。若后续发现，只能追加到 §1 或 §9，不得另开补丁。

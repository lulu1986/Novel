# PATCH v1.14.1｜EXECUTION STRICTNESS

> **v1.15：** 不再平级外挂。ANTI-LABEL／碎句规则由 `FOOTBALL_WEBNOVEL_EXECUTION_MASTER_v1.15.md` Stage 6／7／8 执行。本文件只溯源。MATCH TEMPLATE FIRST 仍由母表 A30 管上游选场。

地位：v1.14.0 之上的增量补丁。不推翻 MATCH TEMPLATE FIRST。并入母表 A31、§7.15。

双闸门：

- MATCH TEMPLATE GATE：比赛命运不能自由发挥。
- EXECUTION STRICTNESS GATE：正文句子不能自由发挥。

REFERENCE 决定比赛。FINAL EXECUTION 决定正文内容。正文模型只决定措辞。

---

## 正文模型角色

不是剧情策划、补全作者、二次创作。

是：FINAL EXECUTION VIEW → 小说正文转写器。

执行区没有的，不因为合理而补。已经表达的，不再总结。动作已说明态度，不再解释态度。比分已出现，不再解释比分。最后一个 Beat 写完立即停。

禁止自由发挥 **不等于** 把正文压成剧情摘要。

已授权的 Process、动作链、空间移动、球的移动、防守反应、门将反应、授权 Reaction、参考节奏，必须按 Reference Capacity 写足。

允许 AUTHORIZED PROCESS EXPANSION：不增加新事实，把已授权动作链完整写出来。

例：边锋停球 → 后卫扑 → 变向 → 中卫补 → 起脚 → 后门柱进球。不得收成「边锋过人后射门得分。」不得另加一次假动作、新人物、新心理、新评价、新战术意义。

STRICT CONTENT + FULL PROCESS。不是 STRICT CONTENT + THIN PROSE。

Fail：`AUTHORIZED_PROCESS_UNDERWRITTEN`；过程收成结果摘要：`SCENE_SPAN_COLLAPSE_FAIL`；合法容量没写满：`CAPACITY_UNDERFILL`（与 `LEGAL_CAPACITY_UNDERFILL`／`REFERENCE_CAPACITY_UNDERFILL` 同判）。

### ANTI-FRAGMENTATION｜句群保全

**短句是高潮标点，不是正文默认句型。**

执行区动作链是内容清单，不是一句一拍。连续动作（接球→带→防守靠近→变向→起脚）原则上 1–3 个完整句，不得拆成 5–8 个短句。

禁止：他接球。往前带。后卫来了。他一扣。过去了。起脚。

应写：他接球往前带，最后一名后卫迎了上来。等两个人靠近，他把球往另一侧一扣，从对方身侧过去，随即起脚。

独段短句只锁节奏、停顿、句长，不锁通用事件措辞。哨、偏、柱、扑、进、比分可以突然变短，但必须是场面句，不是 Beat 标签。

普通过程：18–40 字。连续动作：两三拍并一句。真正结果：突然变短。进球后：回到正常句长。

节奏正例（结果用动作写完，不再补标签）：

对面中场抬头看了一眼左路，直接把球送过去。左边锋退半步把球卸下来，右后卫刚扑上去，他已经把球往里一拨，顺势甩开了第一下防守。中卫补出来，他起脚，足球钻进球网。

正例（参考本身就这样收、且真是高潮，可留短句，仍不要再叠「球进」）：

足球撞在横梁内侧，弹进门线以内。  
裁判直接指向中圈。

禁止机械转写：

球进。  
1-1。

门柱。  
角球。

哨响。  
全场 2-2。

连续三句以上都少于约 12–15 字，且不是比分、哨声、射门结果、对白：必须合并。

已有较厚旧稿：只删越界句、合并碎短句。不得再重新缩。

Fail：`ACTION_CHAIN_FRAGMENTATION_FAIL`、`OVER_SHORT_SENTENCE_DENSITY`、`PROSE_OUTLINE_EFFECT`

### ANTI-LABEL｜事件词≠正文措辞（v1.14.4）

Final Execution 里的「球进／门柱／黄牌／角球／哨响／1-1／2-2」只锁功能。正文模型不得逐字抄成独段。

能用动作写出结果，就不要再补抽象标签。足球已经钻进球网，不得再补「球进」。横梁内侧弹进线内、裁判指中圈，可写「进球有效」，不必再写「球进」。比分嵌进场面或人物嘴一次即可。

若参考文已有成熟自然表达，优先保留其表达逻辑，不得压成通用 AI 标签词。

除非参考原文本身就是该短句，且确实承担节奏高潮。

Fail：`EVENT_LABEL_LEAK`、`GENERIC_GOAL_PHRASE`、`REFERENCE_PHRASE_FLATTENING`、`RESULT_LABEL_DUPLICATION`

---

## EXECUTION STRICTNESS GATE

位置：Stage 3 之后、Stage 4 强制子检查。不过不得把 PART B 交给正文模型。

FINAL EXECUTION VIEW IS COMPLETE.

未授权信息即使自然、合理、常见、能增强情绪、能让结尾完整，也不得补入。

### 禁止 AUTHORIAL SUMMARY

动作已表达事实，禁止总结句。例：纳乔贴边锋、内切被卡 → 不得写「对面的左路终于被限制住了」。中柱 → 不得写「差一点，但没进就是没进」。3-2 → 不得写「从半场 0-1 到现在 3-2」。

默认禁：「局面明显变了」「对面开始占据主动」「本方已经没什么可等的了」「比赛还没有结束」「压力来到了对面」「这一球太关键了」「这一脚改变了比赛」「他们终于……」「从……到……」「这意味着……」「这说明……」「显然……」「这一刻……」除非执行区明确授权。

Fail：`AUTHORIAL_SUMMARY_INSERTION`

### 禁止 RESULT RESTATEMENT

球进。1-1。之后不得写「比分被扳平」「双方回到同一起跑线」「比赛又有悬念了」。终场 3-2 之后不得写「比分没有再变化」「他们守住了胜果」「这场比赛最终以 3-2 结束」。除非执行区要求。

Fail：`RESULT_RESTATEMENT_FAIL`

RESULT ONCE IS ENOUGH.

### 禁止 UNAUTHORIZED REACTION

执行区没写的，不得补：没说话、笑、皱眉、点头、摇头、握拳、咬牙、愣、看了一眼、松了口气、站着没动。米格尔打飞 → 不得写「替补席上的林浩没说话」。Reaction 必须已在 Reference、User Fact 或 Final Execution。

Fail：`UNAUTHORIZED_REACTION_INSERTION`

### 禁止 UNAUTHORIZED PSYCHOLOGY

不得补：他知道／明白／意识到／觉得／很清楚／不甘心／有些兴奋／开始着急。

Fail：`UNAUTHORIZED_PSYCHOLOGY_INSERTION`

### 禁止 MATCH STATE INFERENCE

对手连续从左路进攻 → 不得写「对面的左路彻底活了」。两次被封 → 不得写「对面开始把禁区压得更紧」。落后继续攻 → 不得写「本方已经没有退路，只能全线压上」。

Fail：`MATCH_STATE_INFERENCE_INSERTION`

### 禁止 CAUSE / MEANING EXPLANATION

可以写边后卫提前、中场往前接。不得写「因为已经落后，他们没什么可等的了」。

Fail：`CAUSE_EXPLANATION_OVERWRITE`

### BEAT COMPLETE

动作＋结果＋授权 Reaction → 下一 Beat。禁止：授权拍 → 作者总结 → 结果复述 → 心理 → 再确认 → 下一拍。

ACTION IS ENOUGH.

### MINIMUM BRIDGE

Bridge 只做人从 A 到 B、球接到下一动作、时间进入下一拍。不得带新态度、心理、战术、比赛状态、反应、评价、事实。原则上 1 句。删掉仍连续则优先删。超载：`BRIDGE_OVERLOAD_FAIL`

### EXACT ENDING STOP

执行区最后一个 Beat 就是正文最后一个 Beat。禁止追加：身后比分没再变、声音还没散、没有回头、这一场终于结束、下一场还在等、谁也不知道接下来。

Fail：`UNAUTHORIZED_CLOSING_SENTENCE`

---

## Local Support 可追溯

必须写 LOCAL SUPPORT SOURCE：书、章、Scene、Span Start／End、L01…、Used Function、Not Used、Primary Match State 不得改什么。

禁止只写「改成适合主角的低射／过人」。

只能换：最后一脚射门、一次接球、一次过人、一次传球、一次跑位、一次门将处理。

不得：新进攻回合、第二次过人、新防守人、新配合、改比分、改谁进球、改 Goal Order、改 Peak、改半场、改终场。

Fail：`LOCAL_SUPPORT_SOURCE_MISSING`、`LOCAL_SUPPORT_OVEREXPANSION`

核心进球拆 T0xa PRIMARY 与 T0xb LOCAL SUPPORT，禁止糊成「REF-ADAPT + Local Support」。

---

## Candidate Review

每个候选至少：Match Type、HT、FT、Score Sequence、Goals、Assists、Function、Match Function、Stage、Role、Peak、Process、Risks、Reject／Select Reason。三行 REJECT／SELECT：`CANDIDATE_REVIEW_FORMALITY_ONLY`

---

## PART B 去审计化

PART A 可写制胜、Peak、Match Function。PART B 写场面结果（钻网、指中圈、进球有效），不写「这是制胜球」，也不写独段「球进。3-2。」当标签。

Fail：`AUDIT_LANGUAGE_LEAK_TO_PROSE`

少写「可以很激动／可以自然补反应／可以自由收束」。若允许，必须写 Allowed Reaction／Dialogue／Bridge 边界。

Model Execution View 顶部必须有【正文模型角色】和 EXACT STOP。

---

## Stage 5 DELETE-FIRST

顺序：1 DELETE 2 SHORTEN 3 LOCAL REPLACE 4 最后 REWRITE。

「从半场 0-1 到现在 3-2」直接删，不要改写成「他们终于完成了逆转」。

MODE A：能删一句不要改一段；能改三个字不要重写一句。

逐句查：A 总结 B 复述结果 C 反应 D 心理 E 比赛状态 F 因果解释 G 收尾 H Bridge I Local Support 漂移 J Execution→Prose。

每句：1 能追溯执行区？2 是否必要 Bridge？3 新事实？4 新态度？5 新心理？6 新比赛状态？7 解释已发生动作？8 重复刚写的结果？3–8 任一 YES → 优先删。

REDUNDANCY DELETE TEST：删掉后事实、动作链、对白功能、比分、Peak 仍完整 → 删除。不因为「写得不错」保留。

碎句检查：连续三句以上少于约 12–15 字且不是哨／进／偏／中柱／扑出／比分／对白 → 合并，不算「扩写」。

已有较厚旧稿：只做两件事——删越界句、合并碎短句。不得再整章缩。SHORTEN 只打越界总结，不打已授权过程。

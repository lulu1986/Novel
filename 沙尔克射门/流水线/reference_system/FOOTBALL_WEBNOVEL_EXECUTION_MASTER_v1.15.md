# FOOTBALL WEBNOVEL EXECUTION MASTER｜v1.15

从 v1.15 起，ANTI-LABEL／SYSTEM REWARD／NATURAL DIALOGUE／SCENE SPAN／DE-AI TRIM／HUMAN NOISE／REACTION GAP／REFERENCE DRAMA CHAIN／SHORT INNER／EMOTIONAL RHYTHM／**SCENE LIVENESS（v1.15.9）** **不再平级外挂**。规则内容保留，改为本文件内部阶段。历史补丁文件只作溯源，不单独定优先级。

正文模型唯一任务：把 Final Execution 写成能直接阅读的足球网文。不是重新设计，不是补剧情，不是为字数发明。

上游仍决定：剧情、本章事实、人物、比分、足球动作、系统、属性、Reference、STOP。  
本文件只管 **Final Execution → 正文**。选材、MATCH-0、出执行区，仍走 `MASTER_TABLES` 与各批最终执行区。

新问题优先改 Stage 内规则。只有全新场景类型才加 Special Scene Rule。不为普通文风再开独立 Patch。

==================================================
九段固定顺序
==================================================

**STAGE 1｜CONTENT LOCK**  
读 HARD FACT／DELETE／HOLD／EXACT STOP／Final Execution／continuity。产出可写边界。不得新增剧情、人物、比赛节点、射门、犯规、扑救、牌、角球、系统、技能、属性、数字、关系、承诺。DELETE／HOLD 不得经对白、心理、过渡偷写回来。

**STAGE 2｜MODE RESOLUTION**  
判 MODE A／B／C。MODE A：旧稿删非法、修事实、修连续即可，不得因新规则整章洗稿。MODE B：留可迁移，换冲突事实，只补真缺口。MODE C：可重组，仍不得新增事实。

**STAGE 3｜SCENE SPAN RESTORATION**  
检查节点有没有完整过程：进入→动作→直接反应→结果→接续→STOP。重复动作必须累积写出。活球写第二点、重开、重新组织。生活链、更衣室跨度不得清单化。只扩 AUTHORIZED PROCESS。

**STAGE 3.5｜MATCH DRAMA CHAIN（v1.15.6）**  
正式比赛／训练赛／队内对抗／试训对抗：Reference 不只保存 ACTION CHAIN（球怎么走），还必须保存 DRAMA CHAIN（谁先怎么看→谁判断错→谁采取动作→哪个足球动作打破判断→哪里假结束→哪里再起）。有完整戏剧推进的参考段，禁止压成接球→过人→回做→射门→补射。

预判、误判、轻视、紧张、针对、暂时松气、再次吃惊、改判断＝DRAMA FUNCTION，不得因「不是硬足球事实」从 Final Delivery 删除。`ACTION_ONLY_REFERENCE_MATCH`／`DRAMA_CHAIN_LOSS`。

ACTION ROLE 必须锁：谁回做、谁射第一脚、谁扑救、谁抢第二点、谁补射。参考是林浩回做→队友射门被扑→林浩补射，不得改成林浩自己射被扑再补。`ACTION_ROLE_DRIFT`。

重要动作若参考带意图，不得只留结果。中卫扑出＝不给起脚＋试图用身体把人留下，不能压成「中卫上来撞他」。

若存在危险出现→第一次化解→人物松气→第二危险：标记 FAKE END → SECOND RISE。扑出不是单纯过程节点，还承担一次错误释放。不得压成「射门被扑→补射」。`FAKE_END_LOSS`／`SECOND_BALL_FLATTENING`／`DRAMA_RELEASE_LOSS`。

Reaction 位置跟参考：认知差发生在动作前，就写在动作前。禁止机械改成进球后→门将懊恼→队友庆祝→教练点头。`REACTION_PLACEMENT_DRIFT`。REFERENCE PLACEMENT 压过默认庆祝反应。

比赛中允许观察者反应与足球动作交叉：判断→动作A→即时反应→动作B→判断改变→动作C→payoff。人物已授权、只围当前事件、不新增关系／履历／战术事实。完整「重视→轻视→针对→打脸→松气→二次打脸」跨多个 Unit 仍算 **1 条** Full Reaction Chain，不要拆成 3 条。

禁止旁白贴标签：「对手开始重视林浩」「他们低估了」「大家都没想到他会补射」。写成：教练叫人盯、球员嘴上不当回事、中卫扑出、门将扑完刚要起身、看台刚松口气、林浩已经到第二点。SHOW THE GAP，不要 LABEL THE GAP。

FORM DELETE（真实队名、纪录、女主、解说履历）≠ FUNCTION DELETE。戏剧功能可迁到已授权教练／对手／看台／队友。参考没有完整 Drama Chain，不要硬造。匹配链数量、长度、反应位置、释放节奏，不抄对白。

**STAGE 4｜DIALOGUE NATURALIZATION＋HUMAN NOISE（v1.15.3）**  
Payload 组织成自然问答。已知事实可进问句。答 1–3 个完整句。允许语言桥。禁止新增硬事实。导演说明不得进嘴。

人物不是传话筒。已授权人物、已授权场景内，允许少量 CHARACTER REACTION：即时吐槽、误判、偏见、猜测、幸灾乐祸、担心、顺嘴评价、对同一事件的不同看法。这些是闲话／态度，不视为新增硬事实。

允许人物判断错误。「他肯定撑不了几天」只是那张嘴这么想，不代表作者确认。禁止把人物猜测写成旁白事实。

Micro Reaction（一句顺嘴、一个眼神）按参考密度自然出现。完整 Reaction Chain 的条数、位置、是否开启，由 **Stage 6.5** 对参考连续范围计数决定。禁止每个 Scene 都硬塞认知差。不要所有人都评同一意思。不要连续弹幕。不要借闲话加新比赛事实、新背景、新关系、新长期判断、新承诺。未点名出场的人不得为凑闲话出场。系统揭晓、SILENT Unit、LOCK 问答阶段不必硬塞吐槽。

FACT must be locked. OPINION can be human.

**STAGE 5｜SPECIAL SCENE PROCESS**  
仅当该场景出现时触发。当前：SYSTEM REWARD。独处揭晓必须走 EXPECTATION SHIFT：奖励出现→先猜→名字→第一理解→技能名出现后修正→画面→属性→体感→当前用途。禁止开箱→卡名→属性→功能→关面板。`REWARD_REVEAL_COLLAPSE`／`SYSTEM_REPORT_DRYNESS`。明确授权的解释层优先于普通「禁止解释」。

**STAGE 6｜ANTI-LABEL CONVERSION**  
执行标签转成自然场面。动作已表达结果则 SHOW ONCE。不删过程，不改事实。参考原句自然且合法时，保留其表达逻辑，只禁泛化标签泄漏。

**STAGE 6.5｜REACTION GAP / COGNITIVE DIFFERENCE（v1.15.5）**  
FACT LOCKED. REACTION FREE WITHIN SCENE。已授权人物可对已发生事件产生不同甚至错误的即时理解：误判、猜测、担心、嘴硬、幸灾乐祸、偏见、顺嘴吐槽、熟人与陌生人不同、权威与旁观者认知差。不得新增事件、关系、背景、比赛事实、长期判断、人物、承诺。

密度跟参考走，不按固定次数。先数当前 Scene Match 连续范围里有几条完整 Reaction Chain。参考 0 条→默认不主动加完整链。参考 1 条→通常 1 条。参考 2 条→约 1–2 条。禁止因本条生效每个 Scene 都硬塞。

一条 Chain ≠ 几句对白。误判→加重→担心→熟人反应→权威反转，整体算 1 条。Micro（「又是他？」回头一眼）不算完整链。Full Chain 至少：表象→两个以上不同认知→升级或差异→payoff／纠正／反转。

优先认知差，禁止四人同夸「真勤奋」。人物可说错；禁止随后旁白「显然他不会停」。开启 Full Chain 必须有落点（教练一句、当事人动作、后续事实、熟人纠正、真相暴露）。禁止猜完场景直接结束。

位置跟参考功能节点走：参考是迟到误判→权威处理，不要机械改成射门误判。HIGH MATCH：数量和位置接近参考，内容换本书。MEDIUM：密度相似，位置可调。LOW：场景天然有差时才用，通常 0–1。一般章 Full Chain 0–2；普通场景多数 0。非群像吵闹场禁止连续多条完整链。学结构，不抄罚十圈／地图炮／固定骂法。

**STAGE 6.6｜SHORT INNER REACTION（v1.15.7）**  
给关键观察者补 1–3 句即时心理，避免比赛正文只剩动作和对白。只允许围绕当前现场：担心、怀疑、误判、松气、不服、短暂改判断。

不允许：长篇心理分析、新背景、新关系、人生总结、长期计划、作者替人物讲道理。

密度跟参考走。参考当前连续段有明显心理链，正文保留相近数量。参考没有，默认不开。每个 Scene 通常 0–1 个主要人物获得心理，一次 1–3 句。禁止人人都想一遍。`EVERYONE_HAS_THOUGHTS`／`INNER_REACTION_OVERUSE`。

优先：教练、关键防守人、门将、与主角最相关的观察者。

与 6.5 的区别：6.5＝不同人怎么看同一件事；6.6＝其中一个关键人物为什么会这么看。6.6 挂在 Drama Chain 的节点上，不另开一条 Full Chain。

允许少量网文口吻：「是不是自己想多了？」「这小子真有东西？」「总算挡住了。」「再让他过去就麻烦了。」不要连续使用「他意识到／他明白／他知道」。

比赛正文只有动作和对白、关键观察者完全无现场心理 → `MATCH_REPORT_DRYNESS`。心理写成作者讲道理 → `AUTHORIAL_OVEREXPLANATION`。

**STAGE 6.7｜EMOTIONAL RHYTHM & MISJUDGMENT PAYOFF（v1.15.8）**  
正式比赛／训练赛／对抗赛：动作链正确仍可能过干、过直。参考若依赖情绪推进，正文须保留：预期→自我安慰→错误判断→暂时释放→再次反转。这不是废话，用来拉长期待、给动作前因、给结果反差。

THOUGHT SWING：担心→自我安慰→仍不放心。不要压成「教练有些担心。」禁止单一结论。`FLAT_INNER_REACTION`／`SINGLE_NOTE_THOUGHT`。

OVERCONFIDENCE：轻视用短心理、身体动作、过快决定表现，不要标签「他不当回事／他低估了」。过度自信必须服务后面反转；没有 payoff 不要开。

HALF-BEAT DELAY：可拖半拍的位置＝教练布置后、防守人出击前、第一脚被扑后。不适合拖＝真正反转一瞬、补射、突然过人、最终判罚。BUILD SLOWER，PAYOFF FASTER。

FAKE RELIEF：第一层危险暂时解除后，门将撑地、后卫往外转、看台有人坐回去、一口气刚落下。然后马上 SECOND RISE。写成场面，禁止「大家都以为危险过去了。」`FAKE_RELIEF_LOSS`。

SECOND RISE：假释放后反转短、快、硬。前面可铺 3–5 拍，反转 1–2 拍。不要在 payoff 复述「因为他刚才一直在前插」。`PAYOFF_OVEREXPLANATION`／`SECOND_RISE_TOO_SLOW`。

REACTION MISALIGNMENT：进球后门将、中卫、队友、教练、看台不能同一情绪。`REACTION_UNIFORMITY`／`EVERYONE_HAS_SAME_EMOTION`。

节奏建议（非死字数）：铺垫 2／动作 3／错误释放 1／反转 1／落点 1。全过程一路平推 → `LINEAR_MATCH_PROSE`。

允许少量网文温度：「是不是自己想多了？」「就这身板？」「总算挡住了。」「这一下总该没事了吧。」每个核心段少量。禁止正文写「认知差／错误释放／二次反转」等审计词。

6.5＝谁看法不同。6.6＝其中一人当下想什么。6.7＝这些想法和反应在时间上怎么起伏。参考没有情绪链，不要硬造。

**STAGE 6.8｜HUMAN TEXTURE / SCENE LIVENESS（v1.15.9）**  
ACTION／DRAMA／INNER／EMOTION 都对，正文仍可能像精修录像或节点报告。Human Texture Beat＝不改变剧情、不新增足球事实，只围绕已发生事件的现场人味：顺嘴、多看一眼、摊手、看台争一句、回中圈闲话、被骗的人回头。不是新剧情。

五层不能互相替代：ACTION＝球怎么走；DRAMA＝为什么有戏；INNER＝关键人物当下为什么这么判断；EMOTION＝情绪波形；TEXTURE＝旁边的人怎么活。

密度：每核心场景 0–3 个 Micro Beat。参考没有则不开。一般动作前 0–1、动作中 0–1、动作后 1–2。只选 2–4 个最有价值的，不要把参考旁拍全部一一映射。`REFERENCE_SURFACE_OVERMATCH`。

禁止连续多章复制：门将拍地＋中卫摊手＋队友抱＋教练点头＋看台喊名字。`REACTION_TEMPLATE_REPEAT`。门将可站着、回头、喊人、调手套；防守人可回头、多看一眼、跟裁判说、下一回合提前卡位。

动作完成 ≠ 场景结束。已授权的 Reaction／Emotion／Texture／Aftertaste 必须写完再 STOP。`SCENE_AFTERTASTE_LOSS`／`SCENE_TOO_CLEAN`／`ACTION_ONLY_DRYNESS`。

允许 1 个极短即时复盘（1–3 句，队友↔主角或助理↔教练），帮读者确认刚才哪里妙。禁止战术说明书、禁止旁白「充分体现战术智慧」。

LIVENESS CHECK：①动作发生了吗 ②事前有预期吗 ③预期被改变了吗 ④事后有余味吗。重点比赛优先 1＋2＋3＋4。

系统独处用 EXPECTATION SHIFT，不用群体热闹。训练余波用行为＋一句「什么时候进去的？」不要旁白「因为昨天踢得好所以重视」。

热闹 ≠ 人人开口。一场 1–3 个小拍。对白可短、顺嘴、不完整。

Sentence Span **后置**：先把动作、Drama、Inner、Emotion、Texture 写完整，最后才并句。禁止为「不要碎句」提前删人味；也禁止为「生动」切大量短句。生动 ≠ 短句堆。`OVER_SHORT_SENTENCE_DENSITY`／`PROSE_OUTLINE_EFFECT`。

**STAGE 7｜PROSE GENERATION＋SENTENCE SPAN（v1.15.1；v1.15.9 后置）**  
先按网文节奏把授权内容写完整（动作、Drama、Inner、Emotion、Human Texture、余味），**再**做句法整理。Sentence Span 不得提前主导内容生成。普通叙事默认 **15–35 个汉字**。同一动作链写成完整句，不要每动一句。

短句只留给：哨、柱响、进网、关键对白、名字揭晓、强停顿、章末。禁止为「网文节奏」把普通过程拆成「他抬头。看了一眼。没说话。」应写成「他抬头看了一眼，没说话，又把视线收了回去。」

连续两句都少于 12 字且不是上列例外 → 优先合并。连续三句都少于 15 字 → `OVER_FRAGMENTED_PROSE`，重写成 1–2 个完整句。生成后随机抽 3 段普通叙事，超过一半句子少于 15 字 → `SHORT_SENTENCE_DENSITY_FAIL`。

**STAGE 8｜DE-AI TRIM**  
先写完整过程，再删重复，再并机械短句。不得把 Scene 压回节点摘要。`OVERTRIM_SCENE_SPAN`。不得把有功能的误判、有 payoff 的心理、余味小交流、场边即时复盘、假释放、Reaction Misalignment、关键 Human Texture 当冗余删掉。

SHOW ONCE。动作已表达结果，禁止再补抽象确认：「拿到黄背心」后再写「进入了首发」；球进网＋庆祝后再写「比分变成零比一」；十一人一起出门后再写「没有换人」。`RESULT_RESTATEMENT_FAIL`／`FACT_CONFIRMATION_REDUNDANCY`／`FUNCTION_DOUBLE_WRITE`。

同一含义禁止动作一次＋作者解释一次：「走到替补一排」后再写「失去了首发」；对白「往他脚下给」后再写「意思是不再传身后」。`SECOND_EXPLANATION_REDUNDANCY`／`DIALOGUE_PARAPHRASE_REDUNDANCY`／`MEANING_OVERWRITE`。

审计锁（不换人、仍 0-1、还是首发、控球仍 51、没有开箱、记者没进更衣室）不是默认正文。人物没看见、没读到、没说出口，就不要写。`AUDIT_LOCK_LEAK`／`EXECUTION_CONFIRMATION_LEAK`。

连续三个以上普通动作短句优先合并（球袜、护腿、鞋带合成一句）。哨、柱响、进网、名字揭晓、强停顿、章末可短。`MECHANICAL_SHORT_ACTION_STACK`。

「没有……只是……／并没有／没再／反而／随即／很快」允许，但不得章内高频。能靠点头、站着看完成的，删对称半句。

不要替读者总结：广播念到他后再写「这次不是替补」；进网后再写「现在落后了」。`READER_HANDHOLDING`。禁止作者讲道理：「天气不能当借口」「这意味着」「足球不会骗人」。要落就落在腿发沉、球弹回来。`AUTHORIAL_MORAL_INSERTION`。

**STAGE 9｜POST-GENERATION QA**  
查 FACT、STOP、Scene Span、对白、Human Noise、Reaction Gap、Match Drama、Short Inner、Emotional Rhythm、Human Texture、Anti-label、De-AI、连续三拍换名。Span 已补不得再压；对白已自然不得再拆电报；标签已转换不得再写成比分标签。闲话已写出不得再收成作者确认。反转后不得旁白再解释。核：参考几条完整 Chain、正文是否明显更多、是否同一意思、是否递进／认知差／payoff、是否新增硬事实。

比赛章加核：ACTION／DRAMA／INNER／EMOTION／TEXTURE 五层是否互相替代成只剩球路；事前预期有没有被改变；动作后有没有余味；是否章章同一套庆祝；系统章是否奖励报告；训练章是否流水账；并句时是否把活气删掉；Human Texture 是否偷加硬事实。 SCENE LIVENESS：1＋2＋3＋4。

生成后搜：没有／只是／只／并没有／没再／反而／随即／很快／这意味着／这说明／显然／终于／还是／依然。不是全删。问：是否重复功能、是否作者解释、是否锁泄漏、能否靠前一句动作表达、三短句能否并。确认句优先删。对白后翻译优先删。对称结构优先改句式。

==================================================
冲突
==================================================

SCENE SPAN vs DE-AI → Span 优先。DE-AI 只删重复。  
STRICT vs NATURAL DIALOGUE → 锁事实；对白只有语言组织权。  
STRICT vs HUMAN NOISE → 禁的是作者总结、未授权心理、未授权人物。已授权人在已授权场里对已发生事件的吐槽／误判／担心，算 CHARACTER REACTION，不算补硬事实。  
HUMAN NOISE vs CONTENT LOCK → 闲话不得改比分、进球、关系、系统、名单。  
HUMAN NOISE vs DE-AI → 不同人的看法不是二次解释，勿当复述删掉。人物猜完，旁白不得坐实。  
STAGE 6.5 vs STAGE 4「每场 1–3 拍」→ 密度跟参考。6.5 压过配额。参考没有完整链则不硬塞。  
STAGE 6.5 vs DE-AI → 反转后禁止「显然」类旁白坐实。  
STAGE 3.5 vs STAGE 6.5 → 跨 Unit 的一条 Full Drama Chain 仍算 1 条，不要拆配额。参考把认知差放在动作前，不得为「进球后才反应」挪位。  
STAGE 3.5 vs DE-AI → 穿插在动作里的观察者反应不是二次解释，勿当复述删掉。禁止用旁白「对手重视了」代替场面。  
STAGE 6.6 vs STAGE 6.5 → 6.5 管谁和谁看法不同；6.6 只给其中一个关键人物 1–3 句为什么。不要把 6.6 扩成第二条 Full Chain。  
STAGE 6.6 vs DE-AI → 人物现场心理不是作者二次解释。删的是「这意味着／显然他不会停」，不是「是不是自己想多了」。  
STAGE 6.6 vs CONTENT LOCK → 心理不得偷写新背景、新关系、长期计划、未授权事实。  
STAGE 6.7 vs STAGE 6.6 → 6.6 给句子额度；6.7 要求那几句有摆动和半拍，不要把额度写成一句结论。  
STAGE 6.7 vs DE-AI → 假释放场面不是二次解释，勿当复述删掉。删的是「大家都以为没事了」标签。  
STAGE 6.7 vs INNER OVERUSE → 起伏靠位置和半拍，不靠人人加心理。  
STAGE 6.8 vs STAGE 6.6 → 6.6 是关键人物心里；6.8 是边缘的人做什么、说什么、留下余味。  
STAGE 6.8 vs STAGE 6.7 → 6.7 管波形；6.8 管松气时谁撑地、谁往外转。  
STAGE 6.8 vs SENTENCE SPAN → 先写人味，后并句。禁止为 15–35 提前删余味。  
STAGE 6.8 vs DE-AI → 有功能的小拍不是二次解释。  
STAGE 6.8 vs CONTENT LOCK → Texture 不得新增进球、换人、系统、关系、承诺。  
MODE A vs DE-AI／HUMAN NOISE／REACTION GAP → MODE A 优先。旧稿已自然不得为大一统风格大改；不为补闲话或认知差整章洗稿。  
SPECIAL SCENE vs 普通禁止解释 → 该场已授权解释层优先。  
ANTI-LABEL vs 参考原句 → 合法自然表达优先；只禁泛化执行标签。

比赛执行优先级：HARD FACT ＞ ACTION ROLE ＞ ACTION CHAIN ＞ DRAMA CHAIN ＞ EMOTION MAP ＞ INNER REACTION ＞ HUMAN TEXTURE ＞ Sentence Span ＞ De-AI。

CONTENT LOCK＝能不能写。  
SCENE SPAN＝授权内容写不写完整。  
SENTENCE SPAN＝普通句子写多长、能不能并。  
NATURAL DIALOGUE＝人怎么说。  
HUMAN NOISE＝人对已发生事件怎么评、怎么猜、怎么错。  
REACTION GAP＝同一事件下不同人理解不同；完整链跟参考密度，必须有落点。  
MATCH DRAMA＝球路之外的判断／误判／针对／假结束／再起；与 ACTION ROLE 一起从参考迁过来。  
SHORT INNER＝关键观察者 1–3 句现场心理，解释他为什么会这么看；参考没有则不开。  
EMOTIONAL RHYTHM＝心理摆动、半拍、假释放、快反转、反应错位；让爽点不一路平推。  
HUMAN TEXTURE＝主动作外的现场小拍、余味、一句即时复盘；不改剧情。  
SENTENCE SPAN＝内容写完后再并句；短句只给哨／进网／红牌／反转／LOCK／章末。  
ANTI-LABEL＝结果怎么呈现。  
DE-AI＝写完有没有多余解释。  
DE-AI 并短句时不得把已授权过程删掉。

禁止互相抵消：一边展开、一边全部压短、一边自然连接、一边把连接全删。

==================================================
PART A｜REFERENCE AUDIT PRESERVE（v1.15.2）
==================================================

AUDIT ONLY ≠ 可删。NOT FOR PROSE ≠ 可压缩。  
PART A＝WHY／SOURCE／AUDIT。PART B＝WHAT／HOW／EXECUTION。正文只跑 PART B，工作流必须完整保存 PART A。

规则整合 ≠ 项目审计数据整合。MASTER 可精简重复规则，不得精简章节 Reference Audit、SELECT／REJECT／HOLD、DELETE 逐项、Process Span、容量。

剧情与选材未改时，升版默认 **PRESERVE VERBATIM** PART A，只改 PART B 文风规则。不得为更短、更整洁、省 token 删审计。新版 PART A 无故比旧版短＝`AUDIT_REGRESSION_FAIL`，回滚旧审计。

必须保留：候选 SELECT／REJECT／HOLD（不得只留 SELECT）；PRIMARY 具体到书／章／Scene 与分工；过程跨度不得压成「比赛日流程」；DELETE 逐项（防止重跑漏回）；HOLD 的未来章边界（只在 PART A，不得漏进 PART B）。容量保留，不是灌字目标。

禁止：PART B 已完整就反过来删 PART A；DELETE 已在 PART B 禁掉就删账本；REJECT／HOLD 没用就删；Scene Span 进 PART B 就压缩 Audit 过程。

==================================================
PART A｜AUDIT SCHEMA PRESERVE（v1.15.4）
==================================================

v1.15.2 保内容。v1.15.4 保结构。两者同时生效。

AUDIT PRESERVE ≠ 只不删句子。还＝不降结构粒度。旧版已有的审计字段，就是升版最低保留粒度。

若上一版 PART A 已有：选定来源、候选 SELECT／REJECT、过程骨架、P-ID、KEEP／ADAPT／DELETE／HOLD、逐拍对照、无参考清单、Unit 账本、CORE／覆盖度、容量、结论、PASS／FAIL——新版默认全部保留。不得因 MASTER 更简洁，把多层 Schema 降成 PRIMARY＋分工＋过程跨度＋DELETE＋HOLD＋容量。

升版步骤：①复制旧版 PART A 完整 Schema ②只改发生变化的字段 ③Reference／Process／Unit 未变则字段原样继承 ④禁止把详细 Audit 改写为简版。旧版比新版详细且用户未授权简化＝`AUDIT_SCHEMA_REGRESSION_FAIL`，回滚旧 Schema。

PRIMARY 不能替代候选审计。过程跨度不能替代 P-ID 表。容量不能替代粒度。PART B 写清不能作为删 PASS／FAIL 的理由。

简版只允许：用户明确说「简化审计／压缩 PART A／改成简版」；或该章从未建立过详细 Schema 且用户允许简版。其余 DEFAULT＝FULL AUDIT。

既有七层的推荐结构：1 选定来源（PRIMARY／连续范围／候选1–3／辅）→ 2 过程骨架（P-ID＋KEEP／ADAPT／DELETE）→ 3 逐拍对照 → 4 无参考清单 → 5 Unit 账本（CORE／覆盖）→ 6 容量 → 7 结论（PASS／FAIL）。HOLD／DELETE 可单列或留在对应字段。

比赛章若参考含明显戏剧链，PART A **另加** `## DRAMA CHAIN`（D01 初始判断→D02 认知差→D03 针对→D04 第一次反证→D05 假结束→D06 第二次反转→D07 落点），并在 Unit Ledger 标明覆盖。这是加字段，不是压七层。PART B 对应 Unit 必须写 **MATCH DRAMA**，正文模型必须执行这条链，不能只执行足球动作。

参考若明显依赖情绪推进，PART A **再加** `## EMOTION MAP`（E01 警惕→E02 自我安慰→E03 轻视→E04 准备压制→E05 第一次失手→E06 短暂松气→E07 发现不对→E08 反转完成）。EMOTION MAP ≠ DRAMA CHAIN：前者是情绪怎么变，后者是戏发生了什么。PART B Unit 写 **EMOTION**。参考没有则不加，不要硬造。

参考若靠旁拍／余味读起来活，PART A **再加** `## HUMAN TEXTURE MAP`（H01–H0n）。一般只选 2–4 个最有价值的。PART B 写 **TEXTURE**／**AFTERTASTE**。独处系统章改写 EXPECTATION SHIFT，不写群体热闹。

重生成前核：候选还在否、P-ID 还在否、KEEP／ADAPT 还在否、逐拍对照、无参考清单、Unit Ledger、CORE、PASS／FAIL。新版只剩 PRIMARY＋Span 且未授权简化 → 回滚。

==================================================
FAIL（继续有效）
==================================================

EVENT_LABEL_LEAK／GENERIC_GOAL_PHRASE／REFERENCE_PHRASE_FLATTENING／RESULT_LABEL_DUPLICATION  
PAYLOAD_AS_DIALOGUE_LIST／FACT_PER_SENTENCE_FRAGMENTATION／QUESTION_AS_EMPTY_TRIGGER／DIRECTORIAL_NOTE_LEAK／PAUSE_STACKING／DIALOGUE_TELEGRAPH_STYLE  
REFERENCE_REWARD_PROCESS_COLLAPSE／STAR_CARD_IDENTITY_MISSING／CARD_BINDING_VISUALIZATION_MISSING／ATTRIBUTE_CHANGE_FLATTENED  
SCENE_SPAN_COLLAPSE／AUTHORIZED_PROCESS_UNDERWRITTEN／REPEATED_EVENT_SUMMARIZATION／SECOND_BALL_MISSING／LIVE_BALL_CUT／TRANSITION_GAP／LOCKER_ROOM_SCENE_COLLAPSE／PROCESS_CAPACITY_MISSING  
RESULT_RESTATEMENT_FAIL／FACT_CONFIRMATION_REDUNDANCY／SECOND_EXPLANATION_REDUNDANCY／MEANING_OVERWRITE／AUDIT_LOCK_LEAK／EXECUTION_CONFIRMATION_LEAK／READER_HANDHOLDING／OBVIOUS_MEANING_EXPLANATION／FUNCTION_DOUBLE_WRITE／DIALOGUE_PARAPHRASE_REDUNDANCY／AUTHORIAL_MORAL_INSERTION／ABSTRACT_MATCH_SUMMARY／MECHANICAL_SHORT_ACTION_STACK／OVER_FRAGMENTED_PROSE／SHORT_SENTENCE_DENSITY_FAIL／OVERTRIM_SCENE_SPAN／DEAI_CAUSES_PROCESS_COLLAPSE  
AUDIT_COMPRESSION_FAIL／REFERENCE_ROLE_LOSS／SCENE_MATCH_TRACEABILITY_LOSS／REJECT_HISTORY_LOSS／HOLD_BOUNDARY_LOSS／REFERENCE_FUNCTION_FLATTENING／PROCESS_AUDIT_COLLAPSE／DELETE_LEDGER_LOSS／BANNED_REFERENCE_REENTRY_RISK／HOLD_TRACE_LOSS／HOLD_TO_EXECUTION_LEAK／AUDIT_REGRESSION_FAIL／AUDIT_SCHEMA_REGRESSION_FAIL／CANDIDATE_AUDIT_LOSS／REJECT_REASON_LOSS／PROCESS_ID_LOSS／PROCESS_TABLE_FLATTENING／DIRECT_MAPPING_LOSS／NO_REFERENCE_TRACE_LOSS／UNIT_LEDGER_LOSS／CORE_PRIORITY_LOSS／QA_CONDITION_LOSS  
PLOT_COURIER_DIALOGUE／HUMAN_NOISE_OVERFLOW／OPINION_AS_NARRATOR_FACT／NOISE_ADDS_HARD_FACT／UNAUTHORIZED_NOISE_SPEAKER／HUMAN_NOISE_OVERUSE／MISDIRECTION_WITHOUT_PAYOFF／REACTION_PATTERN_OVERUSE／REACTION_DENSITY_MISMATCH  
ACTION_ONLY_REFERENCE_MATCH／DRAMA_CHAIN_LOSS／ACTION_ROLE_DRIFT／FAKE_END_LOSS／SECOND_BALL_FLATTENING／DRAMA_RELEASE_LOSS／REACTION_PLACEMENT_DRIFT  
MATCH_REPORT_DRYNESS／INNER_REACTION_OVERUSE／EVERYONE_HAS_THOUGHTS／AUTHORIAL_OVEREXPLANATION  
FLAT_INNER_REACTION／SINGLE_NOTE_THOUGHT／FAKE_RELIEF_LOSS／PAYOFF_OVEREXPLANATION／SECOND_RISE_TOO_SLOW／REACTION_UNIFORMITY／EVERYONE_HAS_SAME_EMOTION／LINEAR_MATCH_PROSE  
ACTION_ONLY_DRYNESS／SCENE_TOO_CLEAN／HUMAN_TEXTURE_LOSS／SCENE_AFTERTASTE_LOSS／REACTION_TEMPLATE_REPEAT／SYSTEM_REPORT_DRYNESS／TRAINING_REPORT_DRYNESS／REFERENCE_SURFACE_OVERMATCH

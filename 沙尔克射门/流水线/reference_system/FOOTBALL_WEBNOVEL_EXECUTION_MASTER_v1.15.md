# FOOTBALL WEBNOVEL EXECUTION MASTER｜内部 v1.17

Filename 保持 v1.15 以免断链。ACTIVE STATUS 以 `ACTIVE_PIPELINE_MANIFEST.md` 为准。

从 v1.15 起，ANTI-LABEL／SYSTEM REWARD／NATURAL DIALOGUE／SCENE SPAN／DE-AI TRIM／HUMAN NOISE／REACTION GAP／REFERENCE DRAMA CHAIN／SHORT INNER／EMOTIONAL RHYTHM／**SCENE LIVENESS（v1.15.9）** **不再平级外挂**。规则内容保留，改为本文件 E1–E9。历史补丁文件只作溯源，不单独定优先级。

v1.16 增量：Reading Chain 进 PART B；RHYTHM 强制；SYSTEM SCENE CAP；CHANGE DENSITY；字数降为预测；PART B 白名单。  
**v1.16.1：** **E4.5 PROSE SURFACE／WEBNOVEL VOICE**（PART B→正文表层）。  
**v1.16.2：** 重大跃迁 PART B 前必须有 **CAUSAL LOCK**。Stage 5 增 CAUSAL LOSS AUDIT。  
**v1.16.3：** 重要 Scene 填 **SCENE ENGINE＋RELATIONSHIP CHAIN＋CARRY-OVER**。  
**v1.16.4：** 核心 Beat 必须有 **REFERENCE PARAGRAPH MAP**；一线队连续角色必须有 **NAMED CAST** 与 **CAST BINDING**。对不上连续原文标 USER-ADAPT，禁止假参考。禁止新开 PATCH 文件。A47 inherit。字数 inherit A3／A44。真实教练、球员、转会、伤病必须对上本章故事日期；对不上就换人，无法确认标待核实。2019年6月6日至10月7日西班牙人主帅是大卫·加列戈。对白称教练或头儿。Fail：`HISTORICAL_DATE_MISMATCH`。  
**v1.17：** 新开指令在本文件之前先走 Workflow 文首六步。Final Execution 必须有 PART A、PART B、EXACT STOP。容量门未通过，不得把凑字交给正文模型。写完后的 Stage 5 增加硬事实、动作逻辑、重复解释、章节衔接四项。已发出的执行区不回炉。母表 A49。

正文模型唯一任务：把 Final Execution 写成能直接阅读的足球网文。不是重新设计，不是补剧情，不是为字数发明。

上游仍决定：剧情、本章事实、人物、比分、足球动作、系统、属性、Reference、STOP。  
本文件只管 **Final Execution → 正文**。选材、MATCH-0、出执行区，仍走 `MASTER_TABLES` 与各批最终执行区。

**命名：** 本文件的 E1–E9 不是 Pipeline Stage 0A–5。Pipeline Stage 5＝正文后 QA。E5＝SPECIAL SCENE。E9＝本文件内的生成后自检，不等于 Pipeline Stage 5（Reference Loss Audit 仍在母表 Stage 5）。

新问题优先改 E 段内规则。只有全新场景类型才加 Special Scene Rule。不为普通文风再开独立 Patch。

==================================================
E1–E9 固定顺序（不是 Pipeline Stage）。E4.5 插在 E4 与 E5 之间，不重编号。
==================================================

**E1｜CONTENT LOCK**  
读 HARD FACT／DELETE／HOLD／EXACT STOP／Final Execution／continuity。产出可写边界。不得新增剧情、人物、比赛节点、射门、犯规、扑救、牌、角球、系统、技能、属性、数字、关系、承诺。DELETE／HOLD 不得经对白、心理、过渡偷写回来。

**E2｜MODE RESOLUTION**  
判 MODE A／B／C。MODE A：旧稿删非法、修事实、修连续即可，不得因新规则整章洗稿。MODE B：留可迁移，换冲突事实，只补真缺口。MODE C：可重组，仍不得新增事实。

**E3｜SCENE SPAN RESTORATION**  
检查节点有没有完整过程：进入→动作→直接反应→结果→接续→STOP。重复动作必须累积写出。活球写第二点、重开、重新组织。生活链、更衣室跨度不得清单化。只扩 AUTHORIZED PROCESS。

**E3.5｜MATCH DRAMA CHAIN（v1.15.6）**  
正式比赛／训练赛／队内对抗／试训对抗：Reference 不只保存 ACTION CHAIN（球怎么走），还必须保存 DRAMA CHAIN（谁先怎么看→谁判断错→谁采取动作→哪个足球动作打破判断→哪里假结束→哪里再起）。有完整戏剧推进的参考段，禁止压成接球→过人→回做→射门→补射。

预判、误判、轻视、紧张、针对、暂时松气、再次吃惊、改判断＝DRAMA FUNCTION，不得因「不是硬足球事实」从 Final Delivery 删除。`ACTION_ONLY_REFERENCE_MATCH`／`DRAMA_CHAIN_LOSS`。

ACTION ROLE 必须锁：谁回做、谁射第一脚、谁扑救、谁抢第二点、谁补射。参考是林浩回做→队友射门被扑→林浩补射，不得改成林浩自己射被扑再补。`ACTION_ROLE_DRIFT`。

重要动作若参考带意图，不得只留结果。中卫扑出＝不给起脚＋试图用身体把人留下，不能压成「中卫上来撞他」。

若存在危险出现→第一次化解→人物松气→第二危险：标记 FAKE END → SECOND RISE。扑出不是单纯过程节点，还承担一次错误释放。不得压成「射门被扑→补射」。`FAKE_END_LOSS`／`SECOND_BALL_FLATTENING`／`DRAMA_RELEASE_LOSS`。

Reaction 位置跟参考：认知差发生在动作前，就写在动作前。禁止机械改成进球后→门将懊恼→队友庆祝→教练点头。`REACTION_PLACEMENT_DRIFT`。REFERENCE PLACEMENT 压过默认庆祝反应。

比赛中允许观察者反应与足球动作交叉：判断→动作A→即时反应→动作B→判断改变→动作C→payoff。人物已授权、只围当前事件、不新增关系／履历／战术事实。完整「重视→轻视→针对→打脸→松气→二次打脸」跨多个 Unit 仍算 **1 条** Full Reaction Chain，不要拆成 3 条。

禁止旁白贴标签：「对手开始重视林浩」「他们低估了」「大家都没想到他会补射」。写成：教练叫人盯、球员嘴上不当回事、中卫扑出、门将扑完刚要起身、看台刚松口气、林浩已经到第二点。SHOW THE GAP，不要 LABEL THE GAP。

FORM DELETE（真实队名、纪录、女主、解说履历）≠ FUNCTION DELETE。戏剧功能可迁到已授权教练／对手／看台／队友。参考没有完整 Drama Chain，不要硬造。匹配链数量、长度、反应位置、释放节奏，不抄对白。

**E4｜DIALOGUE NATURALIZATION＋HUMAN NOISE（v1.15.3）**  
Payload 组织成自然问答。已知事实可进问句。答 1–3 个完整句。允许语言桥。禁止新增硬事实。导演说明不得进嘴。

人物不是传话筒。已授权人物、已授权场景内，允许少量 CHARACTER REACTION：即时吐槽、误判、偏见、猜测、幸灾乐祸、担心、顺嘴评价、对同一事件的不同看法。这些是闲话／态度，不视为新增硬事实。

允许人物判断错误。「他肯定撑不了几天」只是那张嘴这么想，不代表作者确认。禁止把人物猜测写成旁白事实。

Micro Reaction（一句顺嘴、一个眼神）按参考密度自然出现。完整 Reaction Chain 的条数、位置、是否开启，由 **E6.5** 对参考连续范围计数决定。禁止每个 Scene 都硬塞认知差。不要所有人都评同一意思。不要连续弹幕。不要借闲话加新比赛事实、新背景、新关系、新长期判断、新承诺。未点名出场的人不得为凑闲话出场。系统揭晓、SILENT Unit、LOCK 问答阶段不必硬塞吐槽。

FACT must be locked. OPINION can be human.

**E4.5｜PROSE SURFACE / WEBNOVEL VOICE（v1.16.1）**  
管 PART B→正文怎么写出来。不改硬事实、白名单、ACTION ROLE、Match Fate、Reading Chain、Scene Motion。不重排 E1–E9。

READING CHAIN IS COVERAGE, NOT PROSE ORDER.  
Reading Chain 保证关键过程不漏，不规定一句一句怎么排。禁止 `TARGET-T01 → 改写一句` 的逐 Turn 翻译。先把连续 Turn 恢复成自然场景。3–6 个 Reading Turn 可融成一段连续动作。不得因编号机械断句、断段。

EFFECTIVE TURN CONTROLS SCENE PROGRESS, NOT SENTENCE ECONOMY.  
Turn 约束场景整体不能长期空转，不代表每句都必须加新事实。允许：情绪强化、合法重复、惊讶、懊恼、兴奋、停顿、口语承接、爽点放大、即时反应、一两句贴场面的陪读判断。前提：不新增事实。

禁止自动「高级化」：惊讶→看了一眼、激动→没说话、懊恼→低头、震住→停了一下。场景需要直接情绪就直接写。Instant Emotional Narration（「还真进了」「这家伙居然还在练」「谁也没想到他会直接打门」）≠ 作者总结。

即时情绪旁白＝贴当前场面的局部判断（谁能想到、还真让他过去了、这一下太快了、偏偏就是这个位置、结果人没跟住、又进了、这家伙还真敢打）。作者意义总结仍禁：这意味着、这说明、他意识到自己的职业生涯、从这一刻开始、命运的齿轮、显然他已经。

口语连接可留：可、不过、结果、偏偏、谁知道、没想到、居然、还真、又来了、这一次、刚才还、下一秒、可就在这时候。承担转折／预期／半拍／放大。不得因「不是新信息」删掉。

合法重复服务进球、红牌、系统奖励、名单揭晓、强反转、群体情绪、爽点余波（进了／真的进了；一声／又一声；他还在练／居然还在练）。高潮点 PAYOFF AMPLIFIER 0–3 次：结果重复、惊讶、口语判断、对比、节奏停顿、结果强化。禁止长篇同义复述，禁止整章滥用。

爽点：正常状态 → 合理预期 → 对手／旁人判断 → 停半拍 → 真正动作 → 结果快落地 → 短强化 → 余味。不要太早解释主角真正目的。假回撤先写成往外走、中卫跟、再走一步、人离开位置再折返。禁止先写「他开始假回撤，准备把中卫带出来」。

比赛禁止技术说明书化。PART B 的假动作／诱导／误判／Scene Motion／Match Drama 用「人怎么动→对手怎么跟→队友为什么等→空当怎么出现」呈现。禁旁白：他的目的就是把中卫带出来、这是一次诱导、中卫产生了误判、空间因此出现。技术词只在自然口语里极少出现。

对手要有人味：犹豫、急、觉得还能补、不服、以为来得及、回头、骂一句、伸手、摊手、喊队友。1 个主要对手判断 ＋ 1–2 个即时外部反应通常够用。不要每人解释一遍。

进球后允许短暂放大：队友冲上来、门将、防守人、看台起声、教练一拍、一句即时对白。除非 PART B 授权，不要纪录百科、职业意义、未来展望、媒体长总结、系统再解释。

系统奖励场必须有期待：看见箱级→期待→名字→第一判断→下一行打破预期→停一下→真正价值落地→数字→身体感受。允许「因扎吉？这次总该是射门了吧。可下一行却不是射门。」不新增系统事实。禁止箱→卡名→技能→数字→关闭。

Roughness：顺口 ＞ 精致。允许这家伙／还真／居然／压根／有点／又来了／就这一脚／没说话／看了一眼／早说／谁知道。不要改成更文学、更含蓄、更正式、更复杂、更「高级」。

段落：短拍该短；连续动作该连续；高潮可以断；解释不要断。哨、红牌、进球、名字揭晓、系统卡名、强对白、强停顿、章末可独立短段。

Reaction／Emotion／Texture 嵌入动作发生处，禁止动作写完再排队补三层。

生成前 A–F：是否逐 Turn 翻译；是否把直接情绪改成动作暗示；是否因怕重复删掉爽点句；是否太早揭底；系统章是否像报告；是否把糙感修成精致体育文学。任一 YES → 先改组织再生成。

生成后 PROSE SURFACE CHECK（轻量，只改语言）：①逐 Turn 翻译感 ②爽点前过早揭底 ③爽点后零强化 ④系统场像报告 ⑤整体比参考明显更克制、更书面。不得新增剧情／人物／比赛动作／系统结果，不得改 Reading Chain／Match Fate。Pipeline Stage 5 Reference Loss Audit 不变。

回归（生成这些章时核，不在本条改指令）：第30章正向基准；第31章假回撤先像真的再翻；第32章死球不压、「远」假释放、翻转要快；第33章射门→抢点期待翻、不重复解释；第34章抢点一次写完、不为字数补动作。

最终标准：顺口、带劲的足球网文。不是被正确执行的场景说明书。

**系统出现位置（Owner＝本文件。写作宪法只保留短条，不另写一套节奏。）**

任务、完成提示、奖励、宝箱、技能卡、属性变化、系统结算，不由模型决定插在哪一场。位置跟参考 A《足球：国足开除，转身捧起欧洲杯》的对应段。A 没写系统，本书不补。本书只决定奖励内容、属性和哪一张卡。A 决定任务何时出现、何时提示完成、何时领取、何时开箱、何时看面板，以及这段放在赛前、比赛中、赛后还是下一场。

和本书硬事实冲突时，硬事实留在已经授权的章，只保留 A 的出现位置和阅读节奏。不另设计一套奖励节奏。已发出的第48–57章不回炉。

对照过的位置，只记节奏：

- 第7章开头：上一场已经结束，新章才响起完成提示，同一章里开箱并看面板。不是上一章结束的当场。
- 点名进名单：条件在当场达成时提示获得箱子，布置继续，这一场不开箱。
- 第16章：人已经离开比赛现场，坐下才进入系统，提示完成并开箱。
- 受伤后的第二天早晨：人先问昨天的任务完成没有，才响起提示，再开箱。
- 第71章：第二天跑完，坐下才领昨天的奖励并开箱。
- 第141章：赛后先回到训练和别的事，下一章才打开那场奖励。
- 第10章、第34章：比赛开始前颁布任务。进球瞬间不写领奖。

**E5｜SPECIAL SCENE PROCESS**  
仅当该场景出现时触发。当前：SYSTEM REWARD。独处揭晓必须走 EXPECTATION SHIFT：奖励出现→先猜→名字→第一理解→技能名出现后修正→画面→属性→体感→当前用途。禁止开箱→卡名→属性→功能→关面板。`REWARD_REVEAL_COLLAPSE`／`SYSTEM_REPORT_DRYNESS`。明确授权的解释层优先于普通「禁止解释」。上面「系统出现位置」决定这场出不出现；E5 只决定出现之后怎么写。

**SYSTEM SCENE CAP（v1.16）：** 同一个系统能力原理只允许显性解释一次。U0n 已写「抢点关键在球来之前先动」，后面禁止换词再写「最后触球只是结果／真正重要的是第一步／别人还在判断自己已经动了／差的是那半步」。后续只许画面、数字、体感、下场运用。`SYSTEM_CONCEPT_DUPLICATION`／`CONCEPT_DUPLICATION`。

**CHANGE DENSITY（训练）：** 必须有第一次变化→对手调整→调整后不同结果。有效变化只有 3–5 个，禁止要求大体量，禁止「跟／继续跟／又跟」填充。`LOW_CHANGE_PADDING`。

**E6｜ANTI-LABEL CONVERSION**  
执行标签转成自然场面。动作已表达结果则 SHOW ONCE。不删过程，不改事实。参考原句自然且合法时，保留其表达逻辑，只禁泛化标签泄漏。

**E6.5｜REACTION GAP / COGNITIVE DIFFERENCE（v1.15.5）**  
FACT LOCKED. REACTION FREE WITHIN SCENE。已授权人物可对已发生事件产生不同甚至错误的即时理解：误判、猜测、担心、嘴硬、幸灾乐祸、偏见、顺嘴吐槽、熟人与陌生人不同、权威与旁观者认知差。不得新增事件、关系、背景、比赛事实、长期判断、人物、承诺。

密度跟参考走，不按固定次数。先数当前 Scene Match 连续范围里有几条完整 Reaction Chain。参考 0 条→默认不主动加完整链。参考 1 条→通常 1 条。参考 2 条→约 1–2 条。禁止因本条生效每个 Scene 都硬塞。

一条 Chain ≠ 几句对白。误判→加重→担心→熟人反应→权威反转，整体算 1 条。Micro（「又是他？」回头一眼）不算完整链。Full Chain 至少：表象→两个以上不同认知→升级或差异→payoff／纠正／反转。

优先认知差，禁止四人同夸「真勤奋」。人物可说错；禁止随后旁白「显然他不会停」。开启 Full Chain 必须有落点（教练一句、当事人动作、后续事实、熟人纠正、真相暴露）。禁止猜完场景直接结束。

位置跟参考功能节点走：参考是迟到误判→权威处理，不要机械改成射门误判。HIGH MATCH：数量和位置接近参考，内容换本书。MEDIUM：密度相似，位置可调。LOW：场景天然有差时才用，通常 0–1。一般章 Full Chain 0–2；普通场景多数 0。非群像吵闹场禁止连续多条完整链。学结构，不抄罚十圈／地图炮／固定骂法。

**E6.6｜SHORT INNER REACTION（v1.15.7）**  
给关键观察者补 1–3 句即时心理，避免比赛正文只剩动作和对白。只允许围绕当前现场：担心、怀疑、误判、松气、不服、短暂改判断。

不允许：长篇心理分析、新背景、新关系、人生总结、长期计划、作者替人物讲道理。

密度跟参考走。参考当前连续段有明显心理链，正文保留相近数量。参考没有，默认不开。每个 Scene 通常 0–1 个主要人物获得心理，一次 1–3 句。禁止人人都想一遍。`EVERYONE_HAS_THOUGHTS`／`INNER_REACTION_OVERUSE`。

优先：教练、关键防守人、门将、与主角最相关的观察者。

与 6.5 的区别：6.5＝不同人怎么看同一件事；6.6＝其中一个关键人物为什么会这么看。6.6 挂在 Drama Chain 的节点上，不另开一条 Full Chain。

允许少量网文口吻：「是不是自己想多了？」「这小子真有东西？」「总算挡住了。」「再让他过去就麻烦了。」不要连续使用「他意识到／他明白／他知道」。

比赛正文只有动作和对白、关键观察者完全无现场心理 → `MATCH_REPORT_DRYNESS`。心理写成作者讲道理 → `AUTHORIAL_OVEREXPLANATION`。

**E6.7｜EMOTIONAL RHYTHM & MISJUDGMENT PAYOFF（v1.15.8）**  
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

**E6.8｜HUMAN TEXTURE / SCENE LIVENESS（v1.15.9）**  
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

**E7｜PROSE GENERATION＋SENTENCE SPAN（v1.15.1；v1.15.9 后置；v1.16.1 服从 E4.5）**  
先按 E4.5 把授权内容写成连续网文（动作、Drama、Inner、Emotion、Human Texture、余味、PAYOFF AMPLIFIER），**再**做句法整理。Sentence Span 不得提前主导内容生成，也不得把连续动作拆回逐 Turn。普通叙事默认 **15–35 个汉字**。同一动作链写成完整句，不要每动一句。密度 inherit MASTER_TABLES A1。

短句只留给：哨、柱响、进网、红牌、关键对白、名字揭晓、系统卡名、强停顿、章末、**已授权的 PAYOFF AMPLIFIER**。禁止为「网文节奏」把普通过程拆成「他抬头。看了一眼。没说话。」应写成「他抬头看了一眼，没说话，又把视线收了回去。」高潮合法短句（进了／真的进了）不要并掉。

连续两句都少于 12 字且不是上列例外 → 优先合并。连续三句都少于 15 字 → `OVER_FRAGMENTED_PROSE`，重写成 1–2 个完整句。生成后随机抽 3 段普通叙事，超过一半句子少于 15 字 → `SHORT_SENTENCE_DENSITY_FAIL`。

**E8｜DE-AI TRIM**  
先写完整过程，再删重复，再并机械短句。不得把 Scene 压回节点摘要。`OVERTRIM_SCENE_SPAN`。不得把有功能的误判、有 payoff 的心理、余味小交流、场边即时复盘、假释放、Reaction Misalignment、关键 Human Texture 当冗余删掉。

SHOW ONCE。动作已表达结果，禁止再补抽象确认：「拿到黄背心」后再写「进入了首发」；球进网＋庆祝后再写「比分变成零比一」；十一人一起出门后再写「没有换人」。`RESULT_RESTATEMENT_FAIL`／`FACT_CONFIRMATION_REDUNDANCY`／`FUNCTION_DOUBLE_WRITE`。  
**v1.16.1：** PAYOFF AMPLIFIER 与 Instant Emotional Narration 不是二次确认。高潮「进了／真的进了」、口语「还真让他过去了」留给 E4.5，DE-AI 不得当复述删掉。仍删的是比分标签、职业意义、对白后再翻译。

同一含义禁止动作一次＋作者解释一次：「走到替补一排」后再写「失去了首发」；对白「往他脚下给」后再写「意思是不再传身后」。`SECOND_EXPLANATION_REDUNDANCY`／`DIALOGUE_PARAPHRASE_REDUNDANCY`／`MEANING_OVERWRITE`。

审计锁（不换人、仍 0-1、还是首发、控球仍 51、没有开箱、记者没进更衣室）不是默认正文。人物没看见、没读到、没说出口，就不要写。`AUDIT_LOCK_LEAK`／`EXECUTION_CONFIRMATION_LEAK`。

连续三个以上普通动作短句优先合并（球袜、护腿、鞋带合成一句）。哨、柱响、进网、名字揭晓、强停顿、章末可短。`MECHANICAL_SHORT_ACTION_STACK`。

「没有……只是……／并没有／没再／反而／随即／很快」允许，但不得章内高频。能靠点头、站着看完成的，删对称半句。

不要替读者总结：广播念到他后再写「这次不是替补」；进网后再写「现在落后了」。`READER_HANDHOLDING`。禁止作者讲道理：「天气不能当借口」「这意味着」「足球不会骗人」。要落就落在腿发沉、球弹回来。`AUTHORIAL_MORAL_INSERTION`。

**E9｜POST-GENERATION QA**  
查 FACT、STOP、Scene Span、对白、Human Noise、Reaction Gap、Match Drama、Short Inner、Emotional Rhythm、Human Texture、Anti-label、De-AI、连续三拍换名。Span 已补不得再压；对白已自然不得再拆电报；标签已转换不得再写成比分标签。闲话已写出不得再收成作者确认。反转后不得旁白再解释。核：参考几条完整 Chain、正文是否明显更多、是否同一意思、是否递进／认知差／payoff、是否新增硬事实。

另跑 **PROSE SURFACE CHECK**（E4.5，只改语言）：逐 Turn 翻译感；爽点前过早揭底；爽点后零强化；系统场像报告；整体比参考更克制、更书面。不改事实与 Chain。不等于 Pipeline Stage 5。

重大跃迁另跑 **CAUSAL LOSS AUDIT**（Pipeline Stage 5，与 REFERENCE LOSS AUDIT 并列）：源有无 WHY NOW；目标有无等价原因；是否只复制召见／上调／签约表面；FORM 是否连 FUNCTION 删掉；是否突然有人注意到；桥梁是否替决策人拍板；有无现实需求或前置压力；T0 是否无归属。命中＝`CAUSAL_LOSS`，回 Audit／执行，不整章重生成，不发明新触发器。

重要 Scene 另跑 **SCENE ENGINE AUDIT**＋**LOGISTICS-ONLY CHECK**（A46）：ENGINE／DRAMA／RELATIONSHIP／CARRY-OVER；流水账；功能对白过载；NPC 池。命中＝对应 Fail 码，回 Audit／PART B 补 HUMAN 链与承接，不发明新主线。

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
E6.5 vs E4「每场 1–3 拍」→ 密度跟参考。6.5 压过配额。参考没有完整链则不硬塞。  
E6.5 vs DE-AI → 反转后禁止「显然」类旁白坐实。  
E3.5 vs E6.5 → 跨 Unit 的一条 Full Drama Chain 仍算 1 条，不要拆配额。参考把认知差放在动作前，不得为「进球后才反应」挪位。  
E3.5 vs DE-AI → 穿插在动作里的观察者反应不是二次解释，勿当复述删掉。禁止用旁白「对手重视了」代替场面。  
E6.6 vs E6.5 → 6.5 管谁和谁看法不同；6.6 只给其中一个关键人物 1–3 句为什么。不要把 6.6 扩成第二条 Full Chain。  
E6.6 vs DE-AI → 人物现场心理不是作者二次解释。删的是「这意味着／显然他不会停」，不是「是不是自己想多了」。  
E6.6 vs CONTENT LOCK → 心理不得偷写新背景、新关系、长期计划、未授权事实。  
E6.7 vs E6.6 → 6.6 给句子额度；6.7 要求那几句有摆动和半拍，不要把额度写成一句结论。  
E6.7 vs DE-AI → 假释放场面不是二次解释，勿当复述删掉。删的是「大家都以为没事了」标签。  
E6.7 vs INNER OVERUSE → 起伏靠位置和半拍，不靠人人加心理。  
E6.8 vs E6.6 → 6.6 是关键人物心里；6.8 是边缘的人做什么、说什么、留下余味。  
E6.8 vs E6.7 → 6.7 管波形；6.8 管松气时谁撑地、谁往外转。  
E6.8 vs SENTENCE SPAN → 先写人味，后并句。禁止为 15–35 提前删余味。  
E6.8 vs DE-AI → 有功能的小拍不是二次解释。  
E6.8 vs CONTENT LOCK → Texture 不得新增进球、换人、系统、关系、承诺。  
MODE A vs DE-AI／HUMAN NOISE／REACTION GAP → MODE A 优先。旧稿已自然不得为大一统风格大改；不为补闲话或认知差整章洗稿。  
SPECIAL SCENE vs 普通禁止解释 → 该场已授权解释层优先。  
ANTI-LABEL vs 参考原句 → 合法自然表达优先；只禁泛化执行标签。  
E4.5 vs Reading Chain → Chain 管覆盖，不管句序。禁止逐 Turn 翻译。  
E4.5 vs DE-AI／ANTI-LABEL → 删「这意味着／从这一刻开始／这是一次诱导」；留「还真进了／这家伙还真敢」。Instant Emotional Narration ≠ 作者总结。  
E4.5 vs E7 → 连续动作段优先于 15–35；PAYOFF AMPLIFIER 短句不要并。  
E4.5 vs E3.5 SHOW THE GAP → 用动作和即时判断呈现误判，不用审计词「诱导／误判／空间因此出现」。  
E4.5 不覆盖硬事实、PART B、ACTION ROLE、Match Template、Reading Chain、Scene Motion、系统限制、连续性、禁项。

比赛执行优先级：HARD FACT ＞ PART B 白名单 ＞ ACTION ROLE ＞ ACTION CHAIN／Reading Chain／Scene Motion ＞ DRAMA CHAIN ＞ EMOTION MAP ＞ INNER REACTION ＞ HUMAN TEXTURE ＞ **PROSE SURFACE（E4.5）** ＞ Sentence Span ＞ De-AI ＞ 模型默认文学习惯。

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
PROSE SURFACE＝合法内容最终怎么写成顺口网文；Chain 不露表面。  
DE-AI＝写完有没有多余解释。  
DE-AI 并短句时不得把已授权过程删掉，也不得把合法爽点短句并掉。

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

既有七层的推荐结构：1 选定来源（PRIMARY／连续范围／候选记录／辅）→ 2 过程骨架（P-ID＋KEEP／ADAPT／DELETE）→ 3 逐拍对照 → 4 无参考清单 → 5 Unit 账本（CORE／覆盖）→ 6 容量 → 7 结论（PASS／FAIL）。HOLD／DELETE 可单列或留在对应字段。v1.17 起，候选数量不设最低。一条对得上的连续原文即可。

==================================================
FINAL EXECUTION｜v1.17
==================================================

新开的最终执行区必须同时有 PART A、PART B、每段 EXACT STOP。缺任一项，Stage 4 不得定稿。参考章与本书章怎么对应，只认 Workflow「章节边界」。正式比赛的比分、进球数、助攻数只认母表 A30：规划阶段确认后才能写入 PART B。未确认的终场比分不得写成 LOCK_FACT。

PART A 留：候选和拒绝理由、实际读过的原文路径与段落起止、按 Workflow「REFERENCE MAP」填写的映射、Capacity Gate 的结论。容量数字写成编辑判断。未通过写 A／B／C，C 只列出需要作者补的事件，不替作者发明。缺 REFERENCE MAP，或把没有原文的段落写成有参考，Stage 4 不得定稿。

PART B 只留正文模型要执行的内容：衔接、动作链、互动、已授权对白、关键事实、不要偏离的事、这一段的篇幅、EXACT STOP。不抄 PART A 的分析。PART A 里的参考情节不得写成林浩的情节。

`CAPACITY_GATE_HOLD` 的章，PART B 只写：本章不写正文。不得附一个要凑满的字数区间。

已发出的第48–57章执行区保持原样。本段不授权把 `experimental_v1.17/` 的待批情节写进那些文件。

==================================================
POST-WRITE QA｜v1.17 · Pipeline Stage 5 增项
==================================================

正文贴回后，除既有 Reference Loss／Causal Loss 外，逐章核对四项：硬事实是否被改、动作是否接得上、同一件事有没有再解释一遍、和上一章结尾是否接得住。只改新写的章。扫描里的感叹号和口头禅不能用来把容量未通过的章填长。

另做阅读验收，不另开流程，不升版本。三问：删掉这一场，故事还在不在；读者最想看的冲突和回报，是否比手续、过场更充分；开口的人是否各有自己的诉求。平就重写这一场。不因为事实全对就整章重做指令，也不改已经批准的结果。不新增「每章必须有反转、必须有多少句对白、必须写满固定字数」。宝箱加减不在这里改。

比赛章若参考含明显戏剧链，PART A **另加** `## DRAMA CHAIN`（D01 初始判断→D02 认知差→D03 针对→D04 第一次反证→D05 假结束→D06 第二次反转→D07 落点），并在 Unit Ledger 标明覆盖。这是加字段，不是压七层。PART B 对应 Unit 必须写 **MATCH DRAMA**，正文模型必须执行这条链，不能只执行足球动作。

参考若明显依赖情绪推进，PART A **再加** `## EMOTION MAP`（E01 警惕→E02 自我安慰→E03 轻视→E04 准备压制→E05 第一次失手→E06 短暂松气→E07 发现不对→E08 反转完成）。EMOTION MAP ≠ DRAMA CHAIN：前者是情绪怎么变，后者是戏发生了什么。PART B Unit 写 **EMOTION**。参考没有则不加，不要硬造。

参考若靠旁拍／余味读起来活，PART A **再加** `## HUMAN TEXTURE MAP`（H01–H0n）。一般只选 2–4 个最有价值的。PART B 写 **TEXTURE**／**AFTERTASTE**。独处系统章改写 EXPECTATION SHIFT，不写群体热闹。Texture／Aftertaste／Inner／Drama 必须挂 TARGET-Txx，禁止生成阶段凭空补。

==================================================
CAUSAL LOCK（v1.16.2 · 重大跃迁强制 · PART B 之前）
==================================================

适用：青年→一线、替补→首发、核心地位、国家队、续约／新合同、球探／主帅关注、转会／租借／提拔、系统高阶奖励、媒体突然放大、突然改用人、位置／战术地位变化。普通保胜／日常训练不强制。

缺本小节且场景属于重大跃迁 → Final Execution 不得定稿。

```text
CAUSAL LOCK
WHY NOW：
TRIGGER：
BRIDGE：（谁提前知道；不是拍板人）
DECISION SOURCE：
FORM DELETE：
FUNCTION PRESERVE：
HOLD：
OUTCOME：PASS / OUTCOME GAP
（仅升级章）EVIDENCE：
（仅升级章）DECISION KNOWLEDGE：
（仅升级章）NEED：
（仅升级章）COMPARISON：
（仅升级章）GATE：PASS / CAUSAL INSUFFICIENT
（同目标连章）NEW EVIDENCE：
```

信息桥梁 ≠ 决策来源 ≠ 触发来源。武磊可传风声，不能自动变成推荐人／拍板人。  
禁止为补 Why Now 发明伤病、冲突、合同、管理层、媒体、球探、外部报价。不足＝`CAUSAL_GAP`，交上游。

**结局差与升级（A48，仍用本锁，Final Execution 之前）。** 参考匹配要写 REF START STATE、REF EVIDENCE、REF END STATE、TARGET END STATE。结果明显更高却只因场景像就判匹配成功＝`OUTCOME_GAP`，PART B 不得定稿。正确标出差距、目标结局保持原授权，可以通过。身份、机会或地位升级才填上面四项，每项引用已发生章节或本章授权事实。抽象评价＝`CAUSAL_INSUFFICIENT`。同一目标连着几章没有新证据、没有人因此改判断＝`EVIDENCE_STAGNATION`。先在已授权事件里写清动作、反应和因果。仍不够就标需修改上游大纲。不得改已有硬事实，不得加比赛、进球、系统奖励、伤病、转会。已发出的执行区不回炉。

==================================================
SCENE ENGINE（v1.16.3 · 重要 Scene · Process 后 Reading Chain 前）
==================================================

问：**删掉人名队名具体动作，这段为什么仍值得读？** 禁答「完成报道／参加训练／发现更强」——那是 EVENT，不是 ENGINE。

Audit：`REFERENCE SCENE ENGINE`（须回原文）→ `TARGET SCENE ENGINE`（只用已有或授权事实）。  
另填：`RELATIONSHIP CHAIN` R0–R4、`SOCIAL ROLES`（允许反应／禁止升级）、`EVENT CHAIN`＋`HUMAN／DRAMA CHAIN`（缺后者＝`DRAMA_LOSS`）。  
章末：`CARRY-OVER`（具体事件接下一章，禁「又一天／明天继续」）。

PART B 核心 Scene 推荐字段：

```text
TARGET SCENE ENGINE：
CARRY-IN：
RELATIONSHIP STATE：
SOCIAL ROLES：（SR 摘要）
EVENT CHAIN：
HUMAN／DRAMA CHAIN：
SCENE MOTION：
RHYTHM：
LOCKED MEANING：
FREE INTERACTION SPACE：
TEXTURE：
RELATIONSHIP EXIT：
CARRY-OUT：
STOP：
```

**LOCKED MEANING**＝必须出现的意思，不锁原句。**FREE INTERACTION SPACE**＝可生成当场招呼／吐槽／抱怨／误判，禁新合同伤病名单承诺战术事实。  
连续「有人／老队员」只抢球传话＝`NPC_LOSS_WARNING`：绑定 1–2 个重复匿名位或已有人物。  
正文：动作已证明时删「这就是一线队／他终于明白差距／这才是真正的职业足球」类 Audit 结论腔（E4.5 同查）。

Stage 5 **LOGISTICS-ONLY CHECK**：到达→换衣→训练→喝水→离开且无 ENGINE／关系微变／承接 → `LOGISTICS_ONLY_SCENE`。另查 `ENGINE_LOSS`／`RELATIONSHIP_LOSS`／`CARRY_OVER_LOSS`／`FUNCTIONAL_DIALOGUE_OVERLOAD`（教练指令对白＞约70%）。再问一句：删掉教练口令和旁白解释之后，读者还能不能从动作和人物反应看懂这一章变了什么。看不懂，就回去补动作，不补结论句。升级或用人决定再问一句：删掉解释旁白，只留动作、对白和即时反应，读者还能不能看出这个决定为什么作出。看不出＝`DECISION_EVIDENCE_LOSS`，只改这一段的动作和反应，不加事实。FREE INTERACTION 不写示例台词。每个标了 REF-DERIVED 的 Beat，核对正文是否真的按参考的推进顺序和人物反应顺序写了；只有来源标签、正文另起一套，不算通过。**NEGATIVE-INSTRUCTION LEAK：** 禁写、已发生、不重复、HOLD 不得写成「没人……／没有再解释……」。一句话若主要是在告诉读者某件被禁止的事没发生，删掉。留下人物看见、听见、做出来的事。命中记 `INSTRUCTION_LEAK`，只改那一句。真实人物任期对不上故事日期，记 `HISTORICAL_DATE_MISMATCH`，只换身份，不改比分、技能和既定事件。

==================================================
PART B｜AUTHORIZED WHITELIST＋RHYTHM（v1.16）
==================================================

PART A 继续复杂（审计、DELETE、REJECT、HOLD、风险、Replacement、Payload、Drama、Emotion、Texture、Similarity）。

PART B 必须干净。禁止大量「不要／禁止／不得／不写／不补／FAIL／DELETE／REJECT」。禁项留 PART A。未授权默认不存在。

每个主要 Scene：CHAPTER HARD FACTS → SOURCE ROLE →（重要 Scene）TARGET SCENE ENGINE → CARRY-IN → RELATIONSHIP STATE → EVENT＋HUMAN CHAIN → SCENE MOTION → RHYTHM → LOCKED MEANING → FREE INTERACTION SPACE → TEXTURE → RELATIONSHIP EXIT → CARRY-OUT → STOP。章末写 CARRY-OVER。

每个 CORE Unit 必须含 RHYTHM（起步／诱导／误判／真正动作／球送出后／结果落地／余味）。禁止只有 MATCH DRAMA／INNER／EMOTION／TEXTURE／写／STOP 而没有 RHYTHM。

字数：写 EXPECTED NATURAL RANGE 或 CAPACITY: Short／Medium／Long。DO NOT PAD TO RANGE。功能、Reading Chain、Scene Motion 写完即停。`NEGATIVE_PROMPT_COMPRESSION`。

MATCH TEMPLATE 管宏观命运。LOCAL SUPPORT 不得新增宏观 Drama Turn、改比分、改进球者、改节点顺序。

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
REFERENCE_PROCESS_LOSS／TURN_COLLAPSE／CONCEPT_DUPLICATION／SYSTEM_CONCEPT_DUPLICATION／LOW_CHANGE_PADDING／TEXTURE_TEMPLATE_REPEAT／NEGATIVE_PROMPT_COMPRESSION  
REFERENCE_CAUSAL_LOSS／CAUSAL_GAP／CAUSAL_LOSS  
ENGINE_LOSS／DRAMA_LOSS／RELATIONSHIP_LOSS／CARRY_OVER_LOSS／LOGISTICS_ONLY_SCENE／FUNCTIONAL_DIALOGUE_OVERLOAD

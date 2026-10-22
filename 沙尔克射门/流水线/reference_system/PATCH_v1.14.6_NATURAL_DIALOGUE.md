# PATCH v1.14.6｜NATURAL DIALOGUE & INTERVIEW FLOW

> **v1.15：** 不再平级外挂。由执行母表 Stage 4 执行。本文件只溯源。

适用：MASTER v1.14.1 及后续。并入母表 A34、§7.15。

事实拆分 ≠ 句子拆碎。  
Interaction Beat ≠ 每个 Beat 必须单独一句。  
Dialogue Payload ≠ 人物必须逐条口播所有事实。

Final Execution 锁：问答阶段、信息顺序、对话功能、禁止新增事实。  
正文必须把已授权信息组织成正常人会这样问、这样答的自然对话。

## 记者可带已知背景

记者／教练／家人若已掌握部分事实，问题必须允许自然携带已有背景。空问题＋主角逐条念 Payload＝`QUESTION_AS_EMPTY_TRIGGER`／`PAYLOAD_AS_DIALOGUE_LIST`。

已授权事实出现在问句里，不算新增事实。记者可复述、概括、确认、把两个相关事实放进同一个问题。

## 「拆开说」＝阶段拆，不是一句一事实

授权四件（替补、自己进一个、给纳乔、二比二）分成两个问答阶段即可。禁止四句电报。答句允许 1–3 个完整自然句。允许「先／后来／当时／然后／所以／对／嗯」作语言桥，不新增剧情。

## 导演功能 ≠ 台词

「汗干了画面不好」「不同意就删」「先架机」首先是场景功能。用动作＋自然说明完成。禁止摄影／剪辑／合同条款腔。拍摄许可可写：「刚才拍了两段训练，你要是介意，我们就不用。」

## 极小桥接

允许：「对。」「嗯。」「后来呢？」「我看到记录上写……」「那场比赛呢？」「能说说当时的情况吗？」「你是说……？」「所以后来到了这里？」  
前提：不新增事实、判断、人物关系；不改变信息顺序。

## 停顿与短句

禁止动作一句→停顿一句→视线一句→对方没说话一句叠拍。最多一个有效停顿。  
普通采访／生活／训练：连续三个以上普通短句必须检查能否合并。短句留给情绪、发现、进球、哨、名字揭晓、章末。

采访默认流：接触 → 身份／许可 → 自然开场 → 一组相关事实 → 追问 → 第二组 → 结束。不要空问题＋念清单。

Fail：`PAYLOAD_AS_DIALOGUE_LIST`／`FACT_PER_SENTENCE_FRAGMENTATION`／`QUESTION_AS_EMPTY_TRIGGER`／`INTERVIEW_CONTEXT_MISSING`／`DIRECTORIAL_NOTE_LEAK`／`PAUSE_STACKING`／`SCRIPT_BEAT_OVERSEGMENTATION`／`DIALOGUE_TELEGRAPH_STYLE`

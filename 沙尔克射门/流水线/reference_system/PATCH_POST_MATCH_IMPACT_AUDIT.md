# PATCH｜赛后结果扩散／社会反馈保真

版本：v1.12.19  
挂在：`MASTER_REFERENCE_WORKFLOW_v1.12.18.md` 之上。不覆盖 v1.12.18。  
完整母规则副本：`MASTER_REFERENCE_WORKFLOW_v1.12.19.md`

只解决：重大表现只写进球／当场欢呼／转播确认／终场，下一章当没发生过。IMMEDIATE REACTION ≠ RESULT CONFIRMATION ≠ POST-MATCH CONSEQUENCE。

**大表现必须留下痕迹。欢呼不等于赛后影响。赛后影响不等于全国爆红。尺度跟身份走。删夸张吹捧，不删认可本身。**

---

重大比赛结果分三层：IMMEDIATE REACTION（扑上来／看台／门将回头／场边挥拳）；RESULT CONFIRMATION（解说／比分／慢镜／记者记录／终场）；POST-MATCH CONSEQUENCE（队友态度、教练再评价、更衣室、媒体、当地关注、第二天训练场、防守更重视、队内身份可见变化）。只写前两层 → POST_MATCH_IMPACT_MISSING。

触发（任一）：帽子戏法；两球以上且决定比赛；绝杀／绝平；首秀大爆发；连场关键进球；单场多助攻；制造决定性红牌；直接任意球决定比赛；门将连续关键扑救；明显超出当前身份；参考文明确进入赛后吹捧／媒体／队友评价块。普通进球不默认 HIGH。

Impact Event Span（不要求七层全写，须判断当前身份合理层）：Dressing Room／Coach／Media／Team Status／Public Layer／Next-day Echo／Behavioral Change。

Scale Matching：IMPACT LEVEL 必须匹配 COMPETITION LEVEL ＋ PLAYER STATUS。禁青年队三球→全国巨星→豪门疯抢→世界头条，除非上游授权。青年队／试训：队友、教练、青年队工作人员、本地记者、俱乐部官网／地方媒体、训练场边关注。一线队联赛可扩主流媒体／发布会／球迷／对手／转会关注。顶级／国家队才允许更大规模。

队友分层：调侃、惊讶、主动搭话、更愿意传球、训练盯更紧、老队员认可、半开玩笑提昨天、进球者被围、更衣室气氛变。禁止全员轮流夸、全员崇拜、「你太强了」排队。Social Elevation 靠行为，不靠排队吹捧。

教练至少检查一次：多看一眼／单独叫住／训练关注／对助理提一句／提醒控制训练量／更高难度对抗。禁止自动宣布首发、一线队签约、新合同、承诺未来核心，除非执行区授权。

媒体：参考有赛后媒体容量且身份允许，须检查迁移记者／本地报道／短标题／第二天场边记者／采访请求。不要求每次发布会。优先同类型参考＞地方媒体＞俱乐部周边＞训练场可见变化。禁无授权全国热搜／豪门报价／纪录报道。

Next-day Echo：上一场重大表现后，下一章进训练／宿舍／俱乐部／街上／集合，必须问昨天还看得见吗。至少一种：玩笑、教练关注不同、防守贴更紧、场边记者、工作人员搭话、更自然找他配合、当地报道被提。完全没有 → NEXT_DAY_RESET_FAIL。

训练章：不要只到场→热身→分组→训练。昨天须改变训练环境。属 POST-MATCH CONSEQUENCE，不是新剧情。

参考容量：帽子戏法后的发布会／队友评价／媒体标题／第二天议论，不能因「不写全国爆红」整块 PURE DELETE。FACT DELETE 纪录、具体媒体名、夸张范围。FUNCTION KEEP Recognition／Social Elevation／Media Echo／Status Change／Next-day Echo。

POST-MATCH IMPACT LEDGER：原参考赛后反馈容量；队友／教练／媒体／第二天余波；本书可迁尺度；删除；替换来源；最终 Impact Grade。原 HIGH、本书只写「大家都很高兴」→ GRADE_DOWNGRADE。

反过度：青年队 MEDIUM 即可（更衣室两三段、第二天两三处、一个本地记者／场边、教练一句）。不要再开论坛三帖、全国直播、采访会、十个队友夸。Recognition 已成立 → STOP。

第34章回测：三球＋红牌＋任意球＋青年队主场三比一 → TRIGGER＝YES，Level＝MEDIUM。至少：纳乔／他人提昨天三球；队内更自然／更重视；洛伦索明显关注恢复量；对抗盯人更认真；可选场边本地记者／工作人员多看一眼。禁全国爆红、一线队招人、豪门报价、宣布首发、正式采访长篇。

Final Gate：只有当场 Reaction 无 Consequence？终场后归零？第二天没人提？队友态度没变？教练无关注变化？参考媒体／评价全删？身份升级无可见行为？MAJOR PERFORMANCE＝YES 且 POST_MATCH_IMPACT＝NONE → FAIL。

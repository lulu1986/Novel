# PATCH｜Reference Prose Reconstruction／无旧稿条件下的正文骨架生成

版本：v1.12.6  
挂在：`MASTER_REFERENCE_WORKFLOW_v1.12.5.md` 之上。不覆盖 v1.12.5。  
完整母规则副本：`MASTER_REFERENCE_WORKFLOW_v1.12.6.md`

v1.12.5 解决：写什么、删什么、从哪补、Payload、Beat、Scene 匹配。  
本补丁解决：

**没有旧稿正文时，Final Execution 如何从参考文恢复可直接写成网文的正文骨架。**

旧稿只用于回测，不是必要输入。长期流程不得依赖旧稿。

---

## 两层（修订）

**Layer 1 Selection：** WHAT TO WRITE。  
**Layer 2 Expression Reconstruction：** HOW TO WRITE。不是模型自由写，而是从已选定参考文恢复可迁移的 Prose Structure。

即使没有任何旧稿：参考文 → 成熟正文骨架。

旧稿若存在：只校验、比较、发现 Expression Drift。禁止写成「没有旧稿就无法生成」。

---

## Reference Prose Extraction

Selection 完成后，对每个最终保留 Scene 回到参考原文，提取：句序、动作顺序、对白位置、一问多答、动作＋对白、重复、停顿、视角、段内组合、段间推进。

禁止只提取 Function（「助手称呼失误→主角尴尬」）。必须同时提取 PROSE PATTERN（动作→短对白→解释称呼来源→主角反应）。

---

## Prose Pattern（约束执行区，不写进正文）

PATTERN A：ACTION → DIALOGUE → MICRO EXPLANATION → REACTION  
PATTERN B：QUESTION → MULTI-LINE ANSWER → CLOSE  
PATTERN C：SOUND → SOUND AGAIN → VISUAL REVEAL  
PATTERN D：ACTION → OBJECT → SHORT COMMENT → SILENCE  
PATTERN E：RETURN → FATIGUE → GO OUT AGAIN → OUTSIDE OBSERVER

Final Execution = Selected Facts + Reference Prose Pattern → Target Prose Skeleton。  
禁止 Selected Facts → 模型自由生成几句。

MODE A Direct Mapping 必须两列：CONTENT MAPPING（换成什么事实）＋ PROSE MAPPING（原文怎么组织）。  
MODE B：DIRECT PROSE／REPLACE CONTENT／PATCH／DELETE。PATCH 也要借邻近 Pattern，禁止审计式事实条。

无完全匹配时：同 Scene 邻近 Pattern ＞ 同章其他 Pattern ＞ 同书同类型 ＞ 他书同类型 ＞ 模型自由组织（最后一级）。

---

## 正文模型自由度

Final Execution 完成 Reconstruction 后，正文模型只许：补必要主语、极轻连接、改语病、把骨架句写成完整中文。

不得：重排、新增动作／反应／心理／过渡、一问多答改多问多答、短拍焊长句、连续动作重新设计。

禁止分析语言泄漏：确认、判断、信息点、Payload、世界推进、情绪反馈、身份确认。

禁止「为了更顺」优化。糙句就是节奏。例：不要把「骂主帅。／也骂球员。」焊成「谁都别想清静」；不要把「又看了一眼。／没笑话他。」改成「没拿这件事开玩笑」；不要把「腿还有点酸，不过还是爬了起来。」拆成「酸归酸」。

---

## Expression Fidelity Gate

Content Fidelity 与 Prose Fidelity 分判。五项：Sequence／Dialogue Placement／Action Grouping／Pause-Repetition／Interaction Shape。

Content＝PASS 且 Prose＝FAIL → 不得进入正文生成。

---

## 总原则

**Selection 决定写什么。Reference Prose Reconstruction 决定怎么写。**  
参考文不仅提供事件，还提供句序、动作组合、对白位置、停顿和互动形状。  
Payload／Beat／Granularity 仍是选材／检查／保拍工具，不是写作模板、段落生成器、拆句器。  
没有旧稿也必须能生成成熟正文骨架。真正要继承的是参考文的 Prose Pattern，不是旧稿本身。

---

## 第24章口径

推进保留：球队输球 → 球迷骂 → 话头转到青年队 → 主角仍训练。禁止抽象成「外部压力→关注→努力」再重写。

纳乔：回来→看见还在练→包放回床→没笑→第二天跟着。禁止「被感染因此决定陪练」。

教练：助理观察→开口→教练看场→保留判断→助理问名单→教练连续回答。禁止「先总结→追问→宣布」。

夜练：食堂→再去场地→队友跟→天黑→回宿舍→提醒→第二天腿酸仍起来。

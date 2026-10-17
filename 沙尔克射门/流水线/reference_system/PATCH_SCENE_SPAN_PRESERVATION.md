# PATCH｜完整比赛区间保护

版本：v1.12.11  
挂在：`MASTER_REFERENCE_WORKFLOW_v1.12.10.md` 之上。不覆盖 v1.12.10。  
完整母规则副本：`MASTER_REFERENCE_WORKFLOW_v1.12.11.md`

只解决：高潮 Cluster 有 Process Skeleton，但 Selection 只截高潮附近几拍，参考文完整比赛推进区间被切短。局部细、整场薄。

**高潮不是场景。进球前那段比赛怎么走到这里，本身就是正文。**  
**Process Depth 解决 Cluster 内部。Scene Span Preservation 解决 Cluster 之间。**  
**先保完整 Scene Span，再做 Cluster。**  
**能删非法内容，不能顺手删掉合法比赛流程。**  
**局部写厚不能代替整段比赛完整。比赛薄，先查 Span，不先查句子。**

---

SCENE SPAN：从哪个比赛状态开始，到哪个比赛结果结束。禁止只列高潮动作链。

每个重要进球／红牌／绝佳机会必须提取：Pre-Action State、Transition、Build-up、Trigger、Core Action、Result、Immediate Reaction。

主参考重要比赛段先标 START ANCHOR / END ANCHOR。中间全部纳入 Span，再逐段 KEEP / REPLACE / DELETE / HOLD。禁止先滤掉中间过程再只处理高潮。

删除单位是段功能，不是距离高潮远近。回传、门将解围、第一落点、二点球、横向转移、边路推进、回找、补位、第二防守人移动、前插牵制、重新组织——同 Span 内必须单独判断。不能因「不是主角触球／离进球还有几拍／只是过渡」自动删。

Match Process Coverage：参考原始过程阶段不得只剩最后高潮三拍。合法且兼容的前置阶段必须保留、替换或功能补偿，否则 MATCH_PROCESS_COVERAGE = FAIL。

阈值：高潮前合法过程阶段约保留 60%–80%。只留最后 30%–40% → SCENE_TRUNCATION = HIGH。

可删：非法人物、系统、女主、直播纪录、论坛、冲突历史、不适用换人、时间数字、高辨识比喻。不得连带删它们之间仍合法的比赛过程。

顺序固定：Reference Search → Scene Selection → Scene Span Extraction → Span Audit → Cluster Division → Process Skeleton → Final Execution → Prose。禁止搜完直接抓高潮 Cluster。

最终执行区必须看出：状态 → 球权变化 → 推进 → 防守变化 → 高潮。只列高潮 → SCENE_SPAN_THIN = YES。

Volume：高潮前合法过程被大量截掉，不能靠把最后一个动作写更细来补，必须回 Selection 恢复 Span。

禁止错误补偿：加心理、看台、庆祝、作者解释、一个假动作写十行、重复同一次起脚。优先恢复真实比赛过程。

Final Prose Gate 增加 Scene Span Coverage、Match Process Coverage。SCENE_SPAN_THIN = YES 或 MATCH_PROCESS_COVERAGE = FAIL → 整章不通过。

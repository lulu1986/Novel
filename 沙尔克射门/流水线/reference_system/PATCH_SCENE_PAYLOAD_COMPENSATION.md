# PATCH｜Scene Payload Compensation／场景载荷补偿

版本：v1.12.3  
挂在：`MASTER_REFERENCE_WORKFLOW_v1.12.2.md` 之上。不覆盖 v1.12.2。  
完整母规则副本：`MASTER_REFERENCE_WORKFLOW_v1.12.3.md`

本补丁不解决段落颗粒度，也不解决对白自然度。

只解决：

**高信息量／高推进参考场被删除以后，目标章逻辑正确、Beat 也过，但有效信息量下降，读完「没有发生多少东西」。**

---

## 核心

**Micro Beat ≠ Scene Payload。**  
**段数 ≠ 信息量。**  
**删掉一个高 Payload 场景，可以删 Form，但不能默认删掉它贡献的阅读载荷。**

Scene Payload = 给读者的有效新增量，不是字数、对白数、段数。

十维：NEW_INFORMATION／WORLD_MOVEMENT／RELATIONSHIP_MOVEMENT／CAREER_MOVEMENT／CONSEQUENCE／DECISION／EMOTIONAL_MOVEMENT／FUTURE_PRESSURE／WORLD_TEXTURE／SYMBOLIC_RESIDUE。

一个 Effective Payload Unit = 一次真正的状态变化。看三遍、拿电话拨号、重复解释已知比分，都不算。

---

## 禁止用 Granularity 伪造厚度

拆成很多段 ≠ 补足内容量。主编「看、停、再看、派人、挂」如果只有「注意到＋派人」两变，仍是低 Payload。

---

## 高 Payload 场删除必须做 Payload Loss Audit

原场满足任意两项（新外部人物／机构、改职业处境、外界开始注意、推动媒体／俱乐部等动作、新现实压力、大量新世界信息、独立决定、下一章推进力）→ `MEDIUM/HIGH PAYLOAD SCENE`。

必须记：Source／Level／Functions／Deleted Form／Retained／Lost／Compensation Needed。

`NO COMPENSATION` 必须写清：删掉以后整章为什么仍然不薄。不能只写 `FORM不迁`。

---

## 允许的补偿

同功能换场景；一个大场拆成两个小场；用白名单人物／已有机构承担；用 World Movement 补偿（主角不必多做事）。

严禁伪补偿：多写心理、多看几遍、多拆动作、重复解释已知比赛、无授权围观／论坛／群聊。

不要靠系统升级、新任务、属性增长每次补厚度。

---

## 静场

吃饭、走路、回宿舍、加练、洗澡、收拾、过渡可以 LOW。  
**静场可以薄，整章不能全靠静场撑。**

---

## Chapter Payload Map + Gate

每章记录各 Scene 的 Payload Level、Effective Units、Main Function。

触发 `CHAPTER_PAYLOAD_COLLAPSE`：一个 HIGH 或两个 MEDIUM/HIGH 参考场被删，剩下全是 LOW。

Gate 见母规则 §69。`CHAPTER_PAYLOAD_COLLAPSE = YES` 不得输出最终执行区。

字数 1800／84 段不能自动通过。**字数是容量，Payload 才是内容。**

---

## 流程位置

Scene Selection → Form/Function → **Scene Payload** → Interaction Beat → **Payload Loss Compensation** → Prose Volume → Granularity → Naturalness → Final Execution

四者不互相替代：Beat＝有没有来回；Payload＝有没有东西；Granularity＝有没有被压平；Naturalness＝像不像小说。

---

## 四句

**删 Form 可以，删 Payload 必须审计。**  
**Micro Beat 不能冒充有效信息。**  
**静场可以薄，整章不能薄。**  
**参考章删掉的大场，不一定要原样补回来，但它贡献的「世界在动」必须有人承担。**

---

## 第21章口径（写入补丁，执行见指令文件）

Scene 1 家庭：MEDIUM，不扩。  
Scene 2 食堂＋夜训：LOW 合法，不加人、不加对白、不升级观察。  
Scene 3 国内主编：旧稿 LOW／不足，必须扩成 4–6 Units 的媒体注意过程，禁止记者上门。  
Scene 4 报纸：MEDIUM-LOW → MEDIUM；余味＋意义，不扩专题。  
禁止抢第22–23章、论坛、一线队、豪门、国家队、女主。

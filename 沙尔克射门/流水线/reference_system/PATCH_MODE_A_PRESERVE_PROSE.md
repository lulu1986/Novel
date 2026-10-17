# PATCH｜MODE A Preserve Prose／高匹配场景停止再设计

版本：v1.12.4a  
挂在：`MASTER_REFERENCE_WORKFLOW_v1.12.4.md` 之上。不覆盖 v1.12.4。  
完整母规则副本：`MASTER_REFERENCE_WORKFLOW_v1.12.4a.md`

本补丁不新增分析体系。只解决：

**MODE A / HIGH MATCH，且旧稿或映射句已经自然好读时，不得继续借 Naturalness、Payload、Granularity、Authorial Freedom 重新设计。**

**MODE A 的任务不是重新设计得更好。而是保住已经好读的东西。**  
**MODE A 不负责创造。MODE A 负责保存。**

---

## PRESERVE_MODE

Scene = MODE A → `PRESERVE_MODE = ON`。

默认关闭：主动改句序／换动作顺序／重组对白／压缩合法重复／加解释／补新情绪拍／短句改完整／口语改书面／为 Payload 加料／为 Granularity 再拆／为 Naturalness 重写整段。

处理顺序：参考原文 → 旧稿／已有映射 → 检查事实合法 → **只修非法点** → 保持原句序、段序、动作链 → Final Execution。

禁止：原文 → Function → Payload → Beat → 重新造一版。

---

## 旧稿优先

已有自然可读旧稿：本书硬事实 ＞ 现行禁项 ＞ **旧稿语言骨架** ＞ 参考段落节奏 ＞ 最终执行区措辞 ＞ 模型重新生成。

旧稿无事实冲突 → 优先修，不优先重写。只切掉坏的部分。

局部修订例：旧稿「把灯打开以后，林浩拿起了球。」＋禁开灯 → 「林浩拿起了球。」不要重写成独自走到球门前弯腰捡球。

---

## Authorial Freedom 降级（MODE A）

只允许：修语病、事实冲突、人物错误、数字错误、删除禁项、极轻口语修正。

禁止：因为更顺／更文学／更简洁／更自然／更完整而重排、删重复、换动作、补解释。

合法重复必须留（一声／又一声／未见先闻）。糙句合法：这家伙又做了一遍／就为了这个／还真认识／压根没往这边看／早说。糙不等于差。

动作＋对白组合不得改成一条说明（拦＋「先架起来」不要并成「让他先把摄像机架起来」）。

---

## 工具

Payload：只问删非法后场景有没有塌。没塌 → `PAYLOAD_COMPENSATION = NO`。  
Granularity：优先旧稿 → 参考原文 → 映射。不重新计算。  
Interaction Beat：原场已有来回 → `PASS`。

MODE B 也先 DIRECT／REPLACE／DELETE，只修缺口，不因整场不是 A 而推倒可用段。

---

## 最终执行区

MODE A 且已有旧稿：优先输出【沿用旧稿骨架】仅修改 1. 2. 3.  
不要默认重列完整逐段区。用户明确要求完整区时才列出，且须尽量保持旧稿顺序和句式。

---

## Preserve Gate

MODE A = YES 且「是否发生无必要重写」= YES → 最终执行区不得通过。

---

## 总原则

**MODE A：能不改就不改。**  
**已有自然旧稿：优先局部修，不整段重写。**  
**高匹配场景，Authorial Freedom 自动降级。**  
**Payload 是保险，不是加料命令。**  
**Granularity 是保真，不是切碎命令。**  
**Interaction Beat 是补缺口，不是加问答命令。**  
**合法重复不压缩。自然糙句不去糙化。**  
**参考文已经证明好读的结构，不重新发明。**

---

## 第22章口径

Scene 3／4：MODE A + PRESERVE_MODE。沿用 `正文.txt` 门卫／场边。不得再优化动作链。  
Scene 2：MODE B。留递手机→看→继续看→沉默。昨晚电话 DELETE／NO COMPENSATION。  
仅修非法点。无冲突则整章沿用。

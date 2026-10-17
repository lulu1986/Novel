# PATCH｜High-Match Direct Mapping／高匹配参考场逐段迁移

版本：v1.12.4  
挂在：`MASTER_REFERENCE_WORKFLOW_v1.12.3.md` 之上。不覆盖 v1.12.3。  
完整母规则副本：`MASTER_REFERENCE_WORKFLOW_v1.12.4.md`

本补丁解决：高匹配参考场仍被先抽象成 Scene／Payload／Beat／Granularity 再重设计，事实没错，原场节奏丢失。

**高匹配参考场，不重构。优先逐段映射，保留原场骨架，只替换非法事实。**

---

## 三档

每个独立 Scene 先填 `Reference Match Mode`。High Match Gate：场景形式／人物功能／动作顺序／信息顺序／对白关系／段落节奏可迁；非法内容比例＜40%。YES≥5 → MODE A；3–4 → MODE B；≤2 → MODE C。非绝对数学，必须优先考虑。

**MODE A HIGH MATCH：** 类型、人物功能、推进、动作／对白／信息顺序大多可迁，只需换人名球队数据。处理：`DIRECT PARAGRAPH MAPPING`。原文一段 → 保留／替换／舍弃 → 本书一段。不要先抽象再重写。

**MODE B PARTIAL MATCH：** 大体可用，有非法人物、功能冲突、缺场或载荷差。处理：`MAPPING + PATCH`。先留合法原始段落骨架，只对缺口调用 Payload／Beat／Compensation／Granularity。禁止整场推倒。

**MODE C LOW MATCH：** 只有功能相似。才允许完整 Scene Reconstruction。

---

## MODE A 优先级

原参考文段落骨架 ＞ 本书硬事实 ＞ 非法删除／替换 ＞ 人物与连续性 ＞ 自然口语化 ＞ Payload／Interaction／Granularity **诊断**。

后三者只发现明显问题，不得主动改造已经好读的原场。

---

## 逐段映射

先听见再看见、一声／又一声、单独成段对白，必须当可迁移资产。禁止改造成功能正确的流程说明。

段落结构本身也是参考资产：一句话一段、动作后停、重复推进、先动作后解释、先误判后修正、物件出现→意义→反应、章末停点。

---

## Delete Without Compensation

MODE A 非法段：先问删完是否仍完整。完整则 `舍弃。不补拍。` 不要为 Payload／字数／Coverage 强补。

只有删除导致因果断裂、失去转折、态度变化失去来源、World Movement 塌、章尾压力消失、明显空洞时才补偿。

Deletion Check：Causal／Rhythm／Payload Collapse／Character Logic Gap 全 NO → `Compensation Needed = NO`。

原参考章全部信息量 ≠ 目标章必须全部继承。结构完整、推进成立、有有效变化、不空，就可以比参考章轻。

---

## 工具降级（MODE A）

- Payload：只问「删完是否真薄」，不是等量继承。  
- Interaction Beat：原场互动已自然则只标 PASS，不再追问。删掉大量对话后互动塌了才介入。  
- Granularity：优先原文段落颗粒度。原文分拍不要合；原文同段不要为短拍指标拆。

旧版「原文／本书／处理」对 HIGH MATCH 重新成为一级工具。

禁止 MODE A：原文 → Function → Units → Beat → 重新设计。

---

## 补拍红线

允许：删后因果断；本书硬事实原文没有；身份不同缺桥；后续最小桥梁；功能丢失且章真变薄。  
禁止：为字数／Payload 分数／Coverage／Granularity 补拍。

---

## 旧稿

合法旧稿 = `Prose Skeleton Reference`。修旧稿优先局部手术，不做全身重写。

---

## 流程

```text
Reference Match Mode
MODE A：Direct Mapping → 非法事实修 → Naturalness → Payload/Beat/Granularity 仅诊断 → FE
MODE B：Direct Mapping → Gap Audit → 必要调用补丁 → FE
MODE C：Form/Function → Payload → Beat → Reconstruction → Granularity → Naturalness → FE
```

---

## 总原则

**高匹配参考场，优先逐段迁移，不重新设计。**  
**抽象工具是修补工具，不是默认重构工具。**  
**参考文好读的段落顺序本身就是资产。**  
**舍弃可以直接舍弃，不是所有 Payload 都必须补。**  
**旧稿如果自然，只修错，不重写。**  
**模式 A 靠迁移，模式 B 靠迁移＋补丁，模式 C 才重构。**  
**先问「原场能不能直接用」，再问「要不要重新设计」。**

---

## 第22章口径

- C29-S2／S3：MODE A。门卫＋场边必须逐段迁移，不重构。  
- C29 车上材料：MODE B。留递手机／看完沉默。删拜仁、官网、飞机、吊射、一球三助。  
- C29-S1 昨晚接电话整组：`DELETE / NO COMPENSATION`。第21章已派人。不要倒回骂老板、去不去、开除。

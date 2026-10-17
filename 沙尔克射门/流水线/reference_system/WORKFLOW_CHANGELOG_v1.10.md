# WORKFLOW_CHANGELOG_v1.10

v1.9 文件与 v1.9 日志不改。本文件只记 v1.10。

## v1.10｜2026-10-11

问题：

v1.9 能判定「用流程顶互动不合格」，但不能阻止继续用过窄白名单硬执行。第14章删的是 C13-S1 高互动；门卫已在场却被临时规定不说话；于是只能用记本、数背心填字。流程把临时禁言当成硬钉子。

新增：

1. Dynamic Character Constraint Review。人物限制服务于连续性，不是为了让章节失去互动。
2. 三档：HARD_LOCK / SOFT_LOCK / BEHAVIOR_LOCK。
3. 七条触发条件。触发后不得生成最终执行区。
4. Unlock Priority：先解除在场禁言 → 扩大已有角色功能 → 匿名工作人员 → 才调用原计划不在场的已有角色。
5. 禁止为互动随便加人。六问最小合法解。
6. Character Constraint Ledger。
7. 「禁止说话」必须写原因和等级。
8. 互动补偿优先于早期临时禁言（HARD_LOCK 除外）。
9. Interaction Deficit → 角色类型映射。`CHARACTER_INTERACTION_REQUIREMENT_MATRIX.md`
10. 六步场景解锁。全体不合法则输出「当前人物约束导致互动替代无法完成」，不得用流程微拍。
11. 候选 Scene 人物检查字段。SCENE_REPLACEMENT_LOG 增 Unlock 字段。
12. Character Constraint Check 作为进入最终执行区门槛。
13. 第14章：门卫 BEHAVIOR_LOCK 建议 1—3 句；家里电话 NOT_SELECTED；压缩记本和数背心；缺口未解决不生成执行区。

被加强的 v1.9 规则：

- Character Availability 不再停在「白名单过窄」一句，必须审查限制等级。
- 核心互动仍 ❌ 且限制可审时，必须先 Review，不能改用流程凑覆盖率。

# WORKFLOW_CHANGELOG_v1.12

v1.11 文件与 v1.11 日志不改。本文件只记 v1.12。

## v1.12｜2026-10-12

问题：

检查项已经能管 Form、Function、Volume、Interaction Type。第21章家庭电话 FORM 保留了，内部互动变化大量丢失。字数四五百，读起来仍平。Scene Type Match 被当成 Scene Drama Match。对白句数冒充互动拍。

新增：

1. Interaction Beat：关系／态度／信息／情绪的有效推进。不是一句对白、一个换行。
2. Source / Target Interaction Beat Map。
3. Scene Match 四档：FORM / FUNCTION / INTERACTION_BEAT / PAYLOAD。四档才 FULL_DIRECT_MATCH；只有前两档 = INTERACTION_THIN。
4. Beat Coverage Ratio（ordinary 0.65 / important 0.75 / HIGH 0.80）。
5. 禁止对白句数冒充互动拍。INFORMATION_DUMP_RISK。
6. Interaction Turn；effective turns 优先于对白行数。
7. 生活场可以没冲突，不能没来回。职业场看阻力，生活场看来回。不同 Scene 不同密度。
8. Life Interaction Score（6 项 ×0—2，HIGH ≥8）。
9. FORM 删除时互动拍也必须补。Interaction Deficit Ledger（Beat 版）。
10. Scene Drama Gate 七问。
11. 搜索停止增加 Beat / Turns / Dump 条件。
12. `planning/INTERACTION_BEAT_LEDGER.md`。SCENE_REPLACEMENT_LOG 增 Beat 字段。
13. 第21章电话：改为 INTERACTION_THIN；报纸场检查通过不扩写。电话 Deficit 解决前不生成最终执行区。

被加强的 v1.11 规则：

- FUNCTIONALLY_COMPENSATED 仍不够：还要看互动拍有没有补上。
- DIRECT_MATCH 不再等于「还是打电话」。

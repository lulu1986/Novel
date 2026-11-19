# 已停用｜旧流程清单

**不是现行入口。** 现行入口是 `00_CONTROL/ACTIVE_MANIFEST.md`。本文件从 2026-11-17 起只保留当时的流程记录。三个写作脚本已硬阻断。

以下是 2026-11-14 的原文，状态曾写作 v1.3.8-context-sense。不要再把它当成流程入口。

工作流规格和研究场景库都在。已登记原文是 R01–R08 八本。没有《冰河降临：开局获得物品复制》全文；R08《从无限复制到执掌冰河末世》是另一本书，别名不是这个书名。没有正式章节。隔离测试若出现在 `09_WORKFLOW_TESTS/`，不算生产，也不得宣称流水线已经能稳定生产正文。

---

## 分工

| 角色 | 做 | 不做 |
|---|---|---|
| Cursor | 检索、核对原文位置、阅读过程分析、场景匹配、备料审计、最终执行区、正文完成后的校验 | 不写小说正文；不替用户决定世界观、主角能力和重大剧情 |
| 用户 | 确认硬事实、禁项、重大选择、最终版本 | 不必重写执行区里的场面技术分析 |
| ChatGPT | 只根据该章 Final Execution 和随附参考材料写原创正文 | 不重新规划本章剧情；不把审计区里已删除的内容写回来 |

正文模型看不到审计区。审计区里的否决、删除和风险不得渗进执行区。

---

## RULE OWNERS

| 职责 | Owner |
|---|---|
| 流程阶段、闸门、失败码、优先级 | `MASTER_SURVIVAL_WORKFLOW_v1.0.md` |
| 场景卡、五套索引、检索 | `SCENE_DATABASE_SPEC_v1.0.md`。正式候选只来自 `02_SCENE_DATABASE/data/research_scenes.sqlite` 里 `evidence_status = VERIFIED` 的行。`data/scenes.sqlite` 是演示库 |
| 交给 ChatGPT 的文件格式 | `FINAL_EXECUTION_SPEC_v1.0.md` |
| 人物、物资、地图、能力、两条时间线 | `CONTINUITY_SPEC_v1.0.md` |
| 参考书是否真实存在 | `01_REFERENCES/REFERENCE_REGISTRY.md` 与 `reference_db/BOOK_REGISTRY.md` |
| 足球规则从哪来、迁了什么 | `migration/FOOTBALL_WORKFLOW_AUDIT.md`、`MIGRATION_MATRIX.md` |
| 版本变更 | `WORKFLOW_CHANGELOG_v1.0.0.md` |
| 来源追溯、核验状态 | `SOURCE_TRACE_PATCH_v1.0.md` |
| 主参考锚定、等效替换、指令内的来源展示 | `P0_ANCHOR_PATCH_v1.0.md`。这一条是生成和审计的必经步骤 |
| 步骤状态、执行记录、审计独立性、正文许可 | `EXECUTION_AUDIT_PROTOCOL_v1.0.md`。执行模型不得自行把完成声明标成 PASS |
| 生成前的剧情压力测试、自动修复界限、批次闸门 | `P1_STORY_GATE_v1.0.md`。实际判定由 `check_chapter_batch.py` 执行，`begin_official_chapter.py` 必须调用它 |
| 环境适配与常识反驳 | `P0_ANCHOR_PATCH_v1.0.md` 与 `P1_STORY_GATE_v1.0.md`。第 4 章以后使用同一个 `check_chapter_batch.py`，不另设入口 |

一个规则只有一个 Owner。其他文件只引用，不另写一套定义。

---

## 允许阅读

写执行区之前：

1. 本 Manifest  
2. `MASTER_SURVIVAL_WORKFLOW_v1.0.md`  
3. `CONTINUITY_SPEC_v1.0.md` 和用户已经确认的状态账  
4. `SCENE_DATABASE_SPEC_v1.0.md`  
5. Registry 里文件仍在的书，才允许打开原文  
6. `FINAL_EXECUTION_SPEC_v1.0.md`  
7. `04_OUTLINES/CURRENT_DIRECTION.md`  
8. `SOURCE_TRACE_PATCH_v1.0.md`  
9. `P0_ANCHOR_PATCH_v1.0.md`  
10. `EXECUTION_AUDIT_PROTOCOL_v1.0.md`  
11. `P1_STORY_GATE_v1.0.md`

演示库 `02_SCENE_DATABASE/data/scenes.sqlite` 里的记录只能用来检验检索。不得写进正式章节的 Reference Mapping。研究库里 `PRIOR_NOTES` 和 `UNVERIFIED` 也不能写进正式匹配。

足球项目目录不在本项目的默认阅读集里。需要对照旧规则时，只读审计报告和迁移矩阵里已经引用的结论，不把沙尔克执行区当末日章节。

---

## 故事设定的三层

| 层 | 现在是什么 | 能不能当输入 |
|---|---|---|
| 用户确认的方向 | `04_OUTLINES/CURRENT_DIRECTION.md` 第一节 | 能 |
| 尚未确认的设计 | 同一文件第二节，以及 `V3_CHANGELOG_AND_DECISIONS.md` 的暂定项 | 不能当成既成事实送进执行区 |
| 已退出的旧方案 | `archive/v0.1_楼内方案/`；V0.6–V0.8 集装箱、铭刻、冲击；`05_POWER_SYSTEM_DESIGN/` 旧稿 | 不能 |

## 现在不能做的事

- 用户没有给出本章硬事实时，不得生成正式 Final Execution。
- 正式执行区只能由 `begin_official_chapter.py` 创建。它先调用 `check_chapter_batch.py`，再调用 `check_official_ledger.py`。任一不是通过，就不生成文件，也不得用 `09_WORKFLOW_TESTS/` 里的测试人物、城市或车况填空账。
- 原文文件打不开时，不得虚构章节、原文和 Hash。
- 不得把暂定的天数、金价、积分和容积写成已经锁定的事实。
- 不得把归档大纲、V0.8 集装箱账或八本旧候选名单串成新书情节。
- 不得把演示场景写成「来自某本参考书」。
- 不得把 `verification = reread` 直接当成已经复核。研究库的 `evidence_status` 只用于检索。来源审计的 VERIFIED 必须本轮读过对应原文，不能沿用卡片上的旧标记。
- 执行模型不得把自己的完成声明标成 PASS。审计建议不得自动改现行剧情、锁定事实和时间账。

---

## 目录

| 路径 | 现在有什么 |
|---|---|
| `00_PROJECT_CONTROL/` | 现行规则 |
| `migration/` | 足球审计 |
| `01_REFERENCES/` | R01–R08 八本原文与登记。没有《冰河降临：开局获得物品复制》 |
| `02_SCENE_DATABASE/` | 演示库 `scenes.sqlite`；研究库 `research_scenes.sqlite` |
| `03_WORLD_BIBLE/` | 状态账仍是空栏。锁定的能力规则在 `CURRENT_DIRECTION.md` 和 `V3_CANON.md`，不在本账展开。暂定数值未入账 |
| `04_OUTLINES/` | 现行入口 `CURRENT_DIRECTION.md`。V3 细则在同目录。V0.6–V0.8 和 `archive/` 不是入口 |
| `06_FINAL_EXECUTION/` | 空白模板，不是章节 |
| `09_WORKFLOW_TESTS/` | 演示检索、研究库报告、整合审查 |
| `reference_db/` | 场景 jsonl、章节表、历史补丁。补丁不可重跑 |

`05_CHAPTER_PREP/`、`07_MANUSCRIPT/`、`08_QA_LOGS/` 还没有正式章节。

---

## 下一阶段

正式写作前还差空账四项和正文模型。253 条未复核场景、正式正文的改句回路，放在试运行之后逐步做，不反过来重做世界观或前 24 章。

1. 空账阻断已经启用。人物、地点、时间、车辆状态四项仍是未设定，正式第 1 章保持停止。  
2. 下一步接通正式正文模型。未接通前，不把隔离测试里的替补正文当成质量已稳定。  
3. 上面两项完成之后，才试运行第 1 章。测试章仍不得进入 `07_MANUSCRIPT/`。  
4. 未复核的卡仍不能进入正式匹配。复核按章取用，不在这一步清完 253 条。

# ACTIVE PIPELINE MANIFEST｜末日重生

**ACTIVE STATUS: v1.2.0-integration**  
日期：2026-11-01

本文件是本项目的流程入口。文件名里的版本如果和这里的状态不一致，以这里为准。

工作流规格、研究场景库和六本原文都在。没有正式章节试运行。不得宣称流水线已经能稳定生产正文。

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

演示库 `02_SCENE_DATABASE/data/scenes.sqlite` 里的记录只能用来检验检索。不得写进正式章节的 Reference Mapping。研究库里 `PRIOR_NOTES` 和 `UNVERIFIED` 也不能写进正式匹配。

足球项目目录不在本项目的默认阅读集里。需要对照旧规则时，只读审计报告和迁移矩阵里已经引用的结论，不把沙尔克执行区当末日章节。

---

## 故事设定的三层

| 层 | 现在是什么 | 能不能当输入 |
|---|---|---|
| 用户确认的方向 | `04_OUTLINES/CURRENT_DIRECTION.md` | 能。只限该文件第一节 |
| 尚未确认的设计 | 同一文件第二节：能力规则、姓名、灾害、城市、同伴 | 不能补写，不能送进执行区 |
| 已废弃旧方案 | `04_OUTLINES/archive/v0.1_楼内方案/`：周屿、11 楼、无系统、固定楼内生存 | 不能 |

## 现在不能做的事

- 用户没有给出本章硬事实时，不得生成正式 Final Execution。
- 原文文件打不开时，不得虚构章节、原文和 Hash。
- 不得把「资源驱动的特性强化」写成具体规则。规则未确认。
- 不得把归档大纲或八本旧候选名单串成新书情节。
- 不得把演示场景写成「来自某本参考书」。
- 不得把 `verification = reread` 直接当成已经复核。复核结果只看 `evidence_status`。

---

## 目录

| 路径 | 现在有什么 |
|---|---|
| `00_PROJECT_CONTROL/` | 现行规则 |
| `migration/` | 足球审计 |
| `01_REFERENCES/` | 六本原文与登记 |
| `02_SCENE_DATABASE/` | 演示库 `scenes.sqlite`；研究库 `research_scenes.sqlite` |
| `03_WORLD_BIBLE/` | 状态账。能力只有方向，没有规则 |
| `04_OUTLINES/` | 现行入口 `CURRENT_DIRECTION.md`。旧草案在 `archive/` |
| `06_FINAL_EXECUTION/` | 空白模板，不是章节 |
| `09_WORKFLOW_TESTS/` | 演示检索、研究库报告、整合审查 |
| `reference_db/` | 场景 jsonl、章节表、历史补丁。补丁不可重跑 |

`05_CHAPTER_PREP/`、`07_MANUSCRIPT/`、`08_QA_LOGS/` 还没有正式章节。

---

## 下一阶段

1. 继续抽样复核研究场景。未复核的卡不能进入正式匹配。  
2. 用户确认能力规则、灾害和开局硬事实之后，才允许写第一章正式 Final Execution。  
3. 测试章不得进入 `07_MANUSCRIPT/` 的正式正文。

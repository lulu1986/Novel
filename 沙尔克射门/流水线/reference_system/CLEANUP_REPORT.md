# Cleanup Audit

日期：2026-10-22  
ACTIVE STATUS：v1.16.0  
Git：仓库在 `小说/`，未执行 reset／clean -fd。未提交（用户未要求 commit）。

清理前计数（`流水线/`）：md+txt 239；reference_system 文件 166；PATCH 46；MASTER_REFERENCE_WORKFLOW 36；CHANGELOG 36；logs 56；逐段 30；口令 2。

清理后：md+txt 88（−63%）；reference_system 文件 58（−65%）；PATCH 0；MASTER_WF 1；CHANGELOG 1；logs 23；逐段 6（仅第6–11章）；口令 0。archive 仅 README。Broken ALLOWED paths：0。

---

## KEEP

文件：ACTIVE_PIPELINE_MANIFEST.md  
原因：唯一入口  
现行依赖：所有流程第一步

文件：MASTER_TABLES_v1.13.0.md  
原因：仲裁 Owner  
现行依赖：Manifest

文件：MASTER_REFERENCE_WORKFLOW_v1.13.0.md  
原因：选场 Owner（正文旧条款仍有未横幅容量／关系条款）  
现行依赖：Manifest

文件：FOOTBALL_WEBNOVEL_EXECUTION_MASTER_v1.15.md  
原因：正文 Owner  
现行依赖：Manifest／入口

文件：READING_CHAIN_SCHEMA_v1.16.md  
原因：Reading Chain 唯一 Schema  
现行依赖：Manifest A44

文件：match_template/MASTER_v1.14.0_MATCH_TEMPLATE_FIRST.md + A/B/C catalog + SEASON/PROGRESSION MAP  
原因：比赛命运与索引  
现行依赖：A30／MATCH-0

文件：REFERENCE_REGISTRY.md  
原因：书身份  
现行依赖：Tables／WF

文件：reference_system/planning/*  
原因：usage／replacement 账本  
现行依赖：Manifest 资产

文件：reference_map/*（书根）  
原因：Scene map  
现行依赖：Manifest

文件：logs 现行最终执行区 12–17／18–21／22–25／26–29／30／31–34＋12至39入口＋38至41关系预留  
原因：CURRENT FINAL  
现行依赖：Manifest／入口

文件：logs 第6–11章逐段（含重写第6章）  
原因：冻结章唯一指令源  
现行依赖：Manifest「仅冻结章」

文件：WORKFLOW_CHANGELOG_v1.13.0.md  
原因：现行变更日志  
现行依赖：弱；保留不进默认 Read Set

文件：审查轮／禁写词表／scan_ban_list.py  
原因：文笔审查  
现行依赖：workspace rules

文件：场次卡_场次0–4  
原因：开篇场次卡，可能仍是 Ch1–11 对照  
现行依赖：REVIEW 边缘；先 KEEP

文件：logs/抽取_参考A_*  
原因：文笔抽取资产  
现行依赖：REVIEW；KEEP

文件：match_template 历史审计／CH46 计划等  
原因：比赛连续性资产  
现行依赖：MATCH 规划；KEEP

文件：regression/*  
原因：v1.16 回归资产  
现行依赖：Manifest 回归

---

## ARCHIVE

文件：流水线/archive/README.md（目录占位）  
原因：声明禁止读取；普通旧版进 Git 不进 archive，避免膨胀  
替代文件：git history  
是否有唯一内容：无历史正文，仅说明

未把 46 份 PATCH 搬进 archive。

---

## DELETE SAFE

### Old Masters（35）

`MASTER_REFERENCE_WORKFLOW_v1.2.md` … `v1.12.24.md`  
原因：已被 v1.13.0 替代  
已合并至：v1.13.0＋Tables  
现行引用：无（WF 顶部补丁列表已删）

### Old Changelogs（35）

`WORKFLOW_CHANGELOG_v1.2` … `v1.12.24`  
原因：历史  
已合并至：CHANGELOG_v1.13.0 摘要  
现行引用：无

### All PATCH_*.md（46）

含 PATCH_v1.15.2–9 及更早全部  
原因：100% 已吸收进 Tables／Execution Master（v1.15.2–9 声明 HISTORICAL；更早在 §8）  
现行引用：无  
逐份：有效规则已进 Master；无未吸收唯一规则；入口不再直接读文件

### 口令（2）

`口令_生成逐段写作指令.txt`  
`口令_Claude网页_按场次.txt`  
原因：逐段／场次卡路径已 superseded  
指针已改：用法.txt、提示词.txt、claude-brief-density.mdc、REFERENCE_REGISTRY、planning/reference_selection_rules.md

### 作废／分流最终执行区（6）

- 指令_第18至20章_最终执行区.md  
- 指令_第21至24章_最终执行区.md  
- 指令_第25至26章_最终执行区.md  
- 指令_第27至32章_最终执行区.md  
- 指令_第33至34章_最终执行区.md  
- 指令_第35至39章_最终执行区.md  

替代：18–21／22–25／26–29／30／31–34

### 12章起逐段（约 24）

第12–25、26–30、31–34、35–39 相关 `*_逐段.md`  
原因：入口写明作废  
不删第6–11章逐段

### 审计旧稿（2）

`审计_跨章Payload_v1.12.23.md`  
`审计_武磊关系连续性_v1.12.21.md`

### logs 回归原文

`logs/回归_v1.16_第31至34与第14章.md`  
已复制到 `regression/INDEX_v1.16.md`

---

## REVIEW REQUIRED

文件：永久总指令_按场次.md  
原因：旧 Claude 粘贴路；提示词第一行曾引用，已改指针，文件本身可能仍被人工使用  
潜在风险：删了断人工习惯

文件：extract_*.py  
原因：参考抽取脚本，非现行生成链  
潜在风险：重建 craft 索引

文件：场次卡 0–4  
原因：开篇对照  
潜在风险：Ch1–11 简报唯一源之一

文件：抽取_参考A_*  
原因：文笔库存  
潜在风险：丢对白样本

文件：match_template/HISTORICAL_*、CH46_*、REVISED_*、FINAL_VALIDATION、CONTINUITY_IMPACT、OLD_MATCH_TO_NEW  
原因：长期比赛资产 vs 一次性报告  
潜在风险：未来场次对照

文件：planning/CHAPTER_12_20_REFERENCE_PLAN.md（reference_system/planning）  
原因：可能过期  
潜在风险：旧计划被误读；保留但不进默认必读

文件：书根 `planning/reference_selection_rules.md`  
原因：已改指针指向 Manifest；内容与 WF 可能重复  
潜在风险：语义重复；本次不删书根规划

文件：用法.txt  
原因：已改写成 Manifest 入口，文件保留为人口说明

---

## PRE-CLEANUP PLAN（执行记录）

将删除：旧 Master 35、旧 changelog 35、PATCH 46、口令 2、分流最终执行区 6、12+逐段、2 审计、logs 回归副本。  
将归档：仅 archive/README（不搬 PATCH）。  
将保留：见 KEEP。  
未覆盖未提交的 v1.16 核心修改（那些文件只改指针／去重，不删）。

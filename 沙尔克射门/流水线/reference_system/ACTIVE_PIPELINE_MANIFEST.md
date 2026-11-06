# ACTIVE PIPELINE MANIFEST

**ACTIVE STATUS: v1.17**  
Cursor 任何流程第一步必须先读本文件。  
禁止自行判断哪个文件名版本更新。  
文件内部版本号与文件名不同时，以本 Manifest 的 ACTIVE STATUS 为准。

禁止读取 `流水线/archive/`（含 `archive/workflow_history/`）。  
禁止读取已删除的 PATCH／旧 Master／旧逐段（Git 可查，现行不可读）。  
禁止把 Execution **E5** 当成 **Pipeline Stage 5**。

---

## RULE OWNERS

| 职责 | OWNER | 其他文件 |
|------|--------|----------|
| Pipeline Stage／Gate／Fail 登记／优先级 | MASTER_TABLES | inherit |
| Reference Selection／Scene 分析／Function Recovery | MASTER_REFERENCE_WORKFLOW | inherit |
| 参考证据门（先读连续原文，再写 PART B；主题相近不得当成段落出处） | MASTER_REFERENCE_WORKFLOW「REFERENCE EVIDENCE GATE」 | 其他文件不得把功能相近标成动作出处 |
| Source／Target Reading Chain Schema（含 T0） | READING_CHAIN_SCHEMA_v1.16 | WF 引用；Tables 登记 A44／A45／A46 §12 |
| Causal Trigger／WHY NOW 选材 | MASTER_REFERENCE_WORKFLOW | Tables A45 inherit；T0 inherit Schema |
| Scene Engine／Relationship／Carry-over | MASTER_REFERENCE_WORKFLOW | Tables A46 inherit；PART B inherit EXECUTION_MASTER |
| Match Fate（比分／进球序／红牌／逆转／终场） | MATCH_TEMPLATE | Tables A30 inherit |
| Prose Rendering（PART B→正文，E1–E9＋E4.5） | EXECUTION_MASTER | inherit |
| 系统出现位置（任务／完成／领奖／开箱／看面板何时出现） | EXECUTION_MASTER「系统出现位置」 | 写作宪法只留短条；不跟满级传球另排一套 |
| CAUSAL LOCK（重大跃迁 PART B 前；含结局差与升级门槛） | EXECUTION_MASTER | Tables A45／A48 inherit |
| Reference Loss Audit＋Causal Loss Audit（正文后） | EXECUTION_MASTER 执行；登记在 MASTER_TABLES **Pipeline Stage 5** | inherit |
| 字数／容量档 | MASTER_TABLES A3／A44 | 其他处只写 EXPECTED NATURAL RANGE，NOT A MINIMUM TARGET |
| 参考书身份 | REFERENCE_REGISTRY | inherit |

一个规则只有一个 Owner。其他文件不得重新定义同一规则。

---

## ALLOWED ACTIVE READ SET

其余默认 **DO NOT LOAD**。

### 规则

- `流水线/reference_system/ACTIVE_PIPELINE_MANIFEST.md`
- `流水线/reference_system/MASTER_TABLES_v1.13.0.md`
- `流水线/reference_system/MASTER_REFERENCE_WORKFLOW_v1.13.0.md`
- `流水线/reference_system/FOOTBALL_WEBNOVEL_EXECUTION_MASTER_v1.15.md`
- `流水线/reference_system/READING_CHAIN_SCHEMA_v1.16.md`
- `流水线/reference_system/match_template/MASTER_v1.14.0_MATCH_TEMPLATE_FIRST.md`
- `流水线/reference_system/REFERENCE_REGISTRY.md`

### 比赛资产（正式比赛才读）

- `流水线/reference_system/match_template/A_MATCH_CATALOG.md`
- `流水线/reference_system/match_template/B_MATCH_CATALOG.md`
- `流水线/reference_system/match_template/C_MATCH_CATALOG.md`
- `流水线/reference_system/match_template/MATCH_SEASON_MAP.md`
- `流水线/reference_system/match_template/MATCH_PROGRESSION_MAP.md`

### 参考地图／规划账本

- `reference_map/*`
- `流水线/reference_system/planning/*`

### 当前章节入口与 PART B

- `流水线/现行写作入口.md`（先读这个。下一张只写第48–50章）
- `流水线/生成下一张指令.md`（第51章以后才按这个新开指令）
- `流水线/logs/指令_第12至39章_现行入口.md`（停在第43章，不得当现行入口）
- `流水线/logs/指令_第12至17章_最终执行区.md`
- `流水线/logs/指令_第18至21章_最终执行区.md`
- `流水线/logs/指令_第22至25章_最终执行区.md`
- `流水线/logs/指令_第26至29章_最终执行区.md`
- `流水线/logs/指令_第30章_最终执行区.md`
- `流水线/logs/指令_第31至34章_最终执行区.md`
- `流水线/logs/指令_第35至37章_最终执行区.md`
- `流水线/logs/指令_第38至40章_最终执行区.md`
- `流水线/logs/指令_第41至43章_最终执行区.md`
- `流水线/logs/指令_第44至46章_最终执行区.md`
- `流水线/logs/指令_第45至47章_最终执行区.md`
- `流水线/logs/指令_第48至50章_最终执行区.md`
- `流水线/logs/指令_第51至57章_最终执行区.md`
- `流水线/logs/指令_第38至41章_关系预留.md`（预留；38–43 已有最终执行区）

第1–11章冻结：仅当处理冻结章时可读 `流水线/logs/指令_第6至11章相关逐段`。默认不读。

### 回归（审过程丢失时）

- `流水线/reference_system/regression/*`

### 审查工具（文笔审查任务，不是选材）

- `流水线/禁写词表.txt`
- `流水线/scan_ban_list.py`
- `流水线/审查_轮*.txt`

---

## FIRST STEP

1. 本 Manifest  
2. MASTER_TABLES（新开指令先看 A49）  
3. 正式比赛：MATCH TEMPLATE FIRST＋所需 catalog／season map  
4. 选场：MASTER_REFERENCE_WORKFLOW 文首 v1.17＋READING_CHAIN_SCHEMA。入选场景必须打开原文连续段  
5. 新开指令：先按 Workflow「章节边界」看过滤后从哪里断章，Capacity Gate 通过或明确标未通过之后，才写 Final Execution  
6. 正文：EXECUTION_MASTER＋该章已发出的 PART B。未通过容量门的章不交给正文模型凑字  

---

## CURRENT OUTPUT VERSIONS

| 章 | 文件 | 指令内部版本 |
|----|------|----------------|
| 12–17 | `指令_第12至17章_最终执行区.md` | v1.16.0 |
| 18–21 | `指令_第18至21章_最终执行区.md` | v1.15.2 |
| 22–25 | `指令_第22至25章_最终执行区.md` | v1.15.2 |
| 26–29 | `指令_第26至29章_最终执行区.md` | v1.15.2 |
| 30 | `指令_第30章_最终执行区.md` | v1.15.8 |
| 31–34 | `指令_第31至34章_最终执行区.md` | v1.16.1 |
| 35–37 | `指令_第35至37章_最终执行区.md` | v1.16.1 |
| 38–40 | `指令_第38至40章_最终执行区.md` | v1.16.2 |
| 41–43 | `指令_第41至43章_最终执行区.md` | v1.16.4 |
| 44–46 | `指令_第44至46章_最终执行区.md` | v1.16.5（第45–46章写法已作废） |
| 45–47 | `指令_第45至47章_最终执行区.md` | v1.16.5 |
| 48–50 | `指令_第48至50章_最终执行区.md` | v1.16.5 |
| 51–57 | `指令_第51至57章_最终执行区.md` | v1.17（作者已授权补充；v1.16.5 在 backups） |

正文已写过埃瓦尔上半场和第一次拉边。下一张按比赛日期命名：`指令_2019-09-15_西班牙人2比0埃瓦尔_下半场.md`（v1.17）。终场西班牙人 2比0 埃瓦尔。不要拿 `指令_第48至50章_最终执行区.md`，那是 2019年9月1日格拉纳达，终场 1比1。`experimental_v1.17/` 只留研究过程，不再当待批指令。

第1–47章正文已经写完。这些章的旧执行区只留档案。事实以 `正文.txt` 为准，不以旧 PART B 重写。已知冲突：第45–47章指令仍写近门柱推射；正文第46章是亨利弧线打门柱，第47章是朴智星满场后再冲、右脚 1比1。第41–43章指令写控球 51；正文第24章起是 53，第43章是罗本急刹内切打门柱。第35–40章、第44–46章文件头已标明不要重写。

写已发出的第48–57章正文，不读 `足球网文写作研究/`，也不读 `足球网文精读Map/`。新开指令做 Narrative Map 时，段落编号查 `足球网文精读Map/A_paragraphs.jsonl` 与 `B_paragraphs.jsonl`。功能字段是「无」的，必须回原文填写，不能把标签当成已精读。`足球网文写作研究/` 仍不进 FIRST STEP。

下一张可执行正文：`指令_2019-09-26_客场塞尔塔_范尼梅开二度.md`。写完再写 `指令_2019-09-26终场至09-27_西班牙人2比0塞尔塔.md`。终场西班牙人 2比0 塞尔塔。评价 C，第二天青铜箱，防守 43→45。开箱那章写完再写 `指令_2019-09-27下午至09-28_塞尔塔赛后.md`：记者先问，武磊接话，新闻官拦住，明天休息；吃饭后再碰球；一条标题。不开球。空窗写完再写 `指令_2019-09-29_主场巴拉多利德_中场落后.md`：上半场 0比1，中场颁布逆转任务，卡列里扳成 1比1，林浩亨利左脚反超成 2比1。不吹哨。不用范尼。评价 B，第二天白银箱，定位球 45→47，弧线 56→58。

---

## ERROR CODE CANONICAL（登记 Owner＝MASTER_TABLES）

优先使用：

- `REFERENCE_PROCESS_LOSS`
- `TURN_COLLAPSE`
- `CONCEPT_DUPLICATION`（系统章同 `SYSTEM_CONCEPT_DUPLICATION`）
- `LOW_CHANGE_PADDING`
- `TEXTURE_TEMPLATE_REPEAT`（旧名 `REACTION_TEMPLATE_REPEAT` 视为同一问题）
- `NEGATIVE_PROMPT_COMPRESSION`
- `REFERENCE_CAUSAL_LOSS`
- `CAUSAL_GAP`
- `CAUSAL_LOSS`
- `ENGINE_LOSS` / `DRAMA_LOSS` / `RELATIONSHIP_LOSS` / `CARRY_OVER_LOSS` / `LOGISTICS_ONLY_SCENE` / `FUNCTIONAL_DIALOGUE_OVERLOAD`
- `SCENE_LEVEL_REFERENCE_ONLY` / `ANONYMOUS_CONTINUING_CAST`
- `INSTRUCTION_LEAK`
- `HISTORICAL_DATE_MISMATCH`
- `OUTCOME_GAP` / `CAUSAL_INSUFFICIENT` / `EVIDENCE_STAGNATION` / `DECISION_EVIDENCE_LOSS`
- `NARRATIVE_MAP_MISSING` / `REFERENCE_UNREAD` / `CAPACITY_GATE_HOLD`

旧码（`PROCESS_BEAT_UNDERFILL`、`SCENE_SPAN_COLLAPSE` 等）仍可在 Stage 4/5 出现，语义重叠时优先记上列规范名，不要再发明同义新码。

---

## 字数

See MASTER_TABLES A3／A44。  
EXPECTED NATURAL RANGE。NOT A MINIMUM TARGET。

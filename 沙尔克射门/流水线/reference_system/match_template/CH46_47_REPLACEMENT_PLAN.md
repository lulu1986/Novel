# CH46_47_REPLACEMENT_PLAN（第二轮 · 候选已核比分）

## 当前 46/47 是否废弃

**是。** 旧执行区不要交给 Claude。

## MATCH TEMPLATE CANDIDATE REVIEW

本书：YM-5。西班牙人青年队主场（Ch45 已公告，时间可改）。射手。禁止再抄 0-0→1-0。禁止 Goal→Miss。

### Candidate 1｜A Ch2–6 队内 A vs B

Reference Book：A  
Chapter Range：2–6  
Match：曼联 U18 队内  
HT：2-0　FT：3-1  
Sequence：2-0 → 对面头球 2-1 → 主角凌空帽子 3-1  
Main Character Goals：3  
Assists：0  
Function：弱队领先、被追一球、帽子扩大  
Role：射手  
Stage：训练赛，不是正式联赛  
Result：大胜 3-1，形状贴近已用 YM-2  
Verdict：**REJECT**（训练；帽子；3-1 刚用过）

### Candidate 2｜A Ch16–18 多特试训

Reference Book：A  
Chapter Range：16–18  
Match：九人训练，先丢再追  
HT：1-1　FT：至少 3-1 后换人签约（未必吹满场哨）  
Sequence：对面低射 0-1 → 主角推射 1-1 HT → 助攻近角 2-1 → 主角远射再进  
Goals：2　Assists：1  
Function：试训留下  
Stage：一线队签约。本书一线队仍未排  
Verdict：**REJECT**（训练＋签约；远射必进）

### Candidate 3｜A Ch10–14 曼联 U18 vs 利物浦 U18

Reference Book：A  
Chapter Range：10–14  
Match：青年队正式赛  
HT：0-1　FT：3-2  
Sequence：中柱不进 → 对面 0-1 → HT 0-1 → 替补第一脚中柱不进 → 主角凌空扳平 1-1 → 对面再超 1-2 → 主角助攻扳平 2-2 → 主角制胜 3-2  
Goals：2　Assists：1  
Key Peaks：中柱、扳平、再落后、助攻扳平、制胜  
Match Function：先丢、半场落后、两度扳平、本人打进制胜  
Role：射手核心（中间一球是助攻，允许，仍是同一场）  
Stage：U18 官方，可压成西班牙人青年主场强度  
Result：3-2 胜，与已用 2-2／3-1／1-0 都不重复  
Process：容量够一场 2–3 章  
Risks：老特拉福德、解约、种族对白、上帝扣球、半场吊射＋远射必进 **一律不迁**。制胜球必须仍是进球，射法可 Local Support。连续进球偏热（YM-1–4 已进 6 个，本场再 2）  
Verdict：**SELECT（待你点头）**

## PRIMARY MATCH TEMPLATE（已确认）

**A《国足开除》第10–14章，曼联U18 vs 利物浦U18**

执行区：`流水线/logs/指令_第46至48章_最终执行区.md`


Why：

- 终场胜，半场落后，轨迹完整  
- 林浩对位叶辰：扳平＋助攻再平＋制胜  
- 青年正式赛，不是德甲／欧冠  
- 另外两个候选是训练或签约  
- 中柱必须仍是不进；凌空必须仍是进

不选 C19／C37／A22／A35：已否决或已占用。

## 新比分

HT **0-1**  
FT **3-2**  
林浩 **2球1助**（制胜属于他）

主客：本书主场。对手无名青年队。无一线队看球（YM-4 已交）。

## 新章节数量

建议 **3 章**（5 个比分节点 + 两次中柱）。不要为了旧「46–47」砍掉 1-2 和 2-2。

若压成 2 章：上章踢到 1-1 或半场；下章必须覆盖再丢、再平、制胜，容量会挤。

## 新章节功能（确认后才写执行区）

- 章A：开场受压、中柱、丢球、半场 0-1  
- 章B：换人／调整后第一脚再中柱、凌空扳平、对面再超 1-2  
- 章C：助攻扳平 2-2、制胜 3-2、赛后短收（无升队）

Local Support：制胜不要半场吊；用林浩现有亨利／门前能做的射法。助攻对象用纳乔或边路队友，不写贾努扎伊。

## 下一步（等你一句「按这个写」）

1. MATCH-0 锁进 workflow  
2. MATCH_PROGRESSION_MAP 填 Target 对应  
3. MATCH → CHAPTER SPLIT  
4. 新 `指令_第46至?章_最终执行区.md`  
5. **仍不改正文**，直到执行区 Stage 4 你也点头

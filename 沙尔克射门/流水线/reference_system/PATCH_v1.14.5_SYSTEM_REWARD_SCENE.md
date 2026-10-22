# PATCH v1.14.5｜SYSTEM REWARD SCENE PRESERVATION

> **v1.15：** 不再平级外挂。由执行母表 Stage 5 SPECIAL SCENE 触发。本文件只溯源。

适用：MASTER v1.14.1 及后续。并入母表 A33、§7.15。

系统奖励场景不是属性表更新。参考里若有宝箱期待、揭晓停顿、球星身份、技能名对应、绑定画面、数值即时反应、当前足球用途，Final Execution 必须映射。只留卡名→数值→体感：`REFERENCE_REWARD_PROCESS_COLLAPSE`。

NO FREE PROSE ≠ 只写结果。参考已有的期待／认知／揭晓／绑定／解释／反应／当前价值＝可授权 Process。不得自造新任务、新评级、新箱、新系统对白、新奖励、新数值。

与 ANTI-LABEL 联动：禁止正文独段「特级。」「朴智星·满场。」「体力72→88。」「抗伤1→3。」这些是执行锁，不是完整句子。

## 揭晓节奏

宝箱／球星卡／特殊技能第一次获得：奖励出现 → 即时期待／注意 → 名称揭晓 → 对名称的即时反应 → 再进入效果、属性、绑定。允许很短。禁止压成「打开宝箱，获得XX卡，属性变成XX。」

Fail：`REWARD_REVEAL_COLLAPSE`、`REWARD_AS_STAT_UPDATE`

## 球星身份

名称含真实球星、参考有认人结构：认出名字；1–2 个与当前技能直接相关的足球印象；技能名为何落在此人。2–5 句。不要百科、出生年、履历、荣誉、国家队数据。不得只写「特级，朴智星·满场。」

Fail：`STAR_CARD_IDENTITY_MISSING`、`CARD_NAME_WITHOUT_MEANING`

## 绑定可视化

参考有闪回／幻灯／身体感觉：可一两帧典型跑动或动作，极短身体反馈。禁止新编对手、比分、年份、某场著名比赛、某次历史进球，除非上游已授权。

Fail：`CARD_BINDING_VISUALIZATION_MISSING`、`ABSTRACT_CARD_BINDING`

## 数值反应

属性变化 → 注意到幅度 → 极短理解。不要只报「体力从72变成88。」不要自行加无敌／怪物／世界级／顶级／再也不会累。

Fail：`ATTRIBUTE_CHANGE_FLATTENED`、`NUMERIC_UPDATE_WITHOUT_REACTION`

## 当前足球用途

只连已经存在的需求。1–2 句。禁止未来必成核心、一定进一线队、能踢完整赛季、再也不会受伤、教练一定重用。

Fail：`NEW_ABILITY_CONTEXT_MISSING`、`ATTRIBUTE_WITHOUT_FOOTBALL_USE`

## 默认顺序（Reference 没有的步骤不补）

奖励出现 → 期待 → 卡名揭晓 → 认出球星 → 特点与技能名对应 → 绑定画面 → 属性变化 → 即时数值反应 → 当前足球用途 → 体感收束

## QA

只剩卡名＋数字？揭晓被压掉？为什么是这个人？有无绑定感受？数值有无反应？有无当前用途？百科？未授权史实？标签漏进正文？删掉后是否只剩奖励到账？任一 YES → 退回。

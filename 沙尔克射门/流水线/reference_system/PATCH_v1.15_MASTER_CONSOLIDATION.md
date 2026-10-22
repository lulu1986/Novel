# PATCH v1.15｜MASTER CONSOLIDATION

已并入 `FOOTBALL_WEBNOVEL_EXECUTION_MASTER_v1.15.md`。本文件只记这次吸收。

v1.14.x 补丁（ANTI-LABEL、SYSTEM REWARD、NATURAL DIALOGUE、SCENE SPAN、DE-AI）规则内容保留，**不再单独决定优先级**。正文生成固定九段。新文风问题改 Stage 内规则，不为普通文风再开独立 Patch。上游 MATCH-0／出执行区仍走 `MASTER_TABLES`。

PROSE DE-AI／REDUNDANCY TRIM（SHOW ONCE、审计锁不进正文、对白后不翻译）已写入执行母表 **Stage 8／9**，不另立平级补丁。

SENTENCE SPAN v1.15.1（普通句 15–35 字、三短句必须并）已写入 **Stage 7**，不另立平级补丁。  
HUMAN NOISE v1.15.3（已授权人可评已发生事件，人物猜测 ≠ 旁白事实）已写入 **Stage 4**，不另立平级补丁。  
AUDIT SCHEMA v1.15.4（保结构不降粒度）已写入 **PART A**，不另立平级补丁。  
REACTION GAP v1.15.5（完整链跟参考密度）已写入 **Stage 6.5**，不另立平级补丁。

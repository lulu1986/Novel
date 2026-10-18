# HISTORICAL_MATCH_AUDIT

| Match | 主模板 | 参考方法 | Result | Sequence | HT | Goal order | 主角功能 | 进球改偏？ | 拼场？ | 结论 |
|---|---|---|---|---|---|---|---|---|---|---|
| T-VAL | 无整场 | Local | n/a 考核 | 1-0→1-1 | — | 萨尔瓦补 | 门柱 | 否 | 否 | **KEEP** 试训，不升级模板 |
| T-ESP | 无整场 | Local 亨利兑现 | 留下 | 两球 | — | 林浩两球 | 射手 | 否 | 否 | **KEEP** 试训 |
| YM-1 | 未在账本锁整场 A | 局部＋赛后 A16 发卡 | 2-2 成立 | 先丢、扳平、再丢、再平 | 待核 | 林浩进＋助攻 | 射手＋一助 | 否 | 可能多场拼 | **PATCH** 补整场模板审计，不改正文比分 |
| YM-2 | A22 逆转层次 | A22＋A25 任意球 | 3-1 赢 | 0-1→3-1 先丢后追 | 0-1 一致于逆转 | 林浩三球 | 射手 | 否 | 两段 A 同一逆转场 | **PATCH** 确认 A22 全文比分是否 3-1；暂不改命运 |
| YM-3 | A35 前点＋C23 冻结 | Multi-Scene | 1-0 赢 | 0-0→1-0 | 0-0 | 林浩前点 | 射手 | 否 | **是** A+C | **PATCH** 标碎片风险；命运和 1-0 锁定，不 REBUILD 除非用户要换整场 |
| YM-4 | 无 | Local Action（上场自己的停给／拉回） | 1-0 | 0-0→1-0 | 0-0 | 林浩近角 | 射手 | 否（没拿进球改偏） | 无整场参考 | **REBUILD** 缺 Primary Match Template。连续性：必须保留有人看、1-0、林浩进球、看完就走、仍青年队 |
| YM-5 计划 | C19＋C37 | 两场拼接 | 计划 1-0 | 把 C19 的 2-0 改 0-0、把头球改高出、C37 2-1 改 1-0 纳乔打进 | HALFTIME 改了 | 主角改成助攻 | **传球** | **是** | **是** | **REBUILD** `MATCH_RESULT_OVERRIDE_FAIL` `PROTAGONIST_ROLE_MISMATCH` `MATCH_TEMPLATE_FRAGMENTATION_FAIL` `HALFTIME_STATE_MISMATCH` |

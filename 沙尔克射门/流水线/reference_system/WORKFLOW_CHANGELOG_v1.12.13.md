# WORKFLOW_CHANGELOG_v1.12.13

v1.12.12 文件与日志不改。本文件只记 v1.12.13。

## v1.12.13｜删除功能容量审计｜2026-10-13

问题来源：

第31–32章把国内解说、纪录、Siu、热泪等整块标 PURE DELETE 后，虽另有场边／看台替换意图，但标签把「事实非法」和「功能可删」焊死。结果：事实链／Span 完整，进球后／死球后阅读重量仍塌。v1.12.12 已分 CAPACITY-BEARING；本补丁把 PURE DELETE 门槛抬高，并强制八类内容做 FACT／FUNCTION 拆分。

新增：

- DELETE 两层审计（FACT LEGALITY ＋ FUNCTION／CAPACITY）  
- PURE DELETE 九条门槛；默认 DELETE FACT／KEEP FUNCTION  
- 八类强制拆分（解说／纪录／球迷／评价／战术／庆祝／换人／后续推进）  
- Capacity LOW／MEDIUM／HIGH；HIGH 删后默认替换  
- 替换必须带功能标签；ENDGAME PROCESS；DELETE FUNCTION AUDIT 闸门  
- 31／32 回测钉死

文件：`PATCH_DELETE_FUNCTION_CAPACITY_AUDIT.md`；`MASTER_REFERENCE_WORKFLOW_v1.12.13.md`。不覆盖 v1.12.12。

已回写：`流水线/logs/指令_第31至33章_逐段.md`。

# 研究库导入报告

- jsonl 行：283
- 章节行：8666
- 数据库：`02_SCENE_DATABASE/data/research_scenes.sqlite`
- 演示库未写入：`02_SCENE_DATABASE/data/scenes.sqlite`

## 原文访问

- R01: exists=1 readable=1 readable-utf-8
- R02: exists=1 readable=1 readable-utf-8
- R03: exists=1 readable=1 readable-utf-8
- R04: exists=1 readable=1 readable-utf-8
- R05: exists=1 readable=1 readable-utf-8
- R06: exists=1 readable=1 readable-utf-8
- R07: exists=1 readable=1 readable-utf-8

## 解析与结构

- chapter map is utf-8 with BOM; reader strips it
- jsonl、章节外键、重复场景号、八步链、R04-S013 均通过。

## 证据判定


## 检索

- foreign_key_check rows: 0
- non-research rows in research db: 0
- R04-S013 retrieval: hit
- verified 30; prior_or_unverified 253; missing_source 0
- status PRIOR_NOTES=253, VERIFIED=30
- research ids inside demo db: 0

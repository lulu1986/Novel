# reference_map 使用说明

## 口令里的三本书

| 代号 | 书名 | 主用途 |
|------|------|--------|
| A | 足球：国足开除，转身捧起欧洲杯 | 比赛动作与比赛节奏 |
| B | 开局点满球王属性，梅西惊呆了 | 场外扩展、第三方、正式赛前后 |
| C | 满级传球的我，梅西C罗馋哭了 | **全书阶段节奏骨架** |

**注意：** `参考模块数据库/chapters_craft/` 里 **B文件夹=满级传球（口令C）**，**C文件夹=点满球王（口令B）**。

## 文件

| 文件 | 作用 |
|------|------|
| `C_rhythm_map.md` | C书1—100阶段节奏；写章前先查 |
| `A_scene_map.jsonl` | A每章类型、功能、行号、模块 |
| `B_scene_map.jsonl` | B（点满球王） |
| `C_scene_map.jsonl` | C（满级传球） |
| `ABC_offfield_scene_map.jsonl` | 三本书场外块检索（按 tag / function） |
| `book_chapter_reference_plan.md` | 本书第12章起建议读哪几章原文 |

## 生成逐段指令流程

1. 读 `planning/book_function_roadmap.md` + 上一章正文末拍  
2. 查 `C_rhythm_map.md` → 本章节奏功能  
3. 查 `book_chapter_reference_plan.md` → 定 A/B/C 第几章  
4. 打开对应 `*_scene_map.jsonl` 与 `chapters_craft/*/Chxxx.json`  
5. 读参考 txt 原文（`start_line`）→ 两区逐段指令（原流程）

重建地图：`py -3 reference_map/_build_abc_maps.py`

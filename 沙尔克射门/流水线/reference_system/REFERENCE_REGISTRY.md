# REFERENCE_REGISTRY｜唯一参考书登记表

版本：v1.13.0
地位：**全仓库唯一的参考书范围、代号、用途、检索义务来源。** MASTER、`.cursor/rules/*.mdc`、`reference_map/README.md`、`参考模块数据库/章级精读入库说明.md` 凡与本表不一致，以本表为准。
本表只登记**仓库里真实存在的事实**，不替任何一方统一字母。字母冲突见 §3，需人工拍板。

---

## 1. 登记表

`REF_KEY` 是唯一身份。字母只是别名，且必须带命名空间（见 §2）。

| REF_KEY | 书名 | 原文文件（`参考文章/`） | WF 代号 | DB 代号 | 章数 |
|---|---|---|---|---|---|
| REF-GUOZU | 足球：国足开除，转身捧起欧洲杯 | `足球：国足开除，转身捧起欧洲杯.txt` | A | A | 流程索引到 200；全文 1263 章 |
| REF-DIANMAN | 开局点满球王属性，梅西惊呆了 | `开局点满球王属性，梅西惊呆了.txt` | B | C | 流程索引到 200 |
| REF-MANJI | 满级传球的我，梅西C罗馋哭了 | `满级传球的我，梅西C罗馋哭了.txt` | C | B | 流程索引到 200；全文 495 个章标题，编号到 505，缺 256–265 |
| REF-BIJIN | 足球：我能看到每场必进球路线！ | `足球：我能看到每场必进球路线！.txt` | （无） | D | 流程索引到 200 |
| REF-QIUMANG | 足球球盲太子开局梭哈长传 | `足球球盲太子开局梭哈长传.txt` | E | E | 83（全书） |
| REF-ADLN | 国青让我滚，我觉醒阿德里亚诺 | `国青让我滚，我觉醒阿德里亚诺.txt` | （无） | F | 流程索引到 200 |
| REF-TIANCAI | 天才中场，我入西班牙带飞世界杯 | `天才中场，我入西班牙带飞世界杯.txt` | D | G | 流程索引到 200 |

另有 `参考文章/上传gpt.txt`：不是参考书，不入 Registry。

`足球网文精读Map/` 把国足开除和满级传球按自然段切开了。叙事功能只填了国足开除第2–4章。没有填功能的段不能当写作骨架。`足球网文写作研究/` 是审查笔记，不覆盖大纲、成长表和现行执行区。这两处都不进每章必读。

## 2. 命名空间规则（防「同一字母两本书」）

- **WF 命名空间**：`MASTER_REFERENCE_WORKFLOW`、`reference_map/`（`A/B/C_scene_map.jsonl`、`C_rhythm_map.md`）、各章 `chapter_XXX_workflow.md`、现行 `指令_*_最终执行区.md`。这些文件里**裸字母默认＝WF**。
- **DB 命名空间**：`参考模块数据库/`（`精读_A…G`、`chapters_craft/A…G/`、`chapter_index.csv`、`章级精读入库说明.md`、`速查_*`、模块条目如 `M01-CH-A012`）。这些文件里**裸字母默认＝DB**。
- **跨命名空间引用**（例如在 `chapter_XXX_workflow.md` 里写模块库条目，或在模块库里写 WF 场景）：必须写 `WF-C` 或 `DB-B`，或直接写 `REF_KEY`。
- **新写的 Stage 1 REF 块**：Source Book 一栏同时写 `REF_KEY` 与 WF 字母，例如 `REF-MANJI（WF-C）`。
- 已写成的历史章节工作流中的裸字母，按其所在目录的默认命名空间解释，不追溯改写。

## 3. 字母冲突（已核实，未统一）

| 字母 | WF 指 | DB 指 | 结果 |
|---|---|---|---|
| B | 点满球王（REF-DIANMAN） | 满级传球（REF-MANJI） | **同字母两本书** |
| C | 满级传球（REF-MANJI） | 点满球王（REF-DIANMAN） | **同字母两本书** |
| D | 天才中场（REF-TIANCAI） | 必进球路线（REF-BIJIN） | **同字母两本书** |
| G | （无） | 天才中场（REF-TIANCAI） | 同一本书不同字母 |
| F | （无） | 阿德里亚诺（REF-ADLN） | 仅 DB 有 |
| A / E | 同一本书 | 同一本书 | 一致 |

事实依据：`reference_map/README.md` 注明「`chapters_craft/` 里 B 文件夹＝满级传球（口令C），C 文件夹＝点满球王（口令B）」；`MASTER_REFERENCE_WORKFLOW` §3.5／3.6 写 D＝天才中场、E＝球盲太子；`章级精读入库说明.md` 写 D＝必进球路线、G＝天才中场。

处理：**不改任何一方字母。** 用 REF_KEY 和命名空间桥接。是否改字母体系，需人工拍板（见 `MASTER_TABLES_v1.13.0.md` §9）。

## 4. 用途、入库、检索义务

三个概念必须分开：

- **入库义务**：这本书是否已被逐章扫描、建好索引、可检索。
- **检索义务**：每章写前是否必须去它的索引里找候选。
- **回取原文义务**：只对 Stage 1 最终选中的 REF 块，回到原文 txt 按段落范围精读。

**「七本已全部入库」≠「每章重新读七本原文」。** 每章先查 Scene Map／模块库，只对选中的 REF 回取原文。v1.17 起，入选的连续段必须读原文并记下段落编号。`足球网文精读Map` 的 jsonl 提供编号；叙事功能字段是「无」的，不能当成已经精读。章标签不是 Narrative Map。一条因果对得上的连续场景即可，不要求每类凑满三个候选。

| REF_KEY | 主用途（WF 口径） | 已入库的索引 | 每章必检索 | 调用方式 |
|---|---|---|---|---|
| REF-MANJI | 全书阶段节奏骨架；场外主参考 | WF：`C_scene_map.jsonl`（1–100 章）、`maps/C_CHAPTER_INDEX_101_150.md`、`reference_map/C_scene_map_101_150.jsonl`（101–150 章解）、`maps/C_CHAPTER_INDEX_151_200.md`、`reference_map/C_scene_map_151_200.jsonl`（151–200 章解）。另有 `C_rhythm_map.md`、`maps/C_RHYTHM_MAP_01_50.md`、`maps/C_DEEP_SCENE_LIBRARY_01_50.md`。DB：`chapters_craft/B/`、`精读_B_满级传球.md` | **是**（每章先查 Rhythm Map） | 节奏必查；场景按需。章解已到第200章 |
| REF-GUOZU | 比赛主体主参考；A 中优秀场外也可入候选 | WF：`A_scene_map.jsonl`（1–100 章）、`maps/A_CHAPTER_INDEX_101_150.md`、`reference_map/A_scene_map_101_150.jsonl`（101–150 章解）、`maps/A_CHAPTER_INDEX_151_200.md`、`reference_map/A_scene_map_151_200.jsonl`（151–200 章解）。DB：`chapters_craft/A/`、`精读_A_国足开除欧洲杯.md` | **比赛章：是**；场外章：按需 | 比赛动作过程主参考。章解已到第200章 |
| REF-DIANMAN | 场外功能扩展：队友、第三方、管理层、媒体、外部反馈 | WF：`B_scene_map.jsonl`（1–100 章）、`maps/B_CHAPTER_INDEX_101_150.md`、`reference_map/B_scene_map_101_150.jsonl`（101–150 章解）、`maps/B_CHAPTER_INDEX_151_200.md`、`reference_map/B_scene_map_151_200.jsonl`（151–200 章解）、`maps/B_DEEP_SCENE_LIBRARY_01_50.md`。DB：`chapters_craft/C/`、`精读_C_点满球王.md` | 否 | 替换库。章解已到第200章 |
| REF-TIANCAI | 青训报到、队内对抗、名单竞争、教练内部评价；比赛动作辅助 | WF：`maps/D_SCENE_BLOCK_MAP_01_50.md`、`D_DEEP_SCENE_LIBRARY_01_50.md`、`D_CHAPTER_INDEX_01_50.md`（第 1–50 章细场景）。章地图：`maps/D_CHAPTER_INDEX_51_100.md`、`reference_map/D_scene_map_51_100.jsonl`（第 51–100 章）；`maps/D_CHAPTER_INDEX_101_150.md`、`reference_map/D_scene_map_101_150.jsonl`（第 101–150 章解）；`maps/D_CHAPTER_INDEX_151_200.md`、`reference_map/D_scene_map_151_200.jsonl`（第 151–200 章解）。DB：`chapters_craft/G/`（200 章）、`精读_G_天才中场.md` | 否 | 替换库。C 管场外顺序，A 管比赛过程。排章时打开本表，用一场换掉 C 的场外或 A 的比赛。不负责全书节奏。章解已到第200章 |
| REF-QIUMANG | 更衣室压力、边缘人位置、自律生活、教练实验、媒体球迷赛后 | WF：`maps/E_SCENE_BLOCK_MAP_01_50.md`、`E_DEEP_SCENE_LIBRARY_01_50.md`、`E_CHAPTER_INDEX_01_50.md`（第 1–50 章细场景）。章地图：`maps/E_CHAPTER_INDEX_51_83.md`、`reference_map/E_scene_map_51_83.jsonl`（第 51–83 章）。全书只有 83 章。`maps/E_CHAPTER_INDEX_84_200.md` 只说明没有第84–200章。DB：`chapters_craft/E/`（83 章）、`精读_E_球盲太子.md` | 否 | 替换库。用法同 D。女主、花边、原书技能名标了不抽。不能补到第200章 |
| REF-BIJIN | 漏洞框改射门线、偏科射手、系统不骗人但你完不成 | DB：`chapters_craft/D/`、`精读_D_必进球路线.md`。WF：**无** Scene Map | 否 | 仅缺口调用，经模块库检索 |
| REF-ADLN | 国青除名、试训改口、左脚重炮、不庆祝 | DB：`chapters_craft/F/`、`精读_F_阿德里亚诺.md`。WF：**无** Scene Map | 否 | 仅缺口调用，经模块库检索 |

补充：

- **模块库**（`参考模块数据库/`，M01–M19、速查表、`速查_本书已用章.csv`、GROW／TMK／BRO 等）覆盖 DB A–G 七本。**每章写前必查模块库的已用章／次数／上限**，这是本书硬规则，不属于「读某本参考原文」。
- 各书硬禁以 `章级精读入库说明.md` 的「B/C/D/E/F/G 硬禁」段为准，Stage 1 EXCLUDE 与 Stage 2 DELETE 引用时须写明出处。
- 第 51 章以后，D 的细场景只到第50章，第51–200章是章解，不是逐场拆块。E 全书83章，没有第84章以后。需要候选时先查章解，再对选中的章回取原文。

## 5. 用途口径差异（已记录，不是冲突）

- `精读_B`（DB-B＝满级传球）在模块库里的地位标为「只借误点」，因为它的硬禁是传球屠榜、助攻帽、油炸丸子当身份。
- 同一本书在 WF 里是「全书节奏骨架」。两个口径管的是不同层：WF 管阶段节奏，模块库管具体写法的借用边界。使用时两边都要遵守。

## 6. 变更规则

增删参考书、改字母、改用途，只能改本表，并在 `WORKFLOW_CHANGELOG_*` 记一笔。AI 不得凭对字母的猜测在其他文件里"顺手统一"。

# 场景卡脚本说明

研究库的现行数据是 `SCENE_DATABASE.jsonl`。不要重跑下面的历史脚本。重跑 `build_scene_cards.py` 会用早期卡片覆盖后来的补丁。

统一入口：

```text
02_SCENE_DATABASE/import_research.py
```

它只读取已经写好的 jsonl 和 `CHAPTER_MAP.csv`，重建 `02_SCENE_DATABASE/data/research_scenes.sqlite`。它不写入演示库 `data/scenes.sqlite`。

项目根目录默认是本文件向上两级。需要改位置时设置环境变量 `NOVEL_PROJECT_ROOT`。脚本里不再写个人电脑上的绝对路径。

## 历史脚本

这些文件保留，是当时的写入记录。直接运行会退出，避免覆盖 jsonl。

| 顺序 | 脚本 | 当时写入的范围 |
|---|---|---|
| 0 | `build_scene_cards.py` | 最早一批卡片。不可单独重跑 |
| 1 | `patch_scenes.py` 至 `patch_scenes_11.py` | 后续逐段替换 |
| 2 | `patch_scenes_12.py` | 冰封、暴雪第 111—120 章。只被 `patch_scenes_12b.py` 导入 |
| 3 | `patch_scenes_12b.py` | 六本第 111—120 章，并拒绝覆盖已有章节号 |
| 4 | `patch_scenes_13a.py` | 冰封、暴雪第 121—130 章 |
| 5 | `patch_scenes_13b.py` | 解析、房车第 121—130 章 |
| 6 | `patch_scenes_13c.py` | 18楼、移动城市第 121—130 章 |
| 7 | `patch_scenes_14a.py` | 冰封、暴雪第 131—140 章 |
| 8 | `patch_scenes_14b.py` | 18楼、移动城市第 131—140 章 |

`build_chapter_map.py` 仍可运行。它重建章节索引和书目登记，不改场景卡。章节识别只认行首「第N章」。

第 131—140 章里，解析和房车还没有入卡。第 141 章起没有入卡。这不是导入程序的缺口，是阅读还没做完。当前任务已停止继续阅读。

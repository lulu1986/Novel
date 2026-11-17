# 场景库原型

正式规则在 `00_PROJECT_CONTROL/SCENE_DATABASE_SPEC_v1.0.md`。

本机 `py` 若指向 Anaconda，其 `sqlite3` 可能无法加载。已用 Python 3.11 跑通自检：

```text
& "$env:LOCALAPPDATA\Programs\Python\Python311\python.exe" scene_db.py self-test
& "$env:LOCALAPPDATA\Programs\Python\Python311\python.exe" scene_db.py search --function 获得资源
& "$env:LOCALAPPDATA\Programs\Python\Python311\python.exe" scene_db.py search --location 医院 --function 获得资源
```

`data/scenes.sqlite` 只放演示记录，由 `scene_db.py` 生成。四条场面的状态是 DEMO，不能写进正式章节。

研究卡在 `data/research_scenes.sqlite`。重建命令：

```text
& "$env:LOCALAPPDATA\Programs\Python\Python311\python.exe" import_research.py
```

R07 已列入导入。同一章可以有多条场景。VERIFIED 只来自 `09_WORKFLOW_TESTS/evidence_verdicts.json`，而且必须带原文路径和行号。`verification` 写成 reread 不会自动变成 VERIFIED。

本机 Anaconda 的 `py -3` 可能无法加载 sqlite3。上面这条使用自带 sqlite 的 Python 3.11。项目路径由脚本文件位置决定，不写死盘符。

# 场景库

研究库的唯一文件是 `02_REFERENCE_LIBRARY/research_scenes.sqlite`。`import_research.py` 不加 `--rebuild` 不会覆盖它。

`scene_db.py` 只碰演示库 `data/scenes.sqlite`。那是 DEMO，不能写入正式章节。

旧规格 `00_PROJECT_CONTROL/SCENE_DATABASE_SPEC_v1.0.md` 已随旧流程停用。

本机 `py` 若指向 Anaconda，其 `sqlite3` 可能无法加载。已用 Python 3.11 跑通自检：

```text
& "$env:LOCALAPPDATA\Programs\Python\Python311\python.exe" scene_db.py self-test
& "$env:LOCALAPPDATA\Programs\Python\Python311\python.exe" scene_db.py search --function 获得资源
& "$env:LOCALAPPDATA\Programs\Python\Python311\python.exe" scene_db.py search --location 医院 --function 获得资源
```

`data/scenes.sqlite` 只放演示记录，由 `scene_db.py` 生成。四条场面的状态是 DEMO，不能写进正式章节。

不要再从 `data/research_scenes.sqlite` 读取。那份重复文件已经归档。重建必须显式加上 `--rebuild`，并且写到资料馆那份唯一研究库。

R07 已列入导入。同一章可以有多条场景。VERIFIED 只来自 `09_WORKFLOW_TESTS/evidence_verdicts.json`，而且必须带原文路径和行号。`verification` 写成 reread 不会自动变成 VERIFIED。

本机 Anaconda 的 `py -3` 可能无法加载 sqlite3。上面这条使用自带 sqlite 的 Python 3.11。项目路径由脚本文件位置决定，不写死盘符。

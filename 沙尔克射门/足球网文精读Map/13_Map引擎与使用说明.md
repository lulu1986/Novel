# Map 引擎与使用说明

脚本：`足球网文精读Map/map_engine.py`

```
py -3 足球网文精读Map/map_engine.py
```

它读取同目录的 `A_paragraphs.jsonl`、`B_paragraphs.jsonl` 和 `chapter_index.json`，按文件里写死的行号取出连续段，写出 `_engine_test.json`。

行号来自已经打开过的原文，不是编的。段落 ID、段数、汉字数以脚本打印为准。

它现在不会在全书里按「叙事功能」自动排序。原因是除 A 第2–4章的人工表以外，JSONL 的功能字段都是「无」。把关键词搜到的章当成功能匹配，会误用。

五个测试见 `14_五组真实场景验证.md`。

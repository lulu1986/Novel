# review_batch Ch40–59

- 轮0 禁词机扫 exit=0（0=通过）
- 轮5 主题复读 exit=0
  - 见 `参考模块数据库/logs/theme_repeat_latest.md`

人工轮次（须按口令改正文）：
- 轮1 `流水线/审查_轮1_结构设定.txt`
- 轮2 `流水线/审查_轮2_AI对白.txt`
- 轮3 `流水线/审查_轮3_人物暧昧.txt`
- 轮4 `流水线/审查_轮4_参考对照.txt`
- 全部改完后再跑：`py -3 流水线/review_batch.py --from-ch N --to-ch M --rounds 0`
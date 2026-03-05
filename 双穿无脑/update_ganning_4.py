import re

with open("正文41-60章.txt", "r", encoding="utf-8-sig") as f:
    text = f.read()

target = """“好！既然大哥要去，那刀山火海，兄弟陪你闯了！”甘宁猛地一拍胸脯，“我这就去召集兄弟们，把咱们的锦帆船开出来！”

      “不急。”吴凡摆了摆手，“这次咱们不打头阵，咱们去后勤。”"""

replacement = """“好！既然大哥要去，那刀山火海，兄弟陪你闯了！”甘宁猛地一拍胸脯，“我这就去周大都督那儿告假，什么狗屁先锋老子不当了，我就跟在大哥身边护卫！”

      “不急。”吴凡摆了摆手，深知他要是留在前线必定建功立业，“你不用去前线冲锋陷阵，这次咱们不打头阵，咱们一起去后勤。”"""

text = text.replace(target, replacement)

# Add one more replace to be sure since line breaks could be messed up
target_2 = """“好！既然大哥要去，那刀山火海，兄弟陪你闯了！”甘宁猛地一拍胸脯，“我这就去召集兄弟们，把咱们的锦帆船开出来！”\n\n      “不急。”吴凡摆了摆手，“这次咱们不打头阵，咱们去后勤。”"""
text = text.replace(target_2, replacement)

# Let's just use re just in case of different spaces
pattern = re.compile(r'“好！既然大哥要去，那刀山火海，兄弟陪你闯了！”甘宁猛地一拍胸脯，“我这就去召集兄弟们，把咱们的锦帆船开出来！”\s*“不急。”吴凡摆了摆手，“这次咱们不打头阵，咱们去后勤。”', re.DOTALL)
text = pattern.sub(replacement, text)


with open("正文41-60章.txt", "w", encoding="utf-8-sig") as f:
    f.write(text)

print("Update to Ch 41-60 completed.")

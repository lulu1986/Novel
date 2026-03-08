import os
BASE = r"c:\Users\xiaol\Desktop\小说\双穿无脑"

# fix plan Ch448 - zhang ren is wu fan's man, not liu bei's
PLAN = os.path.join(BASE, "\u7ae0\u8282\u89c4\u5212.txt")
p = open(PLAN, encoding="utf-8").read()
old = (
    "\u7b2c448\u7ae0  \u5c01\u5c06\u5217\u4faf              "
    "\u2014\u2014\u26a1\u5927\u5bb4\u4e4b\u540e"
    "\xb7\u5218\u5907\u6b63\u5f0f\u5c01\u8d4f\uff1a"
    "\u5e9e\u7edf\xb7\u5173\u7fbd\xb7\u8d75\u4e91\u5404\u664b\u5217\u4faf"
    "\xb7\u7518\u5b81\xb7\u9b4f\u5ef6\u4ee5\u5434\u51e1\u9e3e\u4e0b\u8eab\u4efd\u53d7\u5c01"
    "\xb7\u5434\u51e1\u53e6\u8868\uff1a\u5f20\u4efb\u4e3a\u5176\u79c1\u5c5e\u5927\u5c06"
    "\xb7\u8bf7\u5218\u5907\u8d50\"\u8700\u4e2d\u90fd\u62a4\"\u540d\u53f7"
    "\xb7\u5f20\u4efb\u6c38\u9547\u8700\u9053\xb7\u5218\u5907\u5141"
    "\xb7\u5434\u51e1\u62d2\u5c01\xb7\"\u81e3\u53ea\u505a\u751f\u610f\""
)
# check if the fixed version is already there or need to fix from orig
old_orig = (
    "\u7b2c448\u7ae0  \u5c01\u5c06\u5217\u4faf              "
    "\u2014\u2014\u26a1\u5927\u5bb4\u4e4b\u540e"
    "\xb7\u5218\u5907\u6b63\u5f0f\u5c01\u8d4f\uff1a"
    "\u5e9e\u7edf\xb7\u5173\u7fbd\xb7\u7518\u5b81\xb7\u8d75\u4e91\xb7\u9b4f\u5ef6\xb7\u5f20\u4efb\u5404\u664b\u5217\u4faf"
    "\xb7\u5f20\u4efb\u5c01\"\u5f81\u897f\u5c06\u519b\xb7\u8700\u4e2d\u90fd\u62a4\"\xb7\u6c38\u9547\u8700\u9053"
    "\xb7\u5434\u51e1\u62d2\u5c01\xb7\"\u81e3\u53ea\u505a\u751f\u610f\""
)
new = (
    "\u7b2c448\u7ae0  \u5c01\u5c06\u5217\u4faf              "
    "\u2014\u2014\u26a1\u5927\u5bb4\u4e4b\u540e"
    "\xb7\u5218\u5907\u6b63\u5f0f\u5c01\u8d4f\uff1a"
    "\u5e9e\u7edf\xb7\u5173\u7fbd\xb7\u8d75\u4e91\u5404\u664b\u5217\u4faf"
    "\xb7\u7518\u5b81\xb7\u9b4f\u5ef6\u4ee5\u5434\u51e1\u9e3e\u4e0b\u8eab\u4efd\u53d7\u5c01"
    "\xb7\u5434\u51e1\u53e6\u8868\uff1a\u5f20\u4efb\u4e3a\u5176\u79c1\u5c5e\u5927\u5c06"
    "\xb7\u8bf7\u5218\u5907\u8d50\"\u8700\u4e2d\u90fd\u62a4\"\u540d\u53f7"
    "\xb7\u5f20\u4efb\u6c38\u9547\u8700\u9053\xb7\u5218\u5907\u5141"
    "\xb7\u5434\u51e1\u62d2\u5c01\xb7\"\u81e3\u53ea\u505a\u751f\u610f\""
)

if old in p:
    print("plan: already fixed version found, no change needed")
elif old_orig in p:
    open(PLAN, "w", encoding="utf-8").write(p.replace(old_orig, new, 1))
    print("plan ok: Ch448 fixed")
else:
    # find actual line
    idx = p.find("\u7b2c448\u7ae0")
    end = p.find("\n", idx)
    print("plan actual:", repr(p[idx:end]))

# fix bible: 绝对效忠 -> 绝对效忠吴凡（非刘备系将领）
BIBLE = os.path.join(BASE, "\u5c0f\u8bf4\u5723\u7ecf.txt")
b = open(BIBLE, encoding="utf-8").read()
old_b = "\u5fe0\u4e8e\u4e3b\u516c\u2192\u8ba4\u53ef\u5927\u624d\u2192\u7edd\u5bf9\u6548\u5fe0"
# check variants
if old_b + "\u5434\u51e1" in b:
    print("bible: already fixed")
elif old_b in b:
    new_b = old_b + "\u5434\u51e1\uff08\u975e\u5218\u5907\u7cfb\u5c06\u9886\xb7\u5434\u51e1\u79c1\u5c5e\uff09"
    open(BIBLE, "w", encoding="utf-8").write(b.replace(old_b, new_b, 1))
    print("bible ok")
else:
    idx = b.find("\u6027\u683c\uff1a")
    idx2 = b.find("\n", idx)
    print("bible actual:", repr(b[idx:idx2]))

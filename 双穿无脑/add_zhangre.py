import os

BASE = r"c:\Users\xiaol\Desktop\小说\双穿无脑"

# ── 小说圣经 ──────────────────────────────────────────────────────
BIBLE_PATH = os.path.join(BASE, "\u5c0f\u8bf4\u5723\u7ecf.txt")
bible = open(BIBLE_PATH, encoding="utf-8").read()

# anchor = end of Pang Tong entry
ANCHOR = (
    "\u7ed3\u5c40\uff1a\u5c01\u864e\u5a01\u5c06\u519b\uff0c\u6d3b\u523063\u5c81\uff0c"
    "\u53f2\u79f0\u201c\u843d\u51e4\u5761\u65e0\u4e00\u5c06\u6821\u6218\u6b7b\u4e8e\u6b64\u201d\u3002"
)

ZR = (
    "\n\n---\n\n"
    "\u300a\u5f20\u4efb\uff08\u7b2c\u4e09\u5377\u767b\u573a\xb7\u6536\u670d\u540e\u8d2f\u7a7f\u5168\u4e66\u519b\u4e8b\u7ebf\uff09\u300b\n"
    "\u51fa\u573a\u7ae0\u8282\uff1a\u7b2c152\u7ae0\uff08\u843d\u51e4\u5761\u8bbe\u4f0f\xb7\u654c\u5bf9\uff09\uff0c"
    "\u7b2c154\u7ae0\uff08\u9669\u9053\u53cd\u7b97\xb7\u5434\u51e1\u53d7\u56f0\uff09\uff0c"
    "\u7b2c155\u7ae0\uff08\u7518\u5b81\u6218\u5f20\u4efb\xb7\u5e73\u624b\uff09\uff0c\u7b2c156\u7ae0\uff08\u6298\u670d\u5f52\u987a\uff09\n"
    "\u8eab\u4efd\uff1a\u76ca\u5dde\u540d\u5c06\uff0c\u843d\u51e4\u5761\u5b88\u5c06\uff0c\u5218\u748b\u9e3e\u4e0b\u7b2c\u4e00\u540d\u5c06\n"
    "\u6027\u683c\uff1a\u521a\u70c8\u5fe0\u4e49\uff0c\u6781\u5ea6\u52a1\u5b9e\uff0c\u519b\u4e8b\u76f4\u89c9\u9876\u5c16\u3002"
    "\u7edd\u4e0d\u8f7b\u6613\u5f00\u53e3\uff0c\u8bdd\u5c11\u4f46\u6bcf\u53e5\u6709\u5206\u91cf\u3002\n"
    "  \u6027\u683c\u6838\u5fc3\uff1a\u5fe0\u4e8e\u4e3b\u516c\u2192\u8ba4\u53ef\u771f\u6b63\u80fd\u6539\u5199\u683c\u5c40\u7684\u5927\u624d"
    "\u2192\u5207\u6362\u7edd\u5bf9\u6548\u5fe0\uff0c\u4e0d\u53ef\u52a8\u6447\u3002\n"
    "  \u88ab\u6298\u670d\u539f\u56e0\uff1a\u4e0d\u662f\u8f93\u4e8e\u6b66\u529b\uff0c\u800c\u662f\u5434\u51e1\u4ee5"
    "\u201c\u6253\u7834\u65f6\u4ee3\u683c\u5c40\u7684\u6c14\u9b44\u201d\u8ba9\u4ed6\u770b\u5230\u4e86\u8d85\u8d8a\u5218\u748b\u7684\u5929\u4e0b\u89c6\u91ce\u3002\n"
    "\u4e13\u957f\uff1a\u5c71\u5730\u6218\xb7\u9669\u9053\u4f5c\u6218\xb7\u6b65\u9a91\u534f\u540c\xb7\u60c5\u62a5\u4fb5\u5bdf\xb7\u53cd\u4fb5\u5bdf\xb7\u91cd\u9a91\u8bad\u7ec3\n"
    "\u72ec\u7279\u4ef7\u503c\uff1a\n"
    "  \xb7 \u7518\u5b81=\u6c34\u6218+\u9a91\u5175\u51b2\u950b\uff1b\u9b4f\u5ef6=\u91cd\u9a91+\u6267\u884c\u529b\uff1b"
    "\u5173\u7fbd=\u6b63\u9762\u5927\u519b\u6307\u6325\uff1b\u8d75\u4e91=\u673a\u52a8\u7a81\u51fb\n"
    "  \xb7 \u5f20\u4efb=\u5730\u5f62\u76f4\u89c9+\u6218\u672f\u9884\u5224+\u5c71\u5730\u5947\u88ad\u3002"
    "\u5168\u4e66\u552f\u4e00\u771f\u6b63\u61c2\u8700\u9053\u3001\u79e6\u5cad\u9669\u5730\u7684\u5c06\u9886\u3002\n"
    "  \xb7 \u4e0e\u9b4f\u5ef6\u662f\u6700\u4f73\u642d\u6863\uff1a\u5f20\u4efb\u627e\u8def\u52d8\u5bdf\uff0c\u9b4f\u5ef6\u9886\u9a91\u51b2\u9635\u3002\n"
    "\u4e3b\u8981\u767b\u573a\u8282\u70b9\uff08Ch157\u8d77\uff09\uff1a\n"
    "  \xb7 Ch157.19  \u8d1f\u8d23\u7ec4\u8bad\u964d\u7ef4\u91cd\u7532\u9a91\u5175\uff0c\u4e09\u767e\u9a91\u5b9e\u9645\u8bad\u7ec3\u8005\n"
    "  \xb7 Ch163     \u53f8\u9a6c\u61ff\u60c5\u62a5\u4e2d\u88ab\u5217\u4e3a\u4ea4\u5dde\u5173\u952e\u5a01\u80c1\u4e4b\u4e00\n"
    "  \xb7 Ch174     \u5916\u5708\u60c5\u62a5\u622a\u8def\uff0c\u5c06\u53f8\u9a6c\u61ff\u523a\u5ba2\u9a71\u5165\u9b4f\u5ef6\u5305\u56f4\u5708\n"
    "  \xb7 Ch188     \u9b4f\u5ef6\u9a70\u63f4\u8346\u5dde\u671f\u95f4\uff0c\u5f20\u4efb\u5355\u72ec\u9547\u5b88\u8700\u9053\u8981\u9698\n"
    "  \xb7 Ch204     \u7518\u5b81\u9b4f\u5ef6\u7686\u51fa\u5f81\u65f6\uff0c\u5f20\u4efb\u5b88\u4ea4\u5dde\u672c\u9635\uff0c\u540e\u65b9\u96f6\u5931\u5b88\n"
    "  \xb7 Ch261     \u5317\u4f10\u524d\u950b\uff0c\u8700\u9053\u5730\u5f62\u77e5\u8bc6\u5f15\u8def\u51fa\u796d\u5c71\uff0c\u7834\u9996\u9053\u9669\u9698\n"
    "  \xb7 Ch289     \u8d75\u4e91\u95ea\u7535\u6218\u8def\u7ebf\u7531\u5f20\u4efb\u5b9e\u5730\u52d8\u5bdf\u8bbe\u8ba1\n"
    "  \xb7 Ch311     \u8700\u4e2d\u8def\u4e3b\u5c06\uff0c\u4fdd\u62a4\u5317\u4f10\u7cae\u9053\n"
    "  \xb7 Ch359     \u4eb2\u81ea\u5e26\u8def\u9b4f\u5ef6\u7ffb\u8d8a\u79e6\u5cad\uff0c\u5168\u519b\u552f\u4e00\u6709\u628a\u63e1\u8fd9\u6761\u8def\u7684\u4eba\n"
    "  \xb7 Ch448     \u5218\u5907\u5c01\u201c\u5f81\u897f\u5c06\u519b\xb7\u8700\u4e2d\u90fd\u62a4\u201d\uff0c\u9547\u5b88\u8700\u9053\u81f3\u7ec8\n"
    "\u53e3\u5934\u7279\u5f81\uff1a\u6781\u7701\u8bdd\uff0c\u591a\u7528\u77ed\u53e5\u548c\u53cd\u95ee\u3002"
    "\u201c\u8fd9\u6761\u8def\u6211\u8d70\u8fc7\u3002\u201d\u201c\u8ddf\u6211\u6765\u3002\u201d"
    "\u201c\u6ca1\u95ee\u9898\u3002\u201d\u201c\u95ee\u6211\u5c31\u591f\u4e86\u3002\u201d\n"
    "\u7ed3\u5c40\uff1a\u5929\u4e0b\u4e00\u7edf\u540e\u6c38\u9547\u8700\u4e2d\uff0c\u5b88\u8700\u9053\u8981\u9698\u7ec8\u8001\u3002"
    "\u540e\u4e16\u5c0a\u79f0\u201c\u8700\u95e8\u795e\u5c06\u201d\u3002\n"
    "  \u53f2\u4e66\uff1a\u201c\u5f20\u4efb\u5b88\u8700\u9053\u4e09\u5341\u5e74\uff0c\u65e0\u4e00\u652f\u5175\u9a6c\u65e0\u6545\u5165\u8700\u3002\u201d"
)

if ANCHOR not in bible:
    print("ERROR: anchor not found in bible")
else:
    open(BIBLE_PATH, "w", encoding="utf-8").write(
        bible.replace(ANCHOR, ANCHOR + ZR, 1)
    )
    print("OK bible: zhang ren inserted")

# ── 章节规划 ──────────────────────────────────────────────────────
PLAN_PATH = os.path.join(BASE, "\u7ae0\u8282\u89c4\u5212.txt")
plan = open(PLAN_PATH, encoding="utf-8").read()

ok = 0

def rep(old, new):
    global plan, ok
    if old in plan:
        plan = plan.replace(old, new, 1)
        ok += 1
    else:
        print("MISS: " + old[:50])

# --- 1. Ch157.19 ---
rep(
    '[已写]第157.19章 降维碾压级重骑·秘密建军三百骑      ——搭配现代坩埚高碳钢马铠和阿拉伯神驹·一支足以将曹军虎豹骑碾碎的变态重甲骑兵在荆州秘密建军！\n         【益州战后红利完毕·交州第四势力成型·百亿资产·1000立方米绿框·中东战马建军完成】',
    '[已写]第157.19章 降维碾压级重骑·秘密建军三百骑      ——搭配现代坩埚高碳钢马铠和阿拉伯神驹·一支足以将曹军虎豹骑碾碎的变态重甲骑兵在荆州秘密建军！\n  【◆张任任重骑训练总官】三百骑实战组训全权交给张任：古代骑战经验+现代铠甲数据·魏延统帅·张任练兵·此甲之下任何阵型冲过来都是送死\n         【益州战后红利完毕·交州第四势力成型·百亿资产·1000立方米绿框·中东战马建军·张任任重骑训练总官】'
)

# --- 2. Ch163 ---
rep(
    '第163章  司马懿情报升级        ——司马懿收到第二份情报：\u201c此人恐为天下奇才\u201d',
    '第163章  司马懿情报升级        ——司马懿收到第二份情报：\u201c此人恐为天下奇才·且麾下收有益州名将张任·曾以奇谋困杀强敌·不知何时竟死心随之·此人不可轻视\u201d'
)

# --- 3. Ch174 ---
rep(
    '第174章  暗杀失手              ——\u26a1司马懿派暗杀者·魏延一人对三人·秒了',
    '第174章  暗杀失手              ——\u26a1司马懿派暗杀者·张任提前识破行进路线封死退路驱入包围圈·魏延一人对三人·秒了'
)

# --- 4. Ch188 ---
rep(
    '第188章  暗中调兵              ——\u26a1魏延率300铁骑秘密向荆州运动·全员神钢铠甲·三三制战术训练',
    '第188章  暗中调兵              ——\u26a1魏延率300铁骑秘密向荆州运动·全员神钢铠甲·三三制战术训练·张任奉命独镇蜀道要隘·益州大门不能空'
)

# --- 5. Ch261 ---
rep(
    '第261章  诸葛亮出祁山          ——\u26a1诸葛亮率军出祁山·庞统主攻·交州物资全面支撑·不再是孤军深入',
    '第261章  诸葛亮出祁山          ——\u26a1诸葛亮率军出祁山·张任率前锋以蜀道地形知识连破三处险隘·庞统主攻·交州物资全面支撑·不再是孤军深入'
)

# --- 6. Ch289 ---
rep(
    '第289章  赵云突击              ——\u26a1赵云率交州训练的骑兵纵队·执行现代\u201c闪电战\u201d战术',
    '第289章  赵云突击              ——\u26a1张任实地勘察山谷穿行路线绕开曹魏预设阵地·赵云率骑兵纵队从意想不到的方向杀出·执行现代\u201c闪电战\u201d战术'
)

# --- 7. Ch311 ---
rep(
    '第311章  五路大军              ——\u26a1刘备+庞统北路·关羽荆州路·甘宁海路·赵云骑兵·魏延汉中路·五路齐出',
    '第311章  六路大军              ——\u26a1刘备+庞统北路·关羽荆州路·甘宁海路·赵云骑兵·魏延汉中路·张任率蜀中军保粮道·六路齐出'
)

# --- 8. Ch359 ---
rep(
    '第359章  魏延翻秦岭            ——\u26a1魏延率三百铁骑翻越秦岭·从背后出现在长安城南·邓艾大惊',
    '第359章  魏延翻秦岭            ——\u26a1张任亲自带路·以蜀道出身的地形直觉找到秦岭最险绝的秘道·魏延率三百铁骑随其翻越·从背后出现在长安城南·邓艾大惊'
)

# --- 9. Ch448 ---
rep(
    '第448章  封将列侯              ——\u26a1大宴之后·刘备正式封赏：庞统·关羽·甘宁·赵云·魏延各晋列侯·吴凡拒封·\u201c臣只做生意\u201d',
    '第448章  封将列侯              ——\u26a1大宴之后·刘备正式封赏：庞统·关羽·甘宁·赵云·魏延·张任各晋列侯·张任封\u201c征西将军·蜀中都护\u201d·永镇蜀道·吴凡拒封·\u201c臣只做生意\u201d'
)

open(PLAN_PATH, "w", encoding="utf-8").write(plan)
print("OK plan: %d/9 replacements done" % ok)

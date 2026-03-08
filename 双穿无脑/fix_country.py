import os, glob

BASE = r"c:\Users\xiaol\Desktop\小说\双穿无脑"

# 只处理主正文文件，跳过备份
files = [
    f for f in glob.glob(os.path.join(BASE, "正文*.txt"))
    if "_backup" not in f and "_restructure" not in f and "_ship" not in f
]

for fpath in sorted(files):
    t = open(fpath, encoding="utf-8").read()
    orig = t

    # 1. 中国 → 龙国（全部）
    t = t.replace("中国", "龙国")

    # 2. 现代语境"华夏"作为国名/国家机构 → 龙国
    #    只替换明确是国家机构/国家层面的短语，不动"华夏民族""威震华夏"等文化/古代用法
    replacements = [
        ("华夏商部",     "龙国商部"),
        ("华夏军方",     "龙国军方"),
        ("华夏国家",     "龙国国家"),
        ("整个华夏",     "整个龙国"),
        ("华夏退役兵王", "龙国退役兵王"),
        ("华夏有这种",   "龙国有这种"),
        ("华夏乃至",     "龙国乃至"),
        ("华夏的明面",   "龙国的明面"),
        ("华夏媒体",     "龙国媒体"),
        ("华夏最高",     "龙国最高"),
        ("华夏东汉末年", "龙国东汉末年"),
        ("代表华夏两千年","代表龙国两千年"),
        ("华夏的国库",   "龙国的国库"),
        ("华夏南方",     "龙国南方"),
        ("华夏两千年",   "龙国两千年"),
    ]
    for old, new in replacements:
        t = t.replace(old, new)

    if t != orig:
        open(fpath, "w", encoding="utf-8").write(t)
        cnt_zg  = orig.count("中国")
        cnt_hx  = sum(orig.count(o) for o, _ in replacements)
        fname = os.path.basename(fpath)
        print(f"{fname}: 中国x{cnt_zg} + 华夏国名x{cnt_hx} 已替换")
    else:
        print(f"{os.path.basename(fpath)}: 无需修改")

print("done")

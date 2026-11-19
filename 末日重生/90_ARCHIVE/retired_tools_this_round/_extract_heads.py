# -*- coding: utf-8 -*-
import os, re
root = r"c:\Users\xiaol\Desktop\小说\末日重生\01_REFERENCES"
outp = r"c:\Users\xiaol\Desktop\小说\末日重生\99_TOOLS\this_round\_extract_a.txt"

books = {
    "R04": "全民公路求生：我的房车无限进化.txt",
    "R01": "全球冰封：我打造了末日安全屋.txt",
    "R03": "每天三次解析，我在末世解析神明.txt",
    "R07": "末日手艺人：斩诡强化万物.txt",
    "R02": "暴雪末日：废土避难所求生.txt",
    "R06": "移动城市，神级资源批发商.txt",
    "R05": "末世降临：18楼全员恶人.txt",
}

want = {
    "R04": [1, 7, 12, 13, 14, 15, 20, 22, 26, 31, 33, 35, 54, 55, 63, 79, 90, 94, 95, 100],
    "R01": [1, 5, 6, 100],
    "R03": [9, 13, 27, 28, 109],
    "R07": [1, 2, 7],
    "R02": [1, 36, 96],
    "R06": [34, 36, 213, 236],
    "R05": [1, 8],
}

def load(name):
    path = os.path.join(root, name)
    raw = open(path, "rb").read()
    if raw.startswith(b"\xef\xbb\xbf"):
        text = raw.decode("utf-8-sig")
    else:
        text = raw.decode("utf-8")
    return text.splitlines()

lines_out = []
for bid, fname in books.items():
    lines = load(fname)
    heads = []
    for i, line in enumerate(lines, 1):
        if re.match(r"^第[0-9]+章", line.strip()):
            heads.append((i, line.strip()[:80]))
    index = {}
    for n, (ln, title) in enumerate(heads):
        m = re.match(r"^第([0-9]+)章", title)
        if m:
            index[int(m.group(1))] = (ln, title, heads[n + 1][0] - 1 if n + 1 < len(heads) else len(lines))
    lines_out.append(f"\n===== {bid} chapters_found {len(heads)} file_lines {len(lines)} =====")
    for ch in want[bid]:
        if ch not in index:
            lines_out.append(f"{bid} CH{ch} NOT_FOUND")
            continue
        start, title, end = index[ch]
        lines_out.append(f"\n--- {bid} CH{ch} L{start}-L{end} {title} ---")
        # first 25 non-empty
        shown = 0
        for ln in range(start, min(end, start + 80) + 1):
            s = lines[ln - 1].strip()
            if not s:
                continue
            lines_out.append(f"{ln}|{s[:180]}")
            shown += 1
            if shown >= 18:
                break

open(outp, "w", encoding="utf-8").write("\n".join(lines_out))
print("wrote", outp, "lines", len(lines_out))

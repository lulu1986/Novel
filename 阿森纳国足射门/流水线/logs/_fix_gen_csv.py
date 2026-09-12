# -*- coding: utf-8 -*-
import re
from pathlib import Path

p = Path(__file__).with_name("_gen_ch1_80_csv.py")
t = p.read_text(encoding="utf-8")

start = t.find('    10: "混采')
end = t.find('    80: "看台关面板；等着吧",')
if start < 0 or end < start:
    raise SystemExit(f"markers not found {start} {end}")
end = end + len('    80: "看台关面板；等着吧",')
block = t[start:end]
block = re.sub(r"^(\s+)(\d+):", lambda m: f"{m.group(1)}{int(m.group(2)) + 2}:", block, flags=re.M)
t = t[:start] + block + t[end:]

t = t.replace(
    """ident = {
    1: "切尔西学徒/国足除名",
    2: "切尔西解约当天",
    3: "试训",
    4: "一线队新人",
    5: "一线队新人",
}""",
    """ident = {
    1: "切尔西学徒/国足除名",
    2: "切尔西学徒（合同还在）",
    3: "切尔西学徒（合同还在）",
    4: "切尔西解约当天",
    5: "试训",
}""",
)


def bump_set(m):
    nums = [str(int(x) + 2) for x in re.findall(r"\d+", m.group(0))]
    return "has_match = {" + ", ".join(nums) + "}"


t = re.sub(r"has_match = \{[^}]+\}", bump_set, t)


def bump_dict_keys(src, name):
    m = re.search(rf"{name} = \{{", src)
    if not m:
        raise SystemExit("no " + name)
    i = m.end() - 1
    depth = 0
    j = None
    for k, ch in enumerate(src[i:], i):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                j = k + 1
                break
    block = src[i:j]
    block = re.sub(r"(?m)^(\s+)(\d+):", lambda mm: f"{mm.group(1)}{int(mm.group(2)) + 2}:", block)
    return src[:i] + block + src[j:]


t = bump_dict_keys(t, "score")
t = bump_dict_keys(t, "skill")
t = t.replace('    4: "特级「亨利·国王逆足弧线」",', '    2: "特级「亨利·国王逆足弧线」",')
t = t.replace("for ch in range(1, 81):", "for ch in range(1, 83):")
t = t.replace('"69" if ch < 4 else "71"', '"69" if ch < 6 else "71"')
t = t.replace("        if ch >= 4:\n            stats.update(robben)", "        if ch >= 6:\n            stats.update(robben)")
t = t.replace("        if ch >= 30:\n            stats.update(henry_max)", "        if ch >= 32:\n            stats.update(henry_max)")

p.write_text(t, encoding="utf-8")
print("ok")

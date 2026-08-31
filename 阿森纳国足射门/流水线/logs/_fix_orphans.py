# -*- coding: utf-8 -*-
from pathlib import Path

p = Path(r"c:\Users\xiaol\Desktop\小说\满级传球的我，梅西C罗馋哭了\正文.txt")
text = p.read_text(encoding="utf-8")

reps = [
    (
        '有人喊："再来一个助攻"\n\n。林越脚步顿了一下，朝那边抬手回了一下，算是听见了，随即跟着队友继续往通道里走，没停下来签名。',
        '有人喊："再来一个助攻。"\n\n林越脚步顿了一下，朝那边抬手回了一下，算是听见了，随即跟着队友继续往通道里走，没停下来签名。',
    ),
    (
        '有人喊："又要被针对了"\n\n有人说："欧联轮换局，盯不住也正常"\n\n。林越刷到两眼，没往下翻——发布会放话，他听过不少，听完还是得上场踢。',
        '有人喊："又要被针对了"\n\n有人说："欧联轮换局，盯不住也正常"\n\n林越刷到两眼，没往下翻——发布会放话，他听过不少，听完还是得上场踢。',
    ),
    (
        '威尔希尔在旁边补了一句：\n\n威尔希尔在旁边补了一句："红星会贴着抢第一脚，你别因为古迪逊刚进球就想自己往前冲——先倒稳。"',
        '威尔希尔在旁边补了一句：\n\n"红星会贴着抢第一脚，你别因为古迪逊刚进球就想自己往前冲——先倒稳。"',
    ),
]

for a, b in reps:
    if a in text:
        text = text.replace(a, b)
        print("replaced ok")
    else:
        print("MISS:", a[:40])

# strip any remaining leading 。 on lines
lines = text.splitlines()
out = []
n = 0
for l in lines:
    if l.startswith("。"):
        out.append(l[1:])
        n += 1
    else:
        out.append(l)
print("stripped leading 。", n)
text = "\n".join(out)
if not text.endswith("\n"):
    text += "\n"
p.write_text(text, encoding="utf-8")

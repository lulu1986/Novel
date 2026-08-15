const fs = require('fs');
const p = 'C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt';
let t = fs.readFileSync(p, 'utf8');

function insertAfter(anchor, insert) {
  const i = t.indexOf(anchor);
  if (i < 0) throw new Error('anchor missing: ' + anchor.slice(0, 60));
  t = t.slice(0, i + anchor.length) + insert + t.slice(i + anchor.length);
}

insertAfter(
`廊下风过，灯芯跳了一下。

朱仝翻了个身，枷痕在腕上隐隐作痛，人却终于睡在干爽的褥子上。
`,
`
石勇在门外来回走了两趟，才靠回门框。

他忽然低声道：

"大寨主，俺总觉得这汉子明日未必肯上山。"

萧烈看着偏院里的灯：

"肯不肯，明日听他亲口说。今日把人捞下来，已经值了。"
`);

insertAfter(
`杨志从二龙山过来，说要跟大寨主对枪。
`,
`
杨志把枪杆在靴跟上磕了磕灰，声音听着仍旧平平的：

"萧寨主枪进了小成，该往大成推。杨某今日过来，就是把空档给你找出来。你接得住，才算真有长进。"
`);

insertAfter(
`萧烈吹灭灯。

三山这头，人还在。

水泊那头，风已经起来了。
`,
`
武松临走前又补了一句：

"大哥，曾头市这风要是越吹越实，俺把护商营再收紧一圈。近山别出空档。"

萧烈应道：

"收紧。风听实了，咱们再谈靠近。"
`);

insertAfter(
`像北边有人已经开始点兵备粮。

识海里面板静静浮着。
`,
`
武松站起身，把刀柄按了按：

"那俺今晚把夜巡再走一遭。雷横跟着。真有北边的风吹到近山，先叫俺撞见。"

萧烈点头：

"去吧。听清楚了，再报。"
`);

fs.writeFileSync(p, t, 'utf8');
const pairs = [
  ['# 第八十二章', '# 第八十三章'],
  ['# 第八十三章', '# 第八十四章'],
  ['# 第八十四章', '# 第八十五章'],
  ['# 第八十五章', '# 第八十六章'],
  ['# 第八十六章', '# 第八十七章'],
  ['# 第八十七章', null],
];
for (const [a, b] of pairs) {
  const s = t.indexOf(a);
  const e = b ? t.indexOf(b) : t.length;
  console.log(a.replace('# ', ''), t.slice(s, e).replace(/\s+/g, '').length);
}

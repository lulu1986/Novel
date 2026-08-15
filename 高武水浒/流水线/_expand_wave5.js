const fs = require('fs');
const p = 'C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt';
let t = fs.readFileSync(p, 'utf8');

function insertAfter(anchor, insert) {
  const i = t.indexOf(anchor);
  if (i < 0) throw new Error('missing');
  t = t.slice(0, i + anchor.length) + insert + t.slice(i + anchor.length);
}

insertAfter(
`"收紧。风听实了，咱们再谈靠近。"
`,
`
武松应了一声，提着刀下阶去排夜巡。
`);

insertAfter(
`"去吧。听清楚了，再报。"
`,
`
武松提刀下阶，雷横跟在后头，火把把近山官道照出一截亮来。

北边的风，已经贴着铃铛声往南边吹了。
`);

fs.writeFileSync(p, t, 'utf8');
for (const [a, b] of [
  ['# 第八十二章', '# 第八十三章'],
  ['# 第八十三章', '# 第八十四章'],
  ['# 第八十四章', '# 第八十五章'],
  ['# 第八十五章', '# 第八十六章'],
  ['# 第八十六章', '# 第八十七章'],
  ['# 第八十七章', null],
]) {
  const s = t.indexOf(a), e = b ? t.indexOf(b) : t.length;
  console.log(a.replace('# ',''), t.slice(s,e).replace(/\s+/g,'').length);
}

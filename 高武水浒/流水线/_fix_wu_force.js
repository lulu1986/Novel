const fs = require('fs');
const p = 'C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt';
let t = fs.readFileSync(p, 'utf8');

// 1) 第70章大跳 → 小涨
if (!t.includes('【武力：83.7 → 88.0。】') && !t.includes('【武力：83.7 → 84.0。】')) {
  throw new Error('70 tip not found');
}
t = t.replace('【武力：83.7 → 88.0。】', '【武力：83.7 → 84.0。】');
console.log('OK 70 tip 83.7→84.0');

// 2) 各章末面板武力逐步小涨
const wuByTitle = {
  '# 第七十五章': '84.1',
  '# 第七十六章': '84.1',
  '# 第七十七章': '84.1',
  '# 第七十八章': '84.2',
  '# 第七十九章': '84.2',
  '# 第八十章': '84.3',
  '# 第八十一章': '84.3',
  '# 第八十二章': '84.3',
  '# 第八十三章': '84.3',
  '# 第八十四章': '84.4',
  '# 第八十五章': '84.5',
  '# 第八十六章': '84.5',
  '# 第八十七章': '84.6',
  '# 第八十八章': '84.7',
  '# 第八十九章': '84.8',
  '# 第九十章': '84.8',
};

const markers = Object.keys(wuByTitle)
  .map((title) => ({ title, idx: t.indexOf(title) }))
  .filter((x) => x.idx >= 0)
  .sort((a, b) => a.idx - b.idx);

// process from end so indices stay valid
for (let i = markers.length - 1; i >= 0; i--) {
  const { title, idx } = markers[i];
  const end = i + 1 < markers.length ? markers[i + 1].idx : t.length;
  // next chapter may not be in list; find next # 第
  let realEnd = t.length;
  const nextHash = t.indexOf('\n# 第', idx + 5);
  if (nextHash >= 0) realEnd = nextHash + 1;
  // prefer next known marker if earlier
  if (i + 1 < markers.length) realEnd = markers[i + 1].idx;

  let slice = t.slice(idx, realEnd);
  const wu = wuByTitle[title];
  const beforeN = (slice.match(/武力：88\.0/g) || []).length;
  if (beforeN) {
    slice = slice.split('武力：88.0').join('武力：' + wu);
    t = t.slice(0, idx) + slice + t.slice(realEnd);
    console.log('OK', title.replace('# ', ''), '→', wu, 'x' + beforeN);
  } else {
    const hit = slice.match(/武力：\d+\.\d+/g) || [];
    console.log('skip', title.replace('# ', ''), hit[0] || 'no panel');
  }
}

const after70 = t.slice(t.indexOf('# 第七十章'));
console.log('left 88.0', (after70.match(/武力：88\.0/g) || []).length);
console.log('left big jump', after70.includes('→ 88.0'));

fs.writeFileSync(p, t, 'utf8');

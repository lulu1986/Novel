const fs = require('fs');
const path = 'C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt';
const text = fs.readFileSync(path, 'utf8');

function sliceChap(title, next) {
  const s = text.indexOf(title);
  const e = next ? text.indexOf(next) : text.length;
  if (s < 0) return { title, missing: true };
  return { title, body: text.slice(s, e > s ? e : text.length), start: s, end: e };
}

const chaps = [
  sliceChap('# 第七十一章', '# 第七十二章'),
  sliceChap('# 第七十三章', '# 第七十四章'),
  sliceChap('# 第七十五章', '# 第七十六章'),
  sliceChap('# 第七十六章', '# 第七十七章'),
  sliceChap('# 第七十八章', '# 第七十九章'),
  sliceChap('# 第八十二章', '# 第八十三章'),
  sliceChap('# 第八十三章', '# 第八十四章'),
  sliceChap('# 第八十四章', null),
];

const patterns = [
  [/"[^"]{1,8}"/g, '短引号句'],
  [/得令。"|知道了。"|记下了。"|停手。"/g, '光杆短应'],
  [/旧部/g, '旧部'],
  [/灶上/g, '灶上'],
  [/哥哥/g, '哥哥'],
  [/真不真/g, '真不真'],
  [/不是[^。]{0,20}，是/g, '不是是对照'],
  [/喂招|喂枪|喂刀/g, '练功喂'],
  [/李逵/g, '李逵'],
  [/坏了柴家|烧到柴庄|柴家的根/g, '硬嘱'],
  [/俺(?=[^"\n]{0,30}萧)/g, '萧烈俺可疑'],
];

for (const ch of chaps) {
  if (ch.missing) {
    console.log('MISSING', ch.title);
    continue;
  }
  console.log('\n==', ch.title, 'len', ch.body.length);
  // panels
  const panels = [...ch.body.matchAll(/武力：|统帅：|【[^】]+】/g)].map((m) => m[0] + (ch.body.slice(m.index, m.index + 40).split('\n')[0]));
  console.log('panels sample:', panels.slice(-6).join(' | '));
  for (const [re, name] of patterns) {
    const ms = [...ch.body.matchAll(re)];
    if (!ms.length) continue;
    console.log(name + ':', ms.length);
    ms.slice(0, 4).forEach((m) => {
      const ctx = ch.body.slice(Math.max(0, m.index - 10), m.index + m[0].length + 20).replace(/\n/g, '↵');
      console.log('  ', JSON.stringify(ctx));
    });
  }
  // 武松哥哥
  const gege = [...ch.body.matchAll(/武松[^。]{0,40}哥哥|哥哥[^。]{0,20}萧/g)];
  if (gege.length) console.log('武松哥哥嫌疑', gege.length);
}

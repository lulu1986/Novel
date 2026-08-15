const fs = require('fs');
const p = 'C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt';
const t = fs.readFileSync(p, 'utf8');
const base = t.indexOf('# 第七十三章');
const ch = t.slice(base);

function ctx(needle, n = 5) {
  let idx = 0, c = 0;
  while ((idx = ch.indexOf(needle, idx)) >= 0 && c < n) {
    const abs = base + idx;
    const line = t.slice(0, abs).split(/\n/).length;
    console.log('L' + line, JSON.stringify(ch.slice(Math.max(0, idx - 60), idx + needle.length + 80).replace(/\n/g, '|')));
    idx += needle.length;
    c++;
  }
}

console.log('=== 烟 ===');
[5454, 8700, 31727].forEach((i) => {
  console.log(JSON.stringify(ch.slice(i - 50, i + 50).replace(/\n/g, '|')));
});

['"别动。"', '"你站出来。"', '"得令。"', '"知道了。"', '"停手。"', '"记下了。"', '"认了。"', '破折号', '——', '压人', '借刀', '试旗', '下半截', '心里才安', '字签了也会翻', '不是莽夫', '嘴冷', '话却冷', '声音仍平', '这四个字', '这几个字'].forEach((s) => {
  const n = ch.split(s).length - 1;
  if (n) {
    console.log('\n##', s, 'x' + n);
    ctx(s, 3);
  }
});

// duplicate paragraph starts
const paras = ch.split(/\n\n+/);
const seen = new Map();
paras.forEach((p0) => {
  const key = p0.trim().slice(0, 40);
  if (key.length < 15) return;
  if (!seen.has(key)) seen.set(key, 0);
  seen.set(key, seen.get(key) + 1);
});
console.log('\n=== DUP PARA STARTS ===');
[...seen.entries()].filter(([, n]) => n >= 3).slice(0, 30).forEach(([k, n]) => console.log(n, k.replace(/\n/g, '|')));

// chapter char counts
console.log('\n=== CHARS ===');
const marks = [];
for (let i = 73; i <= 87; i++) {
  const cn = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九'][i % 10];
  // better: find from file
}
const re = /# 第[七八]十[一二三四五六七八九十]?章[^\n]*/g;
let m;
const heads = [];
while ((m = re.exec(t))) {
  if (m.index >= base) heads.push({ title: m[0], idx: m.index });
}
heads.push({ title: 'END', idx: t.length });
for (let i = 0; i < heads.length - 1; i++) {
  const slice = t.slice(heads[i].idx, heads[i + 1].idx);
  console.log(heads[i].title.slice(0, 20), slice.replace(/\s/g, '').length);
}

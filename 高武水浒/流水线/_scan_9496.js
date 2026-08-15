const fs = require('fs');
const t = fs.readFileSync('C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt', 'utf8');
const titles = ['# 第九十四章', '# 第九十五章', '# 第九十六章'];

function slice(i) {
  const a = t.indexOf(titles[i]);
  const b = i + 1 < titles.length ? t.indexOf(titles[i + 1]) : t.length;
  return a < 0 ? null : t.slice(a, b > a ? b : t.length);
}

const bans = [
  '旧部', '灶上', '喂枪', '喂刀', '喂招', '挨刀', '冷同盟', '递话',
  '殿帅', '强按', '"得令。"', '"停手。"', '"知道了。"', '"请。"',
  '不当喽啰', '发飘', '准头要飘',
];

for (let i = 0; i < 3; i++) {
  const ch = slice(i);
  if (!ch) {
    console.log('MISSING', titles[i]);
    continue;
  }
  const chars = ch.replace(/\s/g, '').length;
  console.log('\n==', titles[i].slice(2), 'chars', chars);
  bans.forEach((s) => {
    const n = ch.split(s).length - 1;
    if (n) console.log(' BAN', s, n);
  });
  const jm = [...ch.matchAll(/结盟/g)];
  if (jm.length) console.log(' 结盟', jm.length);
  const shorts = [];
  const re2 = /"([^"\n]{1,8})"/g;
  let m;
  while ((m = re2.exec(ch))) {
    if (m[1].replace(/\s/g, '').length <= 6) shorts.push(m[1]);
  }
  if (shorts.length) console.log(' short', [...new Set(shorts)].slice(0, 30).join(' | '));
  const xiaoLieYan = [...ch.matchAll(/萧烈[^。\n]{0,30}：?\n\n"([^"]{0,80})"/g)];
  xiaoLieYan.forEach((x) => {
    if (x[1].includes('俺')) console.log(' WARN 萧烈口俺', x[1].slice(0, 40));
  });
  if (/武松[\s\S]{0,80}哥哥/.test(ch)) console.log(' WARN 哥哥');
  if (/花荣[\s\S]{0,80}武壮士/.test(ch)) console.log(' WARN 武壮士');
  const nb = [...ch.matchAll(/不是[^。\n]{0,30}，是/g)];
  if (nb.length) {
    console.log(' 不是是', nb.length);
    nb.slice(0, 5).forEach((x) => console.log('  ', x[0]));
  }
  const dash = [...ch.matchAll(/——/g)];
  if (dash.length) console.log(' 破折号', dash.length);
  console.log(' panel', (ch.match(/武力：[\d.]+/) || [''])[0], (ch.match(/统帅：[\d.]+/) || [''])[0], (ch.match(/【踏影步】[^\n]+/) || [''])[0]);
  const kneel = [...ch.matchAll(/没有跪|不跪|跪着|先别跪/g)];
  if (kneel.length) console.log(' 跪', kneel.map((x) => x[0]).join(','));
  const smoke = [...ch.matchAll(/抽烟|烟袋|旱烟|烟蒂/g)];
  if (smoke.length) console.log(' 烟', smoke.length);
  const book = [...ch.matchAll(/书上听说|书上说|书上写/g)];
  if (book.length) console.log(' 书上', book.length);
}

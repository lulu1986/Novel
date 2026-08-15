const fs = require('fs');
const t = fs.readFileSync('C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt', 'utf8');
const titles = ['# 第九十一章', '# 第九十二章', '# 第九十三章'];
const ends = [...titles, null];

function slice(i) {
  const a = t.indexOf(titles[i]);
  const b = ends[i + 1] ? t.indexOf(ends[i + 1]) : t.length;
  return a < 0 ? null : t.slice(a, b > a ? b : t.length);
}

const bans = [
  '旧部', '灶上', '喂枪', '喂刀', '喂招', '挨刀', '冷同盟', '递话',
  '殿帅', '强按', '"得令。"', '"停手。"', '"知道了。"', '"请。"',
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
  // 结盟（救局语境）
  const jm = [...ch.matchAll(/结盟/g)];
  if (jm.length) console.log(' 结盟', jm.length);
  // 短引号
  const shorts = [];
  const re2 = /"([^"\n]{1,8})"/g;
  let m;
  while ((m = re2.exec(ch))) {
    if (m[1].replace(/\s/g, '').length <= 6) shorts.push(m[1]);
  }
  if (shorts.length) console.log(' short', [...new Set(shorts)].slice(0, 25).join(' | '));
  // 萧烈俺
  if (/萧烈[\s\S]{0,80}"[^"]*俺/.test(ch) || /"我[^"]*俺/.test(ch)) {
    // finer: dialogue after 萧烈道
  }
  const xiaoLieYan = [...ch.matchAll(/萧烈[^。\n]{0,20}：?\n\n"([^"]{0,80})"/g)];
  xiaoLieYan.forEach((x) => {
    if (x[1].includes('俺')) console.log(' WARN 萧烈口俺', x[1].slice(0, 40));
  });
  // 武松哥哥
  if (/武松[\s\S]{0,60}哥哥|哥哥[\s\S]{0,20}萧/.test(ch)) console.log(' WARN 哥哥');
  // 不是…是…
  const nb = [...ch.matchAll(/不是[^。\n]{0,24}，是/g)];
  if (nb.length) {
    console.log(' 不是是', nb.length);
    nb.slice(0, 3).forEach((x) => console.log('  ', x[0]));
  }
  // 破折号
  const dash = [...ch.matchAll(/——/g)];
  if (dash.length) console.log(' 破折号', dash.length);
  // 面板
  const panel = ch.match(/武力：[\d.]+[\s\S]{0,200}骑术】[^\n]*/);
  console.log(' panel', (ch.match(/武力：[\d.]+/) || [''])[0], (ch.match(/统帅：[\d.]+/) || [''])[0]);
  // 跪盖章
  const kneel = [...ch.matchAll(/没有跪|不跪|跪着/g)];
  if (kneel.length) console.log(' 跪', kneel.map((x) => x[0]).join(','));
}

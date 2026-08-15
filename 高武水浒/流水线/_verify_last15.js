const fs = require('fs');
const t = fs.readFileSync('C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt', 'utf8');
const ch = t.slice(t.indexOf('# 第七十三章'));
const bans = [
  '强按', '乱报', '还要命', '旧部', '灶上', '喂枪', '喂刀', '挨刀',
  '不当喽啰', '护商有规矩', '半截话', '"别动。"', '"你站出来。"',
  '"探子。别追深。"', '从容图之，不抢',
];
let ok = true;
bans.forEach((s) => {
  const n = ch.split(s).length - 1;
  if (n) {
    ok = false;
    console.log('WARN', s, n);
  }
});
const q = ch.match(/"[^"]*——[^"]*"/g) || [];
console.log('quote dash', q.length);
q.forEach((x) => console.log(x.slice(0, 90)));
console.log(ok && q.length === 0 ? 'CLEAN' : 'HAS_LEFT');

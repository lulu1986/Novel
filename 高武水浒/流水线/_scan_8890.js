const fs = require('fs');
const t = fs.readFileSync('C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt', 'utf8');
const start = t.indexOf('# 第八十八章');
const ch = t.slice(start);
const bans = [
  '刘唐', '殿帅', '强按', '旧部', '灶上', '喂枪', '喂刀', '挨刀',
  '不当喽啰', '护商有规矩', '半截话', '乱报', '"得令。"', '"停手。"',
];
console.log('=== BAN ===');
bans.forEach((s) => {
  const n = ch.split(s).length - 1;
  if (n) console.log(s, n);
});
// 萧烈俺
const re = /萧烈[^。\n]{0,30}：\n\n"[^"]*俺/;
if (re.test(ch)) console.log('WARN 萧烈俺');
// short
const shorts = [];
const re2 = /"([^"\n]{1,8})"/g;
let m;
while ((m = re2.exec(ch))) {
  if (m[1].trim().length <= 6) shorts.push(m[1]);
}
console.log('short', [...new Set(shorts)].slice(0, 30));
// chars
['# 第八十八章', '# 第八十九章', '# 第九十章'].forEach((h, i, arr) => {
  const a = t.indexOf(h);
  const b = i < 2 ? t.indexOf(arr[i + 1]) : t.length;
  console.log(h.slice(2, 10), t.slice(a, b).replace(/\s/g, '').length);
});
console.log('宋万', (ch.match(/宋万/g) || []).length);

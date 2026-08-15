const fs = require('fs');
const p = 'C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt';
const t = fs.readFileSync(p, 'utf8');
const start = t.indexOf('# 第八十二章');
const end = t.indexOf('# 第八十八章');
const ch = end > 0 ? t.slice(start, end) : t.slice(start);

const bans = [
  '强按', '铁券的影', '乱报', '半截话', '不当喽啰', '护商有规矩',
  '拍门吓人', '体面交代', '人也在跟队', '别急着说话', '旧部', '灶上',
  '喂枪', '喂刀', '喂招', '准头要飘', '发飘', '叫你一声', '晓得羞',
  '你的心俺', '下官', '哥哥', '猜着耗', '刀架脖子', '填不满',
];
console.log('=== BAN SCAN ===');
for (const b of bans) {
  const n = ch.split(b).length - 1;
  if (n) console.log(b, n);
}

// short quotes <=6 chars content
const re = /"([^"]{1,8})"/g;
let m;
const shorts = {};
while ((m = re.exec(ch))) {
  const s = m[1].trim();
  if (/^[！？。…，、；：]$/.test(s)) continue;
  if (s.length <= 6 && !/[？！]/.test(s)) {
    shorts[s] = (shorts[s] || 0) + 1;
  }
}
console.log('=== SHORT <=6 ===');
Object.entries(shorts)
  .sort((a, b) => b[1] - a[1])
  .slice(0, 40)
  .forEach(([k, v]) => console.log(v, JSON.stringify(k)));

// 不是…是
const notIs = [];
const re2 = /不是[^。\n]{0,30}，是[^。\n]{0,30}/g;
while ((m = re2.exec(ch))) notIs.push(m[0]);
console.log('=== 不是…是 ===', notIs.length);
notIs.slice(0, 15).forEach((x) => console.log(x));

// 萧烈 俺 in same quote block heuristic
if (/萧烈[\s\S]{0,80}"[^"]*俺/.test(ch)) {
  const hits = ch.match(/萧烈[\s\S]{0,120}"[^"]*俺[^"]*"/g) || [];
  console.log('=== 萧烈附近俺 ===', hits.length);
  hits.slice(0, 5).forEach((h) => console.log(h.slice(0, 100)));
}

console.log('chars', ch.replace(/\s/g, '').length);

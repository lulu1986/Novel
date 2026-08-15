const fs = require('fs');
const text = fs.readFileSync('C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt', 'utf8');
const s = text.indexOf('# 第八十五章');
const body = text.slice(s);
const patterns = [
  [/"[^"]{1,8}"/g, '短引号句'],
  [/得令。"|知道了。"|记下了。"|停手。"/g, '光杆短应'],
  [/旧部/g, '旧部'],
  [/灶上/g, '灶上'],
  [/喂招|喂枪|喂刀/g, '喂'],
  [/不是[^。]{0,20}，是/g, '不是是'],
  [/细作|水泊边上听风/g, '梁山探'],
  [/只听风，不掺和/g, '听风短'],
];
console.log('chars', body.length);
for (const [re, name] of patterns) {
  const ms = [...body.matchAll(re)];
  if (!ms.length) continue;
  console.log(name, ms.length);
  ms.slice(0, 6).forEach((m) => {
    console.log(' ', JSON.stringify(body.slice(Math.max(0, m.index - 8), m.index + m[0].length + 20).replace(/\n/g, '|')));
  });
}

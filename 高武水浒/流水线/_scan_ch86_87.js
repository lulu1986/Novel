const fs = require('fs');
const path = 'C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt';
const text = fs.readFileSync(path, 'utf8');
const s = text.indexOf('# 第八十六章');
const body = text.slice(s);
const patterns = [
  [/"[^"]{1,8}"/g, '短引号句'],
  [/得令。"|知道了。"|记下了。"|停手。"|闭嘴。"/g, '光杆短应'],
  [/旧部/g, '旧部'],
  [/灶上/g, '灶上'],
  [/喂招|喂枪|喂刀/g, '喂'],
  [/不是[^。"]{0,24}，是/g, '不是是'],
  [/细作摸|探三山|水泊边上听风踩/g, '梁山探'],
  [/萧烈[^""]{0,30}俺|"我[^"]{0,20}俺/g, '萧俺'],
  [/武松[^""]{0,40}哥哥|哥哥[^""]{0,20}萧/g, '武松哥哥'],
  [/只听风，不/g, '听风短'],
];
console.log('chars', body.length);
for (const [re, name] of patterns) {
  const ms = [...body.matchAll(re)];
  if (!ms.length) continue;
  console.log('\n' + name, ms.length);
  ms.slice(0, 8).forEach((m) => {
    console.log(' ', JSON.stringify(body.slice(Math.max(0, m.index - 6), m.index + m[0].length + 18).replace(/\n/g, '|')));
  });
}

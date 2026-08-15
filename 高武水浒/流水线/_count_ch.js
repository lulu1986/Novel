const fs = require('fs');
const t = fs.readFileSync('C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt', 'utf8');
const re = /^# 第.+章.+$/gm;
const ms = [...t.matchAll(re)];
const want = ['第八十二', '第八十三', '第八十四', '第八十五', '第八十六', '第八十七', '第七十五', '第七十六'];
for (let i = 0; i < ms.length; i++) {
  const title = ms[i][0];
  if (!want.some((w) => title.includes(w))) continue;
  const start = ms[i].index;
  const end = i + 1 < ms.length ? ms[i + 1].index : t.length;
  const body = t.slice(start, end);
  const noWs = body.replace(/\s+/g, '');
  console.log(title, '字数(去空白)', noWs.length, '含空白', body.length);
}

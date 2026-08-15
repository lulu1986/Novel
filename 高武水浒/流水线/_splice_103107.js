const fs = require('fs');
const exp = 'C:/Users/xiaol/Desktop/小说/高武水浒/流水线/_ch103_107_expand.txt';
const main = 'C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt';
let t = fs.readFileSync(exp, 'utf8');
t = t.split('\u77f3\u5934\u9886').join('\u77f3\u52c7');
t = t.replace(
  '今夜谁也不许进林子。"\n\n萧烈应了。',
  '今夜谁也不许进林子。"'
);
fs.writeFileSync(exp, t);

const titles = ['# 第一百零三章','# 第一百零四章','# 第一百零五章','# 第一百零六章','# 第一百零七章'];
for (let i = 0; i < titles.length; i++) {
  const s = t.indexOf(titles[i]);
  const e = i < titles.length - 1 ? t.indexOf(titles[i + 1], s + 1) : t.length;
  const chars = t.slice(s, e).replace(/\s/g, '').length;
  console.log(titles[i], chars);
}

let body = fs.readFileSync(main, 'utf8');
const cut = body.indexOf('# 第一百零三章');
if (cut < 0) throw new Error('cut not found');
if (!t.endsWith('\n')) t += '\n';
fs.writeFileSync(main, body.slice(0, cut) + t);
console.log('written ok');

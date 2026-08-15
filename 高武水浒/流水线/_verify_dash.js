const fs = require('fs');
const t = fs.readFileSync('C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt', 'utf8');
const base = t.indexOf('# 第七十三章');
const ch = t.slice(base);
let idx = 0;
while ((idx = ch.indexOf('——', idx)) >= 0) {
  const line = t.slice(0, base + idx).split(/\n/).length;
  const ctx = ch.slice(Math.max(0, idx - 30), idx + 40).replace(/\n/g, '|');
  // only if inside a quote on same line-ish
  const lineStart = ch.lastIndexOf('\n', idx) + 1;
  const lineEnd = ch.indexOf('\n', idx);
  const lineText = ch.slice(lineStart, lineEnd < 0 ? undefined : lineEnd);
  if (lineText.includes('"') || lineText.startsWith('"')) {
    console.log('L' + line, lineText.slice(0, 120));
  }
  idx += 2;
}
console.log('done');

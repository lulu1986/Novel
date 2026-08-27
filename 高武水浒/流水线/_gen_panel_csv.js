/**
 * 贴回后才 node 重写 CSV。备料只读该章 plan。
 * 新书字段：经验收支、技能品阶+境界、四维。无熟练度进度条。
 */
const fs = require('fs');
const path = require('path');
const out = path.join(__dirname, '..', '章节数值表.csv');

const header = [
  '章',
  '身份',
  '本场贡献',
  '经验Δ',
  '技能/掉落',
  '武力',
  '智力',
  '统帅',
  '魅力',
  '状态',
].join(',');

fs.writeFileSync(out, header + '\n', 'utf8');
console.log('wrote empty', out);

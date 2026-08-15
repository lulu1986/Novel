const fs = require('fs');
const p = 'C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt';
const t = fs.readFileSync(p, 'utf8');
const start = t.indexOf('# 第七十三章');
const end = t.length; // through end (87 is last)
const ch = t.slice(start);
const lines = ch.split(/\n/);

const bans = [
  '强按', '铁券的影', '不当喽啰', '护商有规矩', '拍门吓人', '体面交代',
  '人也在跟队', '别急着说话', '旧部', '灶上', '管灶',
  '喂枪', '喂刀', '喂招', '当着大伙喂', '准头要飘', '枪尖就飘', '发飘',
  '叫你一声', '晓得羞', '猜着耗', '刀架脖子', '填不满', '填进去',
  '挨刀', '不劫，护', '停手。', '得令。', '知道了。',
  '三当家', // check context for 王英
  '武壮士', // 花荣对武松
];

console.log('=== ROUND1 BAN ===');
for (const b of bans) {
  let idx = 0, n = 0, samples = [];
  while ((idx = ch.indexOf(b, idx)) >= 0) {
    n++;
    if (samples.length < 3) {
      const lineNo = ch.slice(0, idx).split(/\n/).length + 12006; // approx
      const ctx = ch.slice(Math.max(0, idx - 20), idx + b.length + 40).replace(/\n/g, '|');
      samples.push(ctx);
    }
    idx += b.length;
  }
  if (n) console.log(b, 'x' + n, samples[0]);
}

// 烟 tobacco
const smoke = [];
const reSmoke = /(?<!炊|烧|人|狼|硝|香|油)烟(袋|蒂|草|斗)?|(抽|吸)烟|旱烟/g;
let m;
while ((m = reSmoke.exec(ch))) smoke.push(m[0] + ' @' + m.index);
console.log('=== 烟 ===', smoke.slice(0, 10));

// 书上听说
['书上听说', '书上说', '书上写', '熟读《水浒传》'].forEach((s) => {
  const n = ch.split(s).length - 1;
  if (n) console.log(s, n);
});

// 萧烈 俺 — find quotes after 萧烈 speaker
console.log('=== 萧烈俺候选 ===');
for (let i = 0; i < lines.length; i++) {
  if (/^萧烈/.test(lines[i]) || /萧烈(道|说|应道|点头|拱手|看着|沉|喝|笑|把话说)/.test(lines[i])) {
    for (let j = i; j < Math.min(i + 12, lines.length); j++) {
      if (j > i && /^(武松|石勇|李忠|张青|雷横|鲁智深|晁盖|杜迁|花荣|杨志|柴进|朱仝|管事|孙二娘|秦明|疤脸|大个子|脚夫|燕顺|王英|郑天寿|黄信|刘高|吴用|林冲|阮)/.test(lines[j])) break;
      if (/^"/.test(lines[j]) && /俺/.test(lines[j])) {
        console.log(12007 + i, lines[j].slice(0, 90));
        break;
      }
    }
  }
}

// 武松称哥哥（对萧烈）
console.log('=== 武松哥哥 ===');
for (let i = 0; i < lines.length; i++) {
  if (/^武松/.test(lines[i])) {
    for (let j = i; j < Math.min(i + 8, lines.length); j++) {
      if (j > i && /^(萧烈|石勇|李忠|张青|雷横|花荣)/.test(lines[j])) break;
      if (/哥哥/.test(lines[j]) && !/武大|俺哥哥|朱仝哥哥/.test(lines[j])) {
        console.log(12007 + i, lines[j].slice(0, 90));
      }
    }
  }
}

// short quotes
const shorts = {};
const re = /"([^"\n]{1,10})"/g;
while ((m = re.exec(ch))) {
  const s = m[1].trim();
  if (s.length <= 6 && !/[？!]/.test(s) && s.length > 0) {
    shorts[s] = (shorts[s] || 0) + 1;
  }
}
console.log('=== SHORT TOP ===');
Object.entries(shorts)
  .filter(([k]) => !/道：|说：|问：|道$/.test(k))
  .sort((a, b) => b[1] - a[1] || a[0].length - b[0].length)
  .slice(0, 50)
  .forEach(([k, v]) => console.log(v, JSON.stringify(k)));

// 不是…是
console.log('=== 不是是 ===');
const re2 = /不是[^。\n\"“]{0,40}，是[^。\n\"“]{0,40}/g;
while ((m = re2.exec(ch))) console.log(m[0]);

// 稳 as verbal stamp in quotes
console.log('=== 稳 in quotes sample ===');
const re3 = /"[^"]{0,40}稳[^"]{0,40}"/g;
let c = 0;
while ((m = re3.exec(ch)) && c < 25) {
  if (!/站稳|扶稳|拿稳|稳住马|脚不稳|稳住马|火把又稳/.test(m[0])) {
    console.log(m[0].slice(0, 80));
    c++;
  }
}

console.log('chars', ch.replace(/\s/g, '').length, 'lines', lines.length);

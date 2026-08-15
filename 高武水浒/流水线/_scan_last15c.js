const fs = require('fs');
const p = 'C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt';
const t = fs.readFileSync(p, 'utf8');
const base = t.indexOf('# 第七十三章');
const ch = t.slice(base);

const patterns = [
  /"[^"]{0,8}"/g, // very short
];

// collect all short quotes <=8 chars content with line
const re = /"([^"\n]*)"/g;
let m;
const shorts = [];
while ((m = re.exec(ch))) {
  const s = m[1].trim();
  if (s.length > 0 && s.length <= 10) {
    const line = t.slice(0, base + m.index).split(/\n/).length;
    shorts.push({ line, s });
  }
}
console.log('=== ALL SHORT <=10 ===');
shorts.forEach((x) => console.log(x.line, JSON.stringify(x.s)));

const phrases = [
  '还要命', '挨刀', '拿刀换', '旗白挂', '空挂', '心里才安', '字签了',
  '不是莽', '认胆', '认办', '嘴冷', '话却冷', '声音仍平', '这四个字',
  '护兄弟', '更重', '准头', '发飘', '喂', '旧部', '灶上', '灶房',
  '填不满', '借刀', '试旗', '压不住', '上山压人', '人也在跟队',
  '不当喽啰', '强按', '乱报', '半截话', '得令。', '知道了。', '停手。',
  '先别跪', '起来吧，别跪', '不是……是', '不是 A',
];
console.log('\n=== PHRASE ===');
phrases.forEach((s) => {
  let idx = 0, n = 0;
  while ((idx = ch.indexOf(s, idx)) >= 0) {
    n++;
    idx += s.length;
  }
  if (n) console.log(s, n);
});

// 不是，是 pattern
const re2 = /不是[^。\n]{1,50}是/g;
console.log('\n=== 不是…是 hits ===');
while ((m = re2.exec(ch))) {
  if (m[0].includes('是不是')) continue;
  if (m[0].includes('若不是')) continue;
  console.log(m[0].slice(0, 60));
}

// 萧烈 dialogue with 俺 - stricter: line after 萧烈X： that is quote with 俺 before next speaker
const lines = ch.split(/\n/);
console.log('\n=== 萧烈俺 strict ===');
for (let i = 0; i < lines.length; i++) {
  if (/萧烈[^。\n]{0,20}：$/.test(lines[i]) || lines[i] === '萧烈道：' || lines[i] === '萧烈说：' || lines[i] === '萧烈应道：' || lines[i] === '萧烈点头：' || lines[i] === '萧烈拱手：' || lines[i] === '萧烈看着雷横：' || lines[i] === '萧烈看着偏院里的灯：' || lines[i] === '萧烈看着廊下的灯影：' || lines[i] === '萧烈看着官道尽头。' || lines[i] === '萧烈沉了沉气：') {
    for (let j = i + 1; j < Math.min(i + 15, lines.length); j++) {
      if (/^[A-Za-z\u4e00-\u9fff].*：$/.test(lines[j]) && !/^"/.test(lines[j])) break;
      if (/^(武松|石勇|李忠|张青|雷横|花荣|杨志|柴进|朱仝|秦明|鲁智深|疤脸|大个子|领头|孙二娘|吴用|晁盖|林冲|杜迁|阮|管事|公人)/.test(lines[j])) break;
      if (/"/.test(lines[j]) && /俺/.test(lines[j])) {
        console.log(12007 + i, lines[i], '=>', lines[j].slice(0, 80));
      }
    }
  }
}

const fs = require('fs');
const p = 'C:/Users/xiaol/.cursor/projects/c-Users-xiaol-Desktop/agent-transcripts/fee40770-a3be-4845-8903-e0ad5b3ab260/fee40770-a3be-4845-8903-e0ad5b3ab260.jsonl';
const lines = fs.readFileSync(p, 'utf8').split(/\n/);
const outDir = 'C:/Users/xiaol/Desktop/小说/高武水浒/流水线/';

let best = '';
let bestI = -1;
for (let i = 0; i < lines.length; i++) {
  const line = lines[i];
  if (!line || line.length < 2000) continue;
  if (!line.includes('第八十二章') || !line.includes('第八十四章')) continue;
  // Prefer longest line containing all three chapter markers
  if (line.includes('借柴救人') && line.includes('外置') && line.includes('起心水泊')) {
    if (line.length > best.length) {
      best = line;
      bestI = i;
    }
  }
}
console.log('best line', bestI, 'len', best.length);
if (bestI >= 0) {
  try {
    const j = JSON.parse(best);
    const content = (j.message || j).content || [];
    for (const part of content) {
      if (part.type === 'tool_use' && part.input && part.input.contents) {
        const c = part.input.contents;
        console.log('contents len', c.length, 'has84', c.includes('第八十四章'));
        fs.writeFileSync(outDir + '_recover_ch82_84.txt', c, 'utf8');
      }
      // also nested in StrReplace new_string spanning chapters?
      if (part.type === 'tool_use' && part.input && part.input.new_string && part.input.new_string.includes('第八十二章')) {
        const c = part.input.new_string;
        console.log('new_string len', c.length);
        fs.writeFileSync(outDir + '_recover_str.txt', c, 'utf8');
      }
    }
  } catch (e) {
    console.log('parse err', e.message);
    // maybe contents embedded as escaped string
    const idx = best.indexOf('# 第八十二章');
    if (idx >= 0) {
      let slice = best.slice(idx);
      // unescape common json
      slice = slice.replace(/\\n/g, '\n').replace(/\\"/g, '"').replace(/\\\\/g, '\\');
      const end = slice.indexOf('\"path\"');
      if (end > 0) slice = slice.slice(0, end);
      fs.writeFileSync(outDir + '_recover_raw.txt', slice.slice(0, 50000), 'utf8');
      console.log('raw slice', slice.length);
    }
  }
}

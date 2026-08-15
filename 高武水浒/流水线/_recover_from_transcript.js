const fs = require('fs');
const p = 'C:/Users/xiaol/.cursor/projects/c-Users-xiaol-Desktop/agent-transcripts/fee40770-a3be-4845-8903-e0ad5b3ab260/fee40770-a3be-4845-8903-e0ad5b3ab260.jsonl';
const lines = fs.readFileSync(p, 'utf8').split(/\n/);
const outDir = 'C:/Users/xiaol/Desktop/小说/高武水浒/流水线/';

function tryExtractContents(obj) {
  if (!obj || typeof obj !== 'object') return null;
  if (obj.contents && typeof obj.contents === 'string' && obj.contents.includes('第八十二章')) {
    return obj.contents;
  }
  if (obj.arguments) {
    const a = typeof obj.arguments === 'string' ? JSON.parse(obj.arguments) : obj.arguments;
    if (a && a.contents && String(a.contents).includes('第八十二章')) return a.contents;
  }
  return null;
}

let recovered = [];
for (let i = 0; i < lines.length; i++) {
  const line = lines[i];
  if (!line || !line.includes('第八十二章')) continue;
  try {
    const j = JSON.parse(line);
    const msg = j.message || j;
    const content = msg.content;
    if (!Array.isArray(content)) continue;
    for (const part of content) {
      if (part.type === 'tool_use' && part.name === 'Write') {
        const c = part.input && part.input.contents;
        if (c && c.includes('第八十二章')) {
          recovered.push({ i, len: c.length, head: c.slice(0, 80) });
          fs.writeFileSync(outDir + '_recover_ch82_plus.txt', c, 'utf8');
          console.log('Wrote recover from line', i, 'len', c.length);
        }
      }
      if (part.type === 'tool_use' && part.input) {
        const inp = part.input;
        if (inp.contents && String(inp.contents).includes('# 第八十二章')) {
          fs.writeFileSync(outDir + '_recover_ch82_plus.txt', inp.contents, 'utf8');
          console.log('alt write', i, inp.contents.length);
        }
      }
    }
  } catch (e) {}
}
console.log('done', recovered.length);

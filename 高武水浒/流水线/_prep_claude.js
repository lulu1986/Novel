/**
 * 备 Claude md 前抽出，并同步数值账本 → Map / CSV / 指令暗账。
 * 不写小说。不改正文。
 *
 *   node 流水线/_prep_claude.js           // 从最大章+1 起，默认 2 章
 *   node 流水线/_prep_claude.js 32 3
 */
const fs = require('fs');
const path = require('path');
const ledger = require('./数值账本');

const ROOT = path.resolve(__dirname, '..');
const fromArg = process.argv[2] ? +process.argv[2] : null;
const countArg = process.argv[3] ? +process.argv[3] : 2;

const CN = { 零: 0, 〇: 0, 一: 1, 二: 2, 两: 2, 三: 3, 四: 4, 五: 5, 六: 6, 七: 7, 八: 8, 九: 9 };

function cnToInt(s) {
  s = String(s).trim();
  if (/^\d+$/.test(s)) return +s;
  let n = 0;
  if (s.includes('百')) {
    const [left, rest0] = s.split('百');
    n += (left ? CN[left] || 1 : 1) * 100;
    s = rest0 || '';
    if (s.startsWith('零')) s = s.slice(1);
  }
  if (s.startsWith('十')) return n + 10 + (CN[s.slice(1)] || 0);
  if (s.includes('十')) {
    const [a, b] = s.split('十');
    return n + (CN[a] || 0) * 10 + (CN[b] || 0);
  }
  if (s === '十') return n + 10;
  return n + (CN[s] || 0);
}

function read(rel) {
  const p = path.join(ROOT, rel);
  if (!fs.existsSync(p)) return '';
  return fs.readFileSync(p, 'utf8');
}

function maxChapter(text) {
  let max = 0;
  const re = /^#?\s*第([一二三四五六七八九十百零〇两\d]+)章/gm;
  let m;
  while ((m = re.exec(text))) {
    const n = cnToInt(m[1]);
    if (n > max) max = n;
  }
  return max;
}

function lastLines(text, n) {
  const lines = text.replace(/\r\n/g, '\n').split('\n');
  return lines.slice(-n).join('\n');
}

function mapRow(map, ch) {
  const re = new RegExp(`^\\|\\s*${ch}\\s*\\|([^\\n]+)`, 'm');
  const m = map.match(re);
  return m ? `| ${ch} |${m[1]}`.trim() : 'Map无此行';
}

function summaryBits(sum, from, to) {
  const out = [];
  for (let ch = from; ch <= to; ch++) {
    const re = new RegExp(`- \\*\\*第${ch}章[^\\n]*\\n(?:.*\\n)*?(?=- \\*\\*第\\d+章|$)`);
    const m = sum.match(new RegExp(`- \\*\\*第${ch}章[\\s\\S]*?(?=\\n- \\*\\*第\\d+章|$)`));
    if (m) out.push(m[0].slice(0, 600));
    else out.push(`第${ch}章：摘要无独立条`);
  }
  return out.join('\n\n');
}

function panelPlan(ch) {
  const rows = ledger.planRange(ch, ch);
  const r = rows[0];
  if (!r) return '账本无此章';
  const sp = ledger.nextSpend(ledger.lastWrittenRow());
  return [
    `状态: ${r.written ? '已写' : '待写'}`,
    `身份: ${r.身份}`,
    `武力章末: ${r.wu}`,
    `经验章末: ${r.expEnd}`,
    `经验Δ: ${r.delta}`,
    `武学: ${r.武学}`,
    `特殊: ${r.特殊}`,
    `智力/统帅/魅力: ${ledger.ATTR.智力}/${ledger.ATTR.统帅}/${ledger.ATTR.魅力}`,
    `下一门槛: ${sp.项} 要${sp.要} 有${sp.有} 差${sp.差}${sp.禁砸 ? '（禁止砸枪）' : ''}`,
  ].join('\n');
}

function outlineBit(outl, ch) {
  const re = new RegExp(`\\*\\*第${ch}章[\\s\\S]{0,800}?(?=\\*\\*第\\d+章|### |$)`);
  const m = outl.match(re);
  return m ? m[0].trim().slice(0, 700) : '大纲无此章块';
}

const body = read('正文.txt');
const max = maxChapter(body);
const N = fromArg || max + 1;
const M = N + countArg - 1;
const sum = read('写过的摘要.txt');
const outline = read('大纲-章节规划.txt');
const tail = lastLines(body, 40);
const synced = ledger.syncArtifacts(N, M);
const map = read('章节功能Map.md');

const parts = [];
parts.push(`# 备料抽出包 Ch${N}-${M}`);
parts.push('');
parts.push('本文件由 `node 流水线/_prep_claude.js` 生成。Cursor 必须把下面各块写进 `CLAUDE网页_Ch…_写作指令.md`，再补参考工艺。禁止把本包当小说正文。');
parts.push('');
parts.push(`正文最大章 = **${max}**。本包待写 **${N}–${M}**。`);
parts.push('冲突：提示词 > 不变部分 > **正文【】/数值账本** > Map/CSV（本脚本已同步）> 大纲。');
parts.push(`已同步：\`${path.relative(ROOT, synced.csv)}\`、\`章节功能Map.md\` 数值区${synced.instruction ? `、指令暗账 ${path.basename(synced.instruction)}` : '（指令 md 尚未存在则只写入抽出包）'}。`);
parts.push('');
parts.push(ledger.renderInstructionBlock(N, M));
parts.push('');
parts.push('## 正文末钉子（末40行）');
parts.push('```');
parts.push(tail);
parts.push('```');
parts.push('');
parts.push('## 近5章摘要（主题复读）');
parts.push(summaryBits(sum, Math.max(1, N - 5), N - 1));
parts.push('');

for (let ch = N; ch <= M; ch++) {
  parts.push(`## 第${ch}章抽出`);
  parts.push('');
  parts.push('### Map');
  parts.push(mapRow(map, ch));
  parts.push('');
  parts.push('### 数值账本 / CSV');
  parts.push(panelPlan(ch));
  parts.push('');
  parts.push('### 大纲');
  parts.push(outlineBit(outline, ch));
  parts.push('');
}

const outp = path.join(ROOT, '流水线', 'logs', `_prep_pack_Ch${N}-${M}.md`);
fs.mkdirSync(path.dirname(outp), { recursive: true });
fs.writeFileSync(outp, parts.join('\n'), 'utf8');
console.log(outp);
console.log(`max=${max} pack=${N}-${M}`);

/**
 * 备 Claude md 前抽出：正文最大章、Map 行、摘要、_gen_panel_csv.js 该章 plan。
 * 不写小说。不改正文。
 *
 *   node 流水线/_prep_claude.js           // 从最大章+1 起，默认 2 章
 *   node 流水线/_prep_claude.js 110 2
 */
const fs = require('fs');
const path = require('path');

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

function panelPlan(js, ch) {
  const re = new RegExp(`(?:push|plan)\\(\\s*${ch}\\s*,\\s*\\{([\\s\\S]*?)\\n\\}\\);`);
  const m = js.match(re);
  if (!m) return '面板脚本无此章（以摘要为准）';
  const body = m[1];
  const pick = (k) => {
    const mm = body.match(new RegExp(`${k}:\\s*'([^']*)'`));
    return mm ? mm[1] : '';
  };
  return [
    `本场贡献: ${pick('本场贡献') || '—'}`,
    `技能奖励: ${pick('技能奖励') || '—'}`,
    `本章Δ: ${pick('本章Δ') || '—'}`,
    `状态: ${pick('状态') || '—'}`,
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
const map = read('章节功能Map.md');
const sum = read('写过的摘要.txt');
const outline = read('大纲-章节规划.txt');
const panel = read('流水线/_gen_panel_csv.js');
const tail = lastLines(body, 40);

const parts = [];
parts.push(`# 备料抽出包 Ch${N}-${M}`);
parts.push('');
parts.push('本文件由 `node 流水线/_prep_claude.js` 生成。Cursor 必须把下面各块写进 `CLAUDE网页_Ch…_写作指令.md`，再补参考工艺。禁止把本包当小说正文。');
parts.push('');
parts.push(`正文最大章 = **${max}**。本包待写 **${N}–${M}**。`);
parts.push('冲突：提示词 > 不变部分 > **摘要数值** > Map > 大纲 > 本脚本/CSV。脚本无章或与摘要打架 → 覆盖：以摘要为准。');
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
  parts.push('### 面板脚本 `_gen_panel_csv.js`（常落后；数值以摘要为准）');
  parts.push(panelPlan(panel, ch));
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

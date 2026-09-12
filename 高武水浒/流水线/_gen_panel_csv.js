/**
 * 贴回后若改了摸尸/砸点：先改 数值账本.js，再跑本脚本。
 * 备料 `_prep_claude.js` 也会调用 syncArtifacts。
 */
const { syncArtifacts, lastWrittenRow } = require('./数值账本');

function chNum(ch) {
  if (typeof ch === 'number') return ch;
  const m = String(ch).match(/(\d+)\s*$/);
  return m ? +m[1] : 0;
}

const fromArg = process.argv[2] ? +process.argv[2] : null;
const countArg = process.argv[3] ? +process.argv[3] : 0;
const last = lastWrittenRow();
const packFrom = fromArg || chNum(last.ch) + 1;
const packTo = countArg ? packFrom + countArg - 1 : packFrom + 2;

const r = syncArtifacts(packFrom, packTo);
console.log('csv', r.csv);
console.log('map', r.map);
if (r.instruction) console.log('instruction', r.instruction);
console.log(`lastWritten=${last.ch} pack=${packFrom}-${packTo}`);

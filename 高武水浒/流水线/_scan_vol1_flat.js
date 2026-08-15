const fs = require('fs');
const text = fs.readFileSync('C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt', 'utf8');
const titles = [...text.matchAll(/^# 第[^\n]+/gm)].map((m) => ({ title: m[0], index: m.index }));
const end70 = titles.find((t) => t.title.includes('第七十一章'))?.index ?? text.length;
const chaps = titles.filter((t) => t.index < end70);

function bodyOf(i) {
  const start = chaps[i].index;
  const end = i + 1 < chaps.length ? chaps[i + 1].index : end70;
  return text.slice(start, end);
}

const riskWords = [
  [/练场|合练|练刀|练枪|对练|跑圆场/g, '练'],
  [/章程|规矩|名册|分营|点人|账册|报账/g, '制度'],
  [/一日三|开伙|伙食|盛饭/g, '伙食'],
  [/情报|脚夫|听风|酒店/g, '情报'],
];
const rewardWords = [
  [/斩|杀|刀光|一掌|生擒|砍/g, '爽杀'],
  [/骂|不服|顶嘴|挑战|抢|拦|围/g, '冲突'],
  [/愣|大惊|倒吸|变色|打脸|怕/g, '反应'],
  [/【/g, '面板'],
];

for (let i = 0; i < chaps.length; i++) {
  const b = bodyOf(i);
  const len = b.length;
  let risk = 0,
    reward = 0;
  const detail = {};
  for (const [re, name] of riskWords) {
    const n = (b.match(re) || []).length;
    detail[name] = n;
    risk += n;
  }
  for (const [re, name] of rewardWords) {
    const n = (b.match(re) || []).length;
    detail[name] = n;
    reward += n;
  }
  const ratio = reward === 0 ? 99 : risk / Math.max(reward, 1);
  // flag soft: high risk relative, or very low reward for long chapter
  if (ratio >= 0.55 && len > 800 && reward < 40) {
    console.log(
      chaps[i].title.replace('# ', ''),
      'len',
      len,
      'risk',
      risk,
      'reward',
      reward,
      'r/R',
      ratio.toFixed(2),
      JSON.stringify(detail)
    );
  }
}
console.log('total chaps 1-70ish', chaps.length);

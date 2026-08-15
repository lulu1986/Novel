const fs = require('fs');
const p = 'C:/Users/xiaol/Desktop/小说/高武水浒/正文.txt';
let t = fs.readFileSync(p, 'utf8');
const mark = '# 第七十三章';
const start = t.indexOf(mark);
let before = t.slice(0, start);
let ch = t.slice(start);

function rep(a, b, label) {
  if (!ch.includes(a)) {
    console.log('MISS', label);
    return false;
  }
  ch = ch.split(a).join(b);
  console.log('OK', label);
  return true;
}

console.log('===== 续第2-3遍 =====');

rep(
`"柴大官人信里写了，庄上会再使人在途次照应，事不宜声张。咱们也按这个路子走——借柴庄人情，上下使钱，庄上收留，先把人从道上接下来。"`,
`"柴大官人信里写了，庄上会再使人在途次照应，事不宜声张。咱们也按这个路子走。借柴庄人情，上下使钱，庄上收留，先把人从道上接下来。"`,
'破折号借柴'
);

rep(
`"不会叫他死在道上。张青，今夜再派脚夫走柴庄熟路，回一句：信收到了。人若上路，把日子、走哪条道、防送几个人，尽快报来。山上准备接应，仍从容图之，不抢官道。"`,
`"不会叫他死在道上。张青，今夜再派脚夫走柴庄熟路，回一句：信收到了。人若上路，把日子、走哪条道、防送几个人，尽快报来。山上准备接应，先把人从道上接下来，别硬抢解役队伍。"`,
'从容图之'
);

rep(
`武松喝道：

"别追！护住车！"

雷横脚步一顿，咬牙收住，退回车侧。`,
`武松喝道：

"别追！护住车！林子里别跟进去！"

雷横脚步一顿，咬牙收住，退回车侧。`,
'别追护车'
);

rep(
`"那俺能做什么？"

萧烈说：`,
`"那俺能做什么？总不能干坐在山上干着急吧？"

萧烈说：`,
'那俺能做什么'
);

rep(
`"听见章程没有？"`,
`"听见章程没有？分饭按规矩来，别再抢勺！"`,
'听见章程'
);

// 脚夫带回的府里闲话也不少——慕容
rep(
`脚夫带回的府里闲话也不少——慕容还在咬牙，大队却没动。`,
`脚夫带回的府里闲话也不少。慕容还在咬牙，大队却没动。`,
'破折号慕容'
);

rep(
`茶棚里、官道上，都说最近绿林里人气最旺的就是这个威震天萧烈。

手下五六百人吃饭，花荣、秦明这种强人也肯在他手下听令。`,
`茶棚里、官道上，都说最近绿林里人气最旺的就是这个威震天萧烈。手下五六百人吃饭，花荣、秦明这种强人也肯在他手下听令。`,
'密句可留' // actually this merges - skip if we want sparse. Don't merge - cancel
);

// undo bad merge - restore if we changed wrong. Actually I merged two paragraphs which hurts 一段一事. Fix:
// Wait I already may have applied - let me check - the old_string had blank line between. New removes blank - bad for style. Revert that one.

// Actually looking at my rep - I removed the blank line between two narrative paragraphs. Revert:
rep(
`茶棚里、官道上，都说最近绿林里人气最旺的就是这个威震天萧烈。手下五六百人吃饭，花荣、秦明这种强人也肯在他手下听令。`,
`茶棚里、官道上，都说最近绿林里人气最旺的就是这个威震天萧烈。

手下五六百人吃饭，花荣、秦明这种强人也肯在他手下听令。`,
'还原密句拆段'
);

// 腕发软——这件事
rep(
`腕发软——这件事，明日得定。`,
`腕发软。这件事，明日得定。`,
'破折号腕发软'
);

// final —— in quotes in last15
const quoteDash = [];
const re = /"[^"]*——[^"]*"/g;
let m;
while ((m = re.exec(ch))) quoteDash.push(m[0].slice(0, 100));
console.log('quote —— left', quoteDash.length);
quoteDash.slice(0, 15).forEach((x) => console.log(x));

[
  '从容图之', '强按', '乱报', '还要命', '"别动。"', '"你站出来。"',
  '旧部', '灶上', '喂枪', '挨刀', '不当喽啰',
].forEach((s) => {
  if (ch.includes(s)) console.log('WARN', s);
});

t = before + ch;
fs.writeFileSync(p, t, 'utf8');
console.log('done');

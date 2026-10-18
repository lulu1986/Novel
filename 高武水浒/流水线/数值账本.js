/**
 * 数值单一数据源。Map / CSV / 写作指令暗账都从这里同步。
 * 已写章以正文【】为准；正文没刷出的武力按铁律暗算，在 note 里标明。
 * 贴回新章若有摸尸/砸点：先改本文件对应章，再 node 流水线/_gen_panel_csv.js
 * 或再跑 _prep_claude.js（会顺带同步）。
 */
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const MAP_PATH = path.join(ROOT, '章节功能Map.md');
const CSV_PATH = path.join(ROOT, '章节数值表.csv');

const ATTR = { 智力: 82, 统帅: 20, 魅力: 35 };

const PRICE = {
  初品: { 入门: 10, 小成: 100, 大成: 500, 圆满: 1000 },
  中品: { 入门: 0, 小成: 2000, 大成: 3000, 圆满: 4000 },
  武力: {
    初品: { 入门: 1, 小成: 1, 大成: 1, 圆满: 2 },
    中品: { 入门: 2, 小成: 2, 大成: 2, 圆满: 3 },
    高品: { 入门: 3, 小成: 3, 大成: 3, 圆满: 4 },
    封存: 0,
    骑术: 0,
  },
};

/** @typedef {{
 *  ch: number|string,
 *  title: string,
 *  written: boolean,
 *  身份: string,
 *  delta: string,
 *  expEnd: number,
 *  wu: number,
 *  武学: string,
 *  特殊: string,
 *  本场: string,
 *  core?: string,
 *  sub?: string,
 *  ref?: string,
 *  note?: string,
 * }} ChRow */

const 身份_阳谷 = '武植（阳谷）';
const 身份_山 = '武植（桃花山号令）';

const 武学_刀小拳入 = '初品刀小成；初品拳入门';
const 武学_脱胎后 = '初品刀小成；初品拳圆满；中品拳入门';
const 武学_周通后 = '初品刀大成；初品拳圆满；中品拳入门';
const 武学_刀拳中满_枪未升 = '初品刀圆满；初品拳圆满；中品拳圆满；初品枪入门（未升）';
const 武学_枪封无骑 = '初品刀圆满；初品拳圆满；中品拳圆满；初品枪入门；中品枪封存';
const 武学_枪封骑入 = '初品刀圆满；初品拳圆满；中品拳圆满；初品枪入门；中品枪封存；初等骑术入门';
const 武学_今 = '初品刀圆满；初品拳圆满；中品拳圆满；初品枪圆满；中品枪入门；初等骑术圆满';
const 武学_骑中 = '初品刀圆满；初品拳圆满；中品拳圆满；初品枪圆满；中品枪入门；初等骑术圆满；中等骑术';
const 武学_双封 = '初品刀圆满；初品拳圆满；中品拳圆满；初品枪圆满；中品枪入门；初等骑术圆满；中等骑术；高品枪法·史氏神枪封存；高品骑术封存';
const 武学_兵后 = '初品刀圆满；初品拳圆满；中品拳圆满；初品枪圆满；中品枪入门；初等骑术圆满；中等骑术；高品枪法·史氏神枪封存；高品骑术封存；中品兵法·智多星兵法';
const 武学_枪大成 = '初品刀圆满；初品拳圆满；中品拳圆满；初品枪圆满；中品枪大成；初等骑术圆满；中等骑术；高品枪法·史氏神枪封存；高品骑术封存；中品兵法·智多星兵法';
const 武学_锤未入 = '初品刀圆满；初品拳圆满；中品拳圆满；初品枪圆满；中品枪大成；初等骑术圆满；中等骑术；高品枪法·史氏神枪封存；高品骑术封存；中品兵法·智多星兵法；初品流星锤未入门';
const 武学_中锤封 = '初品刀圆满；初品拳圆满；中品拳圆满；初品枪圆满；中品枪大成；初等骑术圆满；中等骑术；高品枪法·史氏神枪封存；高品骑术封存；中品兵法·智多星兵法；初品流星锤未入门；中品流星锤封存';
const 武学_双锤封 = '初品刀圆满；初品拳圆满；中品拳圆满；初品枪圆满；中品枪大成；初等骑术圆满；中等骑术；高品枪法·史氏神枪封存；高品骑术封存；中品兵法·智多星兵法；初品流星锤未入门；中品流星锤封存；高品流星锤封存';
const 武学_枪满高入 = '初品刀圆满；初品拳圆满；中品拳圆满；初品枪圆满；中品枪圆满；初等骑术圆满；中等骑术；高品枪法·史氏神枪入门；高品骑术封存；中品兵法·智多星兵法；初品流星锤未入门；中品流星锤封存；高品流星锤封存';
const 武学_锤满中入 = '初品刀圆满；初品拳圆满；中品拳圆满；初品枪圆满；中品枪圆满；初等骑术圆满；中等骑术；高品枪法·史氏神枪入门；高品骑术封存；中品兵法·智多星兵法；初品流星锤圆满；中品流星锤入门；高品流星锤封存';

const 特殊_虎 = '一虎之力';
const 特殊_宋后 = '一虎之力；御人之术；天生亲和';
const 特殊_今 = '二虎之力；御人之术；天生亲和';

/** @type {ChRow[]} */
const chapters = [
  { ch: 1, title: '穿越成武大', written: true, 身份: 身份_阳谷, delta: '摸虎→虎力丸；经验0', expEnd: 0, wu: 60, 武学: '无', 特殊: 特殊_虎, 本场: '献虎吃丸', core: '名场面', sub: '觉醒', ref: 'D献虎；C开局' },
  { ch: 2, title: '西门庆上门', written: true, 身份: 身份_阳谷, delta: '无', expEnd: 0, wu: 60, 武学: '无', 特殊: 特殊_虎, 本场: '叉竿上门', core: '人情', sub: '钩子', ref: 'D叉竿' },
  { ch: 3, title: '挨不住一拳', written: true, 身份: 身份_阳谷, delta: '西门折算+80', expEnd: 80, wu: 60, 武学: '无', 特殊: 特殊_虎, 本场: '杀西门', core: '斩恶', sub: '—', ref: 'B反杀' },
  { ch: 4, title: '替他们超度', written: true, 身份: 身份_阳谷, delta: '实战+10；摸尸+11；拳入门；刀入门；刀小成-100', expEnd: 1, wu: 63, 武学: 武学_刀小拳入, 特殊: 特殊_虎, 本场: '官兵跑路', core: '逃命', sub: '觉醒', ref: 'B路杀' },
  { ch: 5, title: '十字坡', written: true, 身份: 身份_阳谷, delta: '伙计+50；张青实战+50', expEnd: 101, wu: 63, 武学: 武学_刀小拳入, 特殊: 特殊_虎, 本场: '杀孙张（摸尸在6）', core: '黑店', sub: '斩恶', ref: 'D十字坡', note: '孙/张摸尸在第6章' },
  { ch: 6, title: '脱胎丸', written: true, 身份: 身份_阳谷, delta: '中品拳封存；张青+120；改命+1500；拳小/大/圆满-1600；中品解封入门', expEnd: 121, wu: 69, 武学: 武学_脱胎后, 特殊: 特殊_虎, 本场: '脱胎约190cm', core: '脱胎', sub: '斩恶', ref: 'C强化' },
  { ch: 7, title: '比二郎还高', written: true, 身份: 身份_阳谷, delta: '无', expEnd: 121, wu: 69, 武学: 武学_脱胎后, 特殊: 特殊_虎, 本场: '武松见脱胎', core: '脱胎', sub: '人情', ref: '—' },
  { ch: 8, title: '一虎之力', written: true, 身份: 身份_阳谷, delta: '无', expEnd: 121, wu: 69, 武学: 武学_脱胎后, 特殊: 特殊_虎, 本场: '试力赶路', core: '试刀', sub: '—', ref: '—' },
  { ch: 9, title: '中品拳脚', written: true, 身份: 身份_阳谷, delta: '无', expEnd: 121, wu: 69, 武学: 武学_脱胎后, 特殊: 特殊_虎, 本场: '中品拳已入门', core: '试刀', sub: '—', ref: '—', note: '技能名仍是拳法，章题用拳脚' },
  { ch: 10, title: '两只饭桶', written: true, 身份: 身份_山, delta: '周通+200', expEnd: 321, wu: 69, 武学: 武学_脱胎后, 特殊: 特殊_虎, 本场: '杀周通', core: '名场面', sub: '斩恶', ref: 'D周通抢亲' },
  { ch: 11, title: '请叫我寨主', written: true, 身份: 身份_山, delta: '实战+180；刀大成-500', expEnd: 1, wu: 70, 武学: 武学_周通后, 特殊: 特殊_虎, 本场: '坐大寨主', core: '夺寨', sub: '收编', ref: 'A占山快切' },
  { ch: '12a', title: '金莲你不是做梦', written: true, 身份: 身份_山, delta: '无', expEnd: 1, wu: 70, 武学: 武学_周通后, 特殊: 特殊_虎, 本场: '金莲见脱胎', core: '人情', sub: '—', ref: '—', note: '正文第一个第12章' },
  { ch: '12b', title: '武松战花荣', written: true, 身份: 身份_山, delta: '无', expEnd: 1, wu: 70, 武学: 武学_周通后, 特殊: 特殊_虎, 本场: '未分胜负', core: '大战', sub: '人情', ref: 'D花荣', note: '正文第二个第12章' },
  { ch: 13, title: '金莲管钱', written: true, 身份: 身份_山, delta: '无', expEnd: 1, wu: 70, 武学: 武学_周通后, 特殊: 特殊_虎, 本场: '金莲管账', core: '钩子', sub: '—', ref: '禁建设课' },
  { ch: 14, title: '海捕文书', written: true, 身份: 身份_山, delta: '无', expEnd: 1, wu: 70, 武学: 武学_周通后, 特殊: 特殊_虎, 本场: '上榜', core: '钩子', sub: '—', ref: '—' },
  { ch: 15, title: '当寨主真他娘的费钱', written: true, 身份: 身份_山, delta: '无', expEnd: 1, wu: 70, 武学: 武学_周通后, 特殊: 特殊_虎, 本场: '金莲算账', core: '钩子', sub: '—', ref: '禁建设课' },
  { ch: 16, title: '英雄醉', written: true, 身份: 身份_山, delta: '无', expEnd: 1, wu: 70, 武学: 武学_周通后, 特殊: 特殊_虎, 本场: '英雄醉', core: '名场面', sub: '—', ref: '禁卖酒课' },
  { ch: 17, title: '桃花山新规矩', written: true, 身份: 身份_山, delta: '无', expEnd: 1, wu: 70, 武学: 武学_周通后, 特殊: 特殊_虎, 本场: '三条底线', core: '钩子', sub: '—', ref: '禁山规课' },
  { ch: 18, title: '二龙山呢', written: true, 身份: 身份_山, delta: '无', expEnd: 1, wu: 70, 武学: 武学_周通后, 特殊: 特殊_虎, 本场: '下山寻鲁杨', core: '钩子', sub: '—', ref: '—' },
  { ch: 19, title: '敢让我诏安', written: true, 身份: 身份_山, delta: '无（摸尸在20）', expEnd: 1, wu: 70, 武学: 武学_周通后, 特殊: 特殊_虎, 本场: '斩宋江', core: '斩恶', sub: '名场面', ref: 'B宰宋江', note: '章题照正文「诏安」' },
  { ch: 20, title: '宋江大礼包', written: true, 身份: 身份_山, delta: '御人之术/天生亲和；命运奖+10000；虎力丸×1未服', expEnd: 10001, wu: 70, 武学: 武学_周通后, 特殊: 特殊_宋后, 本场: '摸宋江', core: '斩恶', sub: '觉醒', ref: 'B宰宋江' },
  { ch: 21, title: '二虎之力', written: true, 身份: 身份_山, delta: '二虎；中品拳圆满-9000；刀圆满-1000；喽啰+9；获初品枪入门未升', expEnd: 10, wu: 79, 武学: 武学_刀拳中满_枪未升, 特殊: 特殊_今, 本场: '清风掏心', core: '斩恶', sub: '试刀', ref: 'D清风掏心', note: '正文写出武力【79】。初品枪入门按铁律应+1未写出，暗账仍79，第31章补进86。' },
  { ch: 22, title: '镇三山，他镇得住谁？', written: true, 身份: 身份_山, delta: '中品枪封存。王英已死', expEnd: 10, wu: 79, 武学: 武学_枪封无骑, 特殊: 特殊_今, 本场: '并清风', core: '收编', sub: '斩恶', ref: 'D镇三山', note: '封存不加武力。骑术第23章才得。' },
  { ch: 23, title: '须有名头', written: true, 身份: 身份_山, delta: '初等骑术入门', expEnd: 10, wu: 79, 武学: 武学_枪封骑入, 特殊: 特殊_今, 本场: '劫囚车擒黄信', core: '大战', sub: '收编', ref: 'D镇三山', note: '骑术不加武力。' },
  { ch: 24, title: '再超度一次', written: true, 身份: 身份_山, delta: '刘高折算+50', expEnd: 60, wu: 79, 武学: 武学_枪封骑入, 特殊: 特殊_今, 本场: '花荣射刘高', core: '斩恶', sub: '—', ref: 'D花荣' },
  { ch: 25, title: '花荣上山', written: true, 身份: 身份_山, delta: '无', expEnd: 60, wu: 79, 武学: 武学_枪封骑入, 特殊: 特殊_今, 本场: '花荣上山', core: '收编', sub: '—', ref: 'D花荣' },
  { ch: 26, title: '秦明来了', written: true, 身份: 身份_山, delta: '无结算。鲁杨上山', expEnd: 60, wu: 79, 武学: 武学_枪封骑入, 特殊: 特殊_今, 本场: '秦明来剿；鲁杨到', core: '大战', sub: '收编', ref: 'D秦明；D二龙' },
  { ch: 27, title: '青州三山总图', written: true, 身份: 身份_山, delta: '无结算', expEnd: 60, wu: 79, 武学: 武学_枪封骑入, 特殊: 特殊_今, 本场: '残片合总图', core: '大战', sub: '—', ref: '—' },
  { ch: 28, title: '口袋等秦明', written: true, 身份: 身份_山, delta: '无结算', expEnd: 60, wu: 79, 武学: 武学_枪封骑入, 特殊: 特殊_今, 本场: '口袋', core: '大战', sub: '钩子', ref: 'D秦明' },
  { ch: 29, title: '四个打一个', written: true, 身份: 身份_山, delta: '无结算', expEnd: 60, wu: 79, 武学: 武学_枪封骑入, 特殊: 特殊_今, 本场: '生擒秦明', core: '大战', sub: '—', ref: 'D秦明' },
  { ch: 30, title: '这回赚大了', written: true, 身份: 身份_山, delta: '战场摸尸+4280（含小头目零星）', expEnd: 4340, wu: 79, 武学: 武学_枪封骑入, 特殊: 特殊_今, 本场: '超度官军', core: '大战', sub: '觉醒', ref: '—', note: '60+4280=4340。砸点在第31章。' },
  { ch: 31, title: '不捧也不压', written: true, 身份: 身份_山, delta: '骑术小/大/圆满-1600；初品枪小/大/圆满-1600；中品枪解封入门0', expEnd: 1140, wu: 86, 武学: 武学_今, 特殊: 特殊_今, 本场: '秦明不跪；砸枪骑', core: '收编', sub: '觉醒', ref: 'D秦明', note: '正文只写出经验1140，未再刷【武力】。暗账：79+初品枪入门补1+小成1+大成1+圆满2+中品枪入门2=86。骑术不加武力。中品解封入门不花钱。' },
  { ch: 32, title: '放他们回去', written: true, 身份: 身份_山, delta: '无', expEnd: 1140, wu: 86, 武学: 武学_今, 特殊: 特殊_今, 本场: '秦明黄信先回', core: '收编', sub: '—', ref: 'D秦明' },
  { ch: 33, title: '去桃花山', written: true, 身份: 身份_山, delta: '无', expEnd: 1140, wu: 86, 武学: 武学_今, 特殊: 特殊_今, 本场: '回山议事', core: '钩子', sub: '—', ref: '—' },
  { ch: 34, title: '三山是一家', written: true, 身份: 身份_山, delta: '无', expEnd: 1140, wu: 86, 武学: 武学_今, 特殊: 特殊_今, 本场: '秦明黄信入伙；往少华', core: '收编', sub: '钩子', ref: 'D少华' },
  { ch: 35, title: '少华山', written: true, 身份: 身份_山, delta: '无', expEnd: 1140, wu: 86, 武学: 武学_今, 特殊: 特殊_今, 本场: '到少华', core: '大战', sub: '钩子', ref: 'D少华' },
  { ch: 36, title: '少华山被围', written: true, 身份: 身份_山, delta: '无', expEnd: 1140, wu: 86, 武学: 武学_今, 特殊: 特殊_今, 本场: '史进在华州牢', core: '大战', sub: '钩子', ref: 'D华州' },
  { ch: 37, title: '先杀进去', written: true, 身份: 身份_山, delta: '无', expEnd: 1140, wu: 86, 武学: 武学_今, 特殊: 特殊_今, 本场: '西路一队；南门主力', core: '大战', sub: '钩子', ref: 'D少华' },
  { ch: 38, title: '守住攻势', written: true, 身份: 身份_山, delta: '无结算', expEnd: 1140, wu: 86, 武学: 武学_今, 特殊: 特殊_今, 本场: '守南门', core: '大战', sub: '—', ref: 'D少华' },
  { ch: 39, title: '俺去叫人了', written: true, 身份: 身份_山, delta: '无结算', expEnd: 1140, wu: 86, 武学: 武学_今, 特殊: 特殊_今, 本场: '调花荣黄信', core: '大战', sub: '钩子', ref: 'D少华' },
  { ch: 40, title: '援军来了', written: true, 身份: 身份_山, delta: '无结算', expEnd: 1140, wu: 86, 武学: 武学_今, 特殊: 特殊_今, 本场: '花荣黄信到', core: '大战', sub: '钩子', ref: 'D少华' },
  { ch: 41, title: '史进接住', written: true, 身份: 身份_山, delta: '战场摸尸+1280；未砸枪', expEnd: 2420, wu: 86, 武学: 武学_今, 特殊: 特殊_今, 本场: '救出史进；杀韩彪', core: '大战', sub: '钩子', ref: 'D华州', note: '够中品枪小成2000，正文未砸。贺太守逃、华州闭门。' },
  { ch: 42, title: '合并少华山', written: true, 身份: 身份_山, delta: '并入系统奖+2000', expEnd: 4420, wu: 86, 武学: 武学_今, 特殊: 特殊_今, 本场: '朱武军师', core: '收编', sub: '钩子', ref: 'A并山', note: '正文【当前经验值：4420】。未砸枪。史进朱武陈达杨春留少华。武松杨志花荣黄信先返。' },
  { ch: 43, title: '九寰龙孙安', written: true, 身份: 身份_山, delta: '无', expEnd: 4420, wu: 86, 武学: 武学_今, 特殊: 特殊_今, 本场: '救孙安开打', core: '大战', sub: '钩子', ref: 'A追杀', note: '章题照正文「九寰龙」。史进不在场。' },
  { ch: 44, title: '大斧縻貹', written: true, 身份: 身份_山, delta: '无', expEnd: 4420, wu: 86, 武学: 武学_今, 特殊: 特殊_今, 本场: '縻貹杀入', core: '大战', sub: '钩子', ref: 'A追杀' },
  { ch: 45, title: '双雄入伙', written: true, 身份: 身份_山, delta: '无（邓元庆待摸）', expEnd: 4420, wu: 86, 武学: 武学_今, 特殊: 特殊_今, 本场: '孙安縻貹入伙；邓元庆死', core: '收编', sub: '钩子', ref: 'A追杀', note: '邓元庆死未超度；第46章摸。' },
  { ch: 46, title: '军师到了', written: true, 身份: 身份_山, delta: '邓元庆选中等骑术；经验不变', expEnd: 4420, wu: 86, 武学: 武学_骑中, 特殊: 特殊_今, 本场: '超度邓；朱武到任定调取梁山', core: '觉醒', sub: '钩子', ref: 'D曾头前；A定调', note: '骑术不加武力。章题照正文。未砸枪。' },
  { ch: 47, title: '机会来了', written: true, 身份: 身份_山, delta: '无', expEnd: 4420, wu: 86, 武学: 武学_骑中, 特殊: 特殊_今, 本场: '郑天寿报曾头；起兵借战场', core: '钩子', sub: '—', ref: 'D曾头', note: '秦明/黄信/李忠/燕顺留守。带武松鲁杨花朱孙縻+200精壮。' },
  { ch: 48, title: '三家撞在一起', written: true, 身份: 身份_山, delta: '无', expEnd: 4420, wu: 86, 武学: 武学_骑中, 特殊: 特殊_今, 本场: '赶到曾头；吴用在；晁盖中箭', core: '大战', sub: '钩子', ref: 'D夜打曾头', note: '史文恭点名未露面。花荣后路；武植带武松鲁孙縻冲进。林冲未出场。' },
  { ch: 49, title: '天王遗言', written: true, 身份: 身份_山, delta: '无', expEnd: 4420, wu: 86, 武学: 武学_骑中, 特殊: 特殊_今, 本场: '救晁盖；毒发死；遗言谁捉史文恭谁主梁山', core: '名场面', sub: '钩子', ref: 'D晁盖中箭' },
  { ch: 50, title: '史文恭出马', written: true, 身份: 身份_山, delta: '无', expEnd: 4420, wu: 86, 武学: 武学_骑中, 特殊: 特殊_今, 本场: '史文恭骑照夜玉狮子碾压；对上武植', core: '大战', sub: '钩子', ref: 'D曾头', note: '未斩完。' },
  { ch: 51, title: '围殴史文恭', written: true, 身份: 身份_山, delta: '无', expEnd: 4420, wu: 86, 武学: 武学_骑中, 特殊: 特殊_今, 本场: '围殴逼下马', core: '大战', sub: '钩子', ref: 'D曾头' },
  { ch: 52, title: '尝尝我铁拳', written: true, 身份: 身份_山, delta: '无', expEnd: 4420, wu: 86, 武学: 武学_骑中, 特殊: 特殊_今, 本场: '近身铁拳；武松架刀后颈', core: '大战', sub: '钩子', ref: '—' },
  { ch: 53, title: '靠史文恭发财', written: true, 身份: 身份_山, delta: '选高品枪封存；宝马契高品骑术封存', expEnd: 4420, wu: 86, 武学: 武学_双封, 特殊: 特殊_今, 本场: '斩史文恭；摸尸；夺照夜玉狮子', core: '斩恶', sub: '钩子', ref: 'D活捉史文恭改杀', note: '封存不加武力。回梁山再说。' },
  { ch: 54, title: '这梁山，我坐了', written: true, 身份: '武植（梁山泊主）', delta: '无（正文未写座梁奖）', expEnd: 4420, wu: 86, 武学: 武学_双封, 特殊: 特殊_今, 本场: '据遗言强占；阮氏不服', core: '夺寨', sub: '钩子', ref: 'A强占', note: '正文无+10000、无砸点。武力仍暗账86。' },
  { ch: 55, title: '贫道观你气运不错', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 4420, wu: 86, 武学: 武学_双封, 特殊: 特殊_今, 本场: '公孙认主；吴用打听林冲', core: '收编', sub: '钩子', ref: '—' },
  { ch: 56, title: '你的休书我截下了', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 4420, wu: 86, 武学: 武学_双封, 特殊: 特殊_今, 本场: '夜告林冲娘子活着', core: '人情', sub: '钩子', ref: '—' },
  { ch: '57a', title: '再火并一次？', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 4420, wu: 86, 武学: 武学_双封, 特殊: 特殊_今, 本场: '吴用教唆；林冲拆穿', core: '大战', sub: '钩子', ref: 'D火并反用', note: '正文第一个第57章。' },
  { ch: '57b', title: '拒绝火并', written: true, 身份: '武植（梁山泊主）', delta: '无（摸在58）', expEnd: 4420, wu: 86, 武学: 武学_双封, 特殊: 特殊_今, 本场: '林冲拒火并；斩吴用', core: '斩恶', sub: '钩子', ref: 'D火并反用', note: '正文第二个第57章。' },
  { ch: 58, title: '智多星兵法', written: true, 身份: '武植（梁山泊主）', delta: '选中品兵法；智力+2→82', expEnd: 4420, wu: 86, 武学: 武学_兵后, 特殊: 特殊_今, 本场: '摸吴用；朱武正公孙副', core: '觉醒', sub: '钩子', ref: '—' },
  { ch: 59, title: '搬家倒梁山', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 4420, wu: 86, 武学: 武学_兵后, 特殊: 特殊_今, 本场: '主力入泊约六千', core: '收编', sub: '钩子', ref: 'A并山' },
  { ch: 60, title: '林娘子', written: true, 身份: '武植（梁山泊主）', delta: '偏移警告；无经验', expEnd: 4420, wu: 86, 武学: 武学_兵后, 特殊: 特殊_今, 本场: '见林娘子活着', core: '人情', sub: '钩子', ref: 'A救林家' },
  { ch: 61, title: '花和尚出嫁', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 4420, wu: 86, 武学: 武学_兵后, 特殊: 特殊_今, 本场: '鲁智深扮新娘', core: '名场面', sub: '钩子', ref: 'A东京' },
  { ch: 62, title: '以后都不喜欢女人了', written: true, 身份: '武植（梁山泊主）', delta: '阉高衙内未杀无摸尸', expEnd: 4420, wu: 86, 武学: 武学_兵后, 特殊: 特殊_今, 本场: '林冲阉高衙内', core: '斩恶', sub: '钩子', ref: 'A废衙内改阉' },
  { ch: '63a', title: '东京出不去', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 4420, wu: 86, 武学: 武学_兵后, 特殊: 特殊_今, 本场: '高府封搜', core: '逃命', sub: '钩子', ref: '—', note: '正文第一个第63章。无第64章。' },
  { ch: '63b', title: '还是杀出去容易', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 4420, wu: 86, 武学: 武学_兵后, 特殊: 特殊_今, 本场: '秽物车出城遇追', core: '逃命', sub: '钩子', ref: '—', note: '正文第二个第63章。' },
  { ch: 65, title: '逃出生天', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 4420, wu: 86, 武学: 武学_兵后, 特殊: 特殊_今, 本场: '冲北门', core: '逃命', sub: '钩子', ref: '—' },
  { ch: 66, title: '豹子头这口气', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 4420, wu: 86, 武学: 武学_兵后, 特殊: 特殊_今, 本场: '断后回梁；卞祥借兵信', core: '钩子', sub: '—', ref: '—' },
  { ch: 67, title: '谣言猛于虎啊', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 4420, wu: 86, 武学: 武学_兵后, 特殊: 特殊_今, 本场: '不借兵；带五百北上', core: '钩子', sub: '—', ref: '—' },
  { ch: 68, title: '就是有点费兵器', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 4420, wu: 86, 武学: 武学_兵后, 特殊: 特殊_今, 本场: '见卞祥比武', core: '大战', sub: '钩子', ref: 'A卞祥' },
  { ch: 69, title: '是你们自己送上门的', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 4420, wu: 86, 武学: 武学_兵后, 特殊: 特殊_今, 本场: '佯败诱敌', core: '大战', sub: '钩子', ref: '—' },
  { ch: 70, title: '去你家串个门', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 4420, wu: 86, 武学: 武学_兵后, 特殊: 特殊_今, 本场: '林中吃四百', core: '大战', sub: '钩子', ref: '—' },
  { ch: 71, title: '黑夜乱杀', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 4420, wu: 86, 武学: 武学_兵后, 特殊: 特殊_今, 本场: '骗门夜袭', core: '大战', sub: '钩子', ref: '—' },
  { ch: 72, title: '每次都带人回去', written: true, 身份: '武植（梁山泊主）', delta: '官军+10；卞祥+1000；中品枪小成-2000、大成-3000', expEnd: 430, wu: 90, 武学: 武学_枪大成, 特殊: 特殊_今, 本场: '破官寨；卞祥入伙；砸枪', core: '收编', sub: '觉醒', ref: 'A卞祥', note: '4420+10+1000=5430，再-5000=430。武力86+2+2=90。高品仍封存。骑术兵法不砸。' },
  { ch: 73, title: '汤阴岳飞', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 430, wu: 90, 武学: 武学_枪大成, 特殊: 特殊_今, 本场: '四骑看岳飞；不收编', core: '钩子', sub: '—', ref: '岳飞种籽' },
  { ch: 74, title: '好一个帅才', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 430, wu: 90, 武学: 武学_枪大成, 特殊: 特殊_今, 本场: '看岳飞用兵', core: '名场面', sub: '钩子', ref: '岳飞种籽' },
  { ch: 75, title: '原来是师兄弟', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 430, wu: 90, 武学: 武学_枪大成, 特殊: 特殊_今, 本场: '林冲岳飞认师兄弟', core: '人情', sub: '钩子', ref: '周侗', note: '相遇才开始。未收岳飞。' },
  { ch: 76, title: '离汤阴遇时迁', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 430, wu: 90, 武学: 武学_枪大成, 特殊: 特殊_今, 本场: '收束岳飞；遇时迁', core: '钩子', sub: '—', ref: '—', note: '不收岳飞。' },
  { ch: 77, title: '祝家店被困', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 430, wu: 90, 武学: 武学_枪大成, 特殊: 特殊_今, 本场: '时迁被捉；杨雄石秀被困', core: '钩子', sub: '—', ref: 'D偷鸡' },
  { ch: 78, title: '求援被拒', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 430, wu: 90, 武学: 武学_枪大成, 特殊: 特殊_今, 本场: '李应书信被拒', core: '钩子', sub: '—', ref: 'D杜兴' },
  { ch: 79, title: '三打是不是多了', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 430, wu: 90, 武学: 武学_枪大成, 特殊: 特殊_今, 本场: '三千人进冈，盘陀路绕圈', core: '大战', sub: '钩子', ref: 'D盘陀路', note: '没到庄门。朱武公孙秦明留守。' },
  { ch: 80, title: '庄子好难进', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 430, wu: 90, 武学: 武学_枪大成, 特殊: 特殊_今, 本场: '找路，仍未稳打上门', core: '大战', sub: '钩子', ref: 'D盘陀路', note: '无摸尸。' },
  { ch: 81, title: '鸡贼的栾廷玉', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 430, wu: 90, 武学: 武学_枪大成, 特殊: 特殊_今, 本场: '摸到庄门壕沟；栾廷玉不恋战；收兵', core: '大战', sub: '钩子', ref: 'D一打', note: '算第一打。时迁未救。无摸尸。' },
  { ch: 82, title: '今天算拔钉子', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 430, wu: 90, 武学: 武学_枪大成, 特殊: 特殊_今, 本场: '拔祝家外围小寨', core: '大战', sub: '钩子', ref: '—', note: '无摸尸。' },
  { ch: 83, title: '扈家庄杀到', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 430, wu: 90, 武学: 武学_枪大成, 特殊: 特殊_今, 本场: '西路接仗；扈三娘出场未擒', core: '大战', sub: '钩子', ref: 'D一丈青', note: '章题扈家庄。叙述多用顾家庄。女将已称扈三娘。' },
  { ch: 84, title: '小心扈三娘', written: true, 身份: '武植（梁山泊主）', delta: '摸尸+18；获初品流星锤未入门', expEnd: 448, wu: 90, 武学: 武学_锤未入, 特殊: 特殊_今, 本场: '武植对扈三娘几合；她盯上石秀', core: '大战', sub: '钩子', ref: 'D一丈青', note: '未入门不加武力。' },
  { ch: 85, title: '掠走石秀', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 448, wu: 90, 武学: 武学_锤未入, 特殊: 特殊_今, 本场: '扈三娘生擒石秀；武松没赶上', core: '大战', sub: '钩子', ref: 'D一丈青' },
  { ch: 86, title: '让二郎试试', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 448, wu: 90, 武学: 武学_锤未入, 特殊: 特殊_今, 本场: '武松打满未擒；石秀仍在她那边', core: '大战', sub: '钩子', ref: '—' },
  { ch: 87, title: '二郎擒三娘', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 448, wu: 90, 武学: 武学_锤未入, 特殊: 特殊_今, 本场: '武松生擒扈三娘；未许配', core: '大战', sub: '钩子', ref: '—' },
  { ch: 88, title: '我来看着她', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 448, wu: 90, 武学: 武学_锤未入, 特殊: 特殊_今, 本场: '武松看守；做事对白；不色情', core: '人情', sub: '钩子', ref: '—' },
  { ch: 89, title: '给你们定个亲', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 448, wu: 90, 武学: 武学_锤未入, 特殊: 特殊_今, 本场: '许配武松；换回石秀；庄未降', core: '收编', sub: '钩子', ref: '—' },
  { ch: 90, title: '再攻扈家庄', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 448, wu: 90, 武学: 武学_锤未入, 特殊: 特殊_今, 本场: '再攻未下', core: '大战', sub: '钩子', ref: '—' },
  { ch: 91, title: '再交点学费', written: true, 身份: '武植（梁山泊主）', delta: '再攻摸尸+480', expEnd: 928, wu: 90, 武学: 武学_锤未入, 特殊: 特殊_今, 本场: '门外硬仗；庄未在本章拿下', core: '大战', sub: '钩子', ref: 'D扈成降', note: '448+480=928。拿下在第92章。' },
  { ch: 92, title: '拿下扈家庄', written: true, 身份: '武植（梁山泊主）', delta: '拿下摸尸+800；不发+20000', expEnd: 1728, wu: 90, 武学: 武学_锤未入, 特殊: 特殊_今, 本场: '拿下；扈家人活；时迁仍在祝家', core: '大战', sub: '钩子', ref: 'D扈成降', note: '928+800=1728。' },
  { ch: 93, title: '登州杀出', written: true, 身份: '武植（梁山泊主）', delta: '无（武植不在登州）', expEnd: 1728, wu: 90, 武学: 武学_锤未入, 特殊: 特殊_今, 本场: '猎虎劫牢到梁山', core: '收编', sub: '—', ref: 'D登州', note: '顾大嫂不是扈三娘。' },
  { ch: 94, title: '再打祝家庄', written: true, 身份: '武植（梁山泊主）', delta: '摸尸+400', expEnd: 2128, wu: 90, 武学: 武学_锤未入, 特殊: 特殊_今, 本场: '转打正门', core: '大战', sub: '钩子', ref: 'D二打' },
  { ch: 95, title: '孙立献策', written: true, 身份: '武植（梁山泊主）', delta: '摸尸+400', expEnd: 2528, wu: 90, 武学: 武学_锤未入, 特殊: 特殊_今, 本场: '孙立献假官军', core: '大战', sub: '钩子', ref: 'D孙立' },
  { ch: 96, title: '内鬼进城', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 2528, wu: 90, 武学: 武学_锤未入, 特殊: 特殊_今, 本场: '假官军进庄', core: '大战', sub: '钩子', ref: 'D孙立' },
  { ch: 97, title: '杀进庄中', written: true, 身份: '武植（梁山泊主）', delta: '摸尸+400', expEnd: 2928, wu: 90, 武学: 武学_锤未入, 特殊: 特殊_今, 本场: '开门杀入', core: '大战', sub: '钩子', ref: 'D三打' },
  { ch: 98, title: '鸡好吃不', written: true, 身份: '武植（梁山泊主）', delta: '祝龙+200；士兵+400', expEnd: 3528, wu: 90, 武学: 武学_锤未入, 特殊: 特殊_今, 本场: '救出时迁；祝龙死', core: '大战', sub: '钩子', ref: '—' },
  { ch: 99, title: '祝虎拦路', written: true, 身份: '武植（梁山泊主）', delta: '祝虎+200；士兵+400', expEnd: 4128, wu: 90, 武学: 武学_锤未入, 特殊: 特殊_今, 本场: '祝虎死', core: '大战', sub: '钩子', ref: '—' },
  { ch: 100, title: '祝彪出锤', written: true, 身份: '武植（梁山泊主）', delta: '选中品流星锤封存；士兵+400', expEnd: 4528, wu: 90, 武学: 武学_中锤封, 特殊: 特殊_今, 本场: '祝彪死', core: '大战', sub: '觉醒', ref: '—' },
  { ch: 101, title: '就是要以多欺少', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 4528, wu: 90, 武学: 武学_中锤封, 特殊: 特殊_今, 本场: '围打栾廷玉', core: '大战', sub: '钩子', ref: '—' },
  { ch: 102, title: '高品流星锤', written: true, 身份: '武植（梁山泊主）', delta: '选高品流星锤封存；士兵+400', expEnd: 4928, wu: 90, 武学: 武学_双锤封, 特殊: 特殊_今, 本场: '栾廷玉死', core: '大战', sub: '觉醒', ref: '—' },
  { ch: 103, title: '祝朝奉死', written: true, 身份: '武植（梁山泊主）', delta: '祝朝奉+200；士兵+400', expEnd: 5528, wu: 90, 武学: 武学_双锤封, 特殊: 特殊_今, 本场: '祝家庄落到手里', core: '大战', sub: '钩子', ref: '—', note: '不发+20000。' },
  { ch: 104, title: '李应闭门', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 5528, wu: 90, 武学: 武学_双锤封, 特殊: 特殊_今, 本场: '上门被拒', core: '钩子', sub: '—', ref: 'D李应' },
  { ch: 105, title: '三庄齐', written: true, 身份: '武植（梁山泊主）', delta: '知府军+400；命运奖+20000；中品枪圆满-4000；高品枪解封入门', expEnd: 21928, wu: 96, 武学: 武学_枪满高入, 特殊: 特殊_今, 本场: '李应归附；砸枪', core: '收编', sub: '觉醒', ref: '—', note: '5528+400+20000=25928，-4000=21928。武力90+3+3=96。锤不砸。' },
  { ch: 106, title: '那只鸡值多少', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 21928, wu: 96, 武学: 武学_枪满高入, 特殊: 特殊_今, 本场: '回梁山', core: '人情', sub: '钩子', ref: '—' },
  { ch: 107, title: '还是问朱武吧', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 21928, wu: 96, 武学: 武学_枪满高入, 特殊: 特殊_今, 本场: '明日武松成亲', core: '人情', sub: '钩子', ref: '—' },
  { ch: 108, title: '明日成亲', written: true, 身份: '武植（梁山泊主）', delta: '无。柴进酒银三句', expEnd: 21928, wu: 96, 武学: 武学_枪满高入, 特殊: 特殊_今, 本场: '成亲；下山请徐宁', core: '钩子', sub: '人情', ref: '—' },
  { ch: 109, title: '金枪班空了', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 21928, wu: 96, 武学: 武学_枪满高入, 特殊: 特殊_今, 本场: '徐宁不在东京', core: '钩子', sub: '—', ref: '—' },
  { ch: 110, title: '宁振被陷', written: true, 身份: '武植（梁山泊主）', delta: '无', expEnd: 21928, wu: 96, 武学: 武学_枪满高入, 特殊: 特殊_今, 本场: '宁振未救出', core: '钩子', sub: '—', ref: '—' },
  { ch: 114, title: '铁环炸开', written: true, 身份: '武植（梁山泊主）', delta: '士兵+400', expEnd: 22328, wu: 96, 武学: 武学_枪满高入, 特殊: 特殊_今, 本场: '铁环散；呼延灼未降', core: '大战', sub: '钩子', ref: '—', note: '正文缺111–113标号。暗账按第114章摸尸接21928。' },
  { ch: 115, title: '双鞭入伙', written: true, 身份: '武植（梁山泊主）', delta: '士兵+400。活口不摸', expEnd: 22728, wu: 96, 武学: 武学_枪满高入, 特殊: 特殊_今, 本场: '呼延灼不跪入伙', core: '收编', sub: '钩子', ref: '—' },
  { ch: 116, title: '锤先圆满', written: true, 身份: '武植（梁山泊主）', delta: '初品锤入门至圆满-1610；中品锤解封入门', expEnd: 22318, wu: 96, 武学: 武学_锤满中入, 特殊: 特殊_今, 本场: '孔氏并；钩高唐', core: '觉醒', sub: '钩子', ref: '—', note: '22728-1610=21118，正文系统写22318，以【】为准。锤不加武力。' },
];

function chNum(ch) {
  if (typeof ch === 'number') return ch;
  const m = String(ch).match(/^(\d+)/);
  return m ? +m[1] : 0;
}

function lastWrittenRow() {
  const w = chapters.filter((r) => r.written);
  return w[w.length - 1];
}

function rowByCh(ch) {
  return chapters.find((r) => r.ch === ch || r.ch === String(ch)) || null;
}

function snapshotAt(ch) {
  const n = +ch;
  let best = null;
  for (const r of chapters) {
    if (!r.written) continue;
    if (chNum(r.ch) <= n) best = r;
  }
  return best || lastWrittenRow();
}

function nextSpend(row) {
  const have = row.expEnd;
  const 武学 = row.武学 || '';
  if (武学.includes('中品枪大成') && !武学.includes('中品枪圆满')) {
    const cost = PRICE.中品.圆满;
    return {
      项: '中品枪法 大成→圆满',
      要: cost,
      有: have,
      差: Math.max(0, cost - have),
      禁砸: have < cost,
    };
  }
  return {
    项: '高品枪法 入门→小成',
    要: '未定价',
    有: have,
    差: '—',
    禁砸: true,
  };
}

const PLAN_TITLES = {
  108: '明日成亲',
  109: '金枪班空了',
  110: '宁振被陷',
  111: '炮手入伙',
  112: '连环马到了',
  113: '拒马与炮',
  114: '铁环炸开',
  115: '双鞭入伙',
  116: '锤先圆满',
  117: '兵临高唐',
  118: '黑气压阵',
  119: '护不护百姓',
  120: '破了这阵风',
  121: '神兵入寨',
  122: '城门还关着',
  123: '放他去求救',
  124: '两路尘土',
  125: '回不了城',
  126: '小路截住',
  127: '斩高廉',
  128: '枯井',
  129: '自己人上山',
  130: '高俅知道了',
  131: '往大名',
};

/** 待写章预定收支。planRange 会叠到章末经验上。add 相对上一章，不是相对第78章。 */
const PLAN_EXP = {
  108: { add: 0, delta: '成亲半章，下山请徐宁。无摸尸。不砸高品枪。经验21928，武力96。盗甲作废。' },
  109: { add: 0, delta: '东京徐宁不在。无摸尸。不砸枪。' },
  110: { add: 0, delta: '遇宁振被陷。本章未救出则无摸尸。不砸枪。' },
  111: { add: 400, delta: '劫牢救宁振。士兵约50具×8=+400。宁振活口不摸。入伙不跪。不砸高品枪。武力仍96。' },
  112: { add: 400, delta: '呼延灼连环马先吃亏。摸敌尸约50具×8=+400。不破阵。不杀呼延灼。不砸高品枪。武力仍96。' },
  113: { add: 400, delta: '炮+拒马开始破阵。摸尸约50具×8=+400。呼延灼未降未死。不砸高品枪。武力仍96。' },
  114: { add: 400, delta: '炮拒马再压。摸尸约50具×8=+400。韩滔或彭玘可擒。呼延灼未降。不砸高品枪。武力仍96。' },
  115: { add: 400, delta: '呼延灼说降不跪。士兵约50具×8=+400。活口不摸。不砸高品枪。武力仍96。' },
  116: { add: -1610, delta: '白虎山孔氏半段并入。无摸尸或忽略。初品流星锤入门至圆满-1610，中品锤解封入门。锤不加武力。经验22318，武力96。钩高唐。' },
  117: { add: 400, delta: '兵临高唐叫阵。斩小将/士兵约50具×8=+400。不破城。不救井。不砸锤。武力仍96。' },
  118: { add: 400, delta: '高廉妖法+神兵。先锋吃亏写开。摸敌尸约50具×8=+400。不破法。不斩高廉。不砸锤。武力仍96。' },
  119: { add: 0, delta: '请公孙胜「护不护百姓」。本章应口，不破城。无摸尸。不砸中品锤。不砸高品枪。经验23118，武力96。' },
  120: { add: 400, delta: '公孙破法写开。摸尸约50具×8=+400。高廉退城未死。不砸锤。武力仍96。' },
  121: { add: 400, delta: '神兵夜袭。写开。摸尸约50具×8=+400。高廉逃回。不破城。不砸锤。武力仍96。' },
  122: { add: 400, delta: '四面围城。摸尸约50具×8=+400。城门未开。不斩高廉。不砸中品锤。武力仍96。' },
  123: { add: 0, delta: '放高廉差人求救。无摸尸。不斩高廉。不砸锤。经验24318，武力96。' },
  124: { add: 0, delta: '假救兵诱高廉出门。写开。无摸尸。不破城。不斩高廉。武力仍96。' },
  125: { add: 0, delta: '高廉回不了城。不斩。不救井。无摸尸。不砸中品锤。经验24318，武力96。' },
  126: { add: 0, delta: '小路截高廉。写开。不斩。无摸尸。不砸锤。经验24318，武力96。' },
  127: { add: -9000, delta: '斩高廉。无士兵+400。中品锤小成大成圆满-9000，高品锤解封入门。锤不加武力。经验15318，武力96。高廉邪法不收。' },
  128: { add: 0, delta: '枯井救柴进。活口不摸。无+400。不砸枪。经验15318，武力96。' },
  129: { add: 0, delta: '柴进入伙不跪。无摸尸。不砸枪。经验15318，武力96。' },
  130: { add: 0, delta: '高俅闻高廉死。无摸尸。不砸枪。经验15318，武力96。' },
  131: { add: 0, delta: '钩大名/徐宁。无摸尸。不砸枪。经验15318，武力96。' },
};

function makePlanRow(ch, base, title, runningExp) {
  const extra = PLAN_EXP[ch];
  const expEnd = runningExp != null ? runningExp : base.expEnd + (extra ? extra.add : 0);
  const delta = extra
    ? extra.delta
    : `计划：承接上一章末。摸尸未发生则经验${expEnd}/武力${base.wu}/功法不变。有名头目摸尸另计。`;
  const fake = { expEnd };
  const sp = nextSpend(fake);
  return {
    ch,
    title: title || `待写`,
    written: false,
    身份: base.身份,
    delta,
    expEnd,
    wu: base.wu,
    武学: base.武学,
    特殊: base.特殊,
    本场: '待写',
    core: '待写',
    sub: '—',
    ref: '—',
    note: extra
      ? `并入奖后${expEnd}。下一门槛${sp.项}，非必须。`
      : sp.禁砸
        ? `${sp.项}要${sp.要}，差${sp.差}，本段不砸。`
        : `够砸${sp.项}（要${sp.要}，有${sp.有}），非必须。`,
  };
}

function planRange(from, to) {
  const base = lastWrittenRow();
  let running = base.expEnd;
  const start = chNum(base.ch) + 1;
  for (let ch = start; ch < from; ch++) {
    const extra = PLAN_EXP[ch];
    if (extra && extra.add) running += extra.add;
  }
  const rows = [];
  for (let ch = from; ch <= to; ch++) {
    const exist = rowByCh(ch);
    if (exist && exist.written) {
      rows.push(exist);
      running = exist.expEnd;
      continue;
    }
    const extra = PLAN_EXP[ch];
    if (extra && extra.add) running += extra.add;
    rows.push(makePlanRow(ch, base, PLAN_TITLES[ch], running));
  }
  return rows;
}

function allRowsForTable(packFrom, packTo) {
  const seen = new Set();
  const out = [];
  for (const r of chapters) {
    out.push(r);
    seen.add(String(r.ch));
  }
  if (packFrom && packTo) {
    for (const r of planRange(packFrom, packTo)) {
      if (!seen.has(String(r.ch))) {
        out.push(r);
        seen.add(String(r.ch));
      }
    }
  }
  return out;
}

function csvEscape(s) {
  const t = String(s ?? '');
  if (/[",\n]/.test(t)) return `"${t.replace(/"/g, '""')}"`;
  return t;
}

function writeCsv(packFrom, packTo) {
  const header = [
    '章',
    '状态',
    '身份',
    '本场贡献',
    '经验Δ',
    '章末经验',
    '武力',
    '武学',
    '特殊',
    '智力',
    '统帅',
    '魅力',
    '下一门槛',
  ];
  const rows = allRowsForTable(packFrom, packTo);
  const last = lastWrittenRow();
  const lines = [header.join(',')];
  for (const r of rows) {
    const sp = nextSpend(r);
    const spendStr = `${sp.项} 要${sp.要} 有${sp.有} 差${sp.差}`;
    const showSpend =
      !r.written || chNum(r.ch) === chNum(last.ch) ? spendStr : '—';
    lines.push(
      [
        r.ch,
        r.written ? '已写' : '待写',
        r.身份,
        r.本场,
        r.delta,
        r.expEnd,
        r.wu,
        r.武学,
        r.特殊,
        ATTR.智力,
        ATTR.统帅,
        ATTR.魅力,
        showSpend,
      ]
        .map(csvEscape)
        .join(',')
    );
  }
  fs.writeFileSync(CSV_PATH, lines.join('\n') + '\n', 'utf8');
  return CSV_PATH;
}

function renderChain() {
  return [
    '32→**60**（虎力）→61拳入门→62刀入门→**63**刀小成→64拳小成→65拳大成→**67**拳圆满→**69**中品拳入门→**70**刀大成→72中品小成→74中品大成→**77**中品圆满→**79**刀圆满（第21章写出）→**86**（第31章暗账：初品枪入门补+1、小成+1、大成+1、圆满+2，中品枪入门+2；骑术圆满不加武力。正文未再刷【武力】数字）。',
    '',
    '封存不加武力。初品枪第21章已入门但当时未加武力，第31章补齐。',
  ].join('\n');
}

function renderNumTable(rows) {
  const head = [
    '| 章 | 标题 | 经验变动 | 章末经验 | 武力章末 | 武学/特殊章末 |',
    '|----|------|----------|----------|----------|----------------|',
  ];
  const body = rows.map((r) => {
    const flag = r.written ? '' : '（待写）';
    return `| ${r.ch} | ${r.title}${flag} | ${r.delta} | **${r.expEnd}** | **${r.wu}** | ${r.武学}。特殊：${r.特殊} |`;
  });
  return [...head, ...body].join('\n');
}

function renderHang(rows) {
  const head = [
    '| 章 | 标题 | 核心 | 次 | 系统 | 参考 | 状态 |',
    '|----|------|------|----|------|------|------|',
  ];
  const hang = [...rows];
  const i12b = hang.findIndex((r) => String(r.ch) === '12b');
  if (i12b > 0) {
    hang.splice(i12b, 0, {
      ch: '—',
      title: '（正文连标两个第12章）',
      core: '—',
      sub: '—',
      delta: '—',
      ref: '—',
      written: true,
    });
  }
  const body = hang.map((r) => {
    const st = r.ch === '—' ? '注' : r.written ? '已写' : '待写';
    return `| ${r.ch} | ${r.title} | ${r.core || '—'} | ${r.sub || '—'} | ${r.delta || '—'} | ${r.ref || '—'} | ${st} |`;
  });
  return [...head, ...body].join('\n');
}

function renderBreakpoint(packFrom, packTo) {
  const last = lastWrittenRow();
  const sp = nextSpend(last);
  const pack = packFrom && packTo ? `待写指令包 **第${packFrom}–${packTo}章**：默认不改武力/功法/经验；摸尸另计；${sp.禁砸 ? `禁止砸中品枪（差${sp.差}）。` : ''}` : '';
  return [
    `**当前断点**：正文至**第${last.ch}章末**《${last.title}》。武力暗账 **${last.wu}**；经验 **${last.expEnd}**。`,
    `武学：${last.武学}。特殊：${last.特殊}。智力${ATTR.智力} / 统帅${ATTR.统帅} / 魅力${ATTR.魅力}。`,
    `下一门槛：${sp.项} 要 **${sp.要}**，现有 **${sp.有}**，差 **${sp.差}**。${sp.禁砸 ? '禁止再砸枪。' : ''}`,
    '回山东路上：武植、鲁智深、孙安（伤）、縻貹。先返三山：武松、杨志、花荣、黄信。少华留守：史进、朱武、陈达、杨春。青州三山：秦明、李忠、燕顺。十字坡郑天寿。桃花山无郑天寿。邓元庆已死、待摸尸。贺太守活、华州闭门。韩彪已死。史进不进追杀场。',
    pack,
  ]
    .filter(Boolean)
    .join('\n');
}

function renderInstructionBlock(packFrom, packTo) {
  const last = lastWrittenRow();
  const sp = nextSpend(last);
  const plans = planRange(packFrom, packTo).filter((r) => !r.written);
  const planLines = plans
    .map(
      (r) =>
        `- 第${r.ch}章《${r.title}》：计划章末经验 **${r.expEnd}**、武力 **${r.wu}**（无摸尸则同左）。武学同断点。`
    )
    .join('\n');
  return [
    '<!--LEDGER-->',
    '## 暗账（脚本生成，勿手改数字；贴回有摸尸先改 `流水线/数值账本.js`）',
    '',
    `断点第**${last.ch}**章《${last.title}》`,
    `- 武力 **${last.wu}**（第21章写出【79】；第31章砸枪后按铁律暗算86，正文未再刷【武力】）`,
    `- 经验 **${last.expEnd}**`,
    `- 武学：${last.武学}`,
    `- 特殊：${last.特殊}`,
    `- 智力${ATTR.智力} / 统帅${ATTR.统帅} / 魅力${ATTR.魅力}`,
    `- 下一门槛：${sp.项} 要${sp.要}，有${sp.有}，差${sp.差}。${sp.禁砸 ? '**禁止砸中品枪。**' : ''}`,
    `- 骑术圆满不加武力。封存不加武力。经验不加武力。`,
    `- 杂兵经验一行。一尸一项。多项【请选择一项】。禁止章末整屏面板。不要连升念消耗账本。`,
    '',
    '### 本包各章计划数值',
    planLines || '- （本包章均已在账本标已写）',
    '',
    '同步：`章节功能Map.md` 每章数值表、`章节数值表.csv`。',
    '<!--/LEDGER-->',
  ].join('\n');
}

const MAP_START = '<!--LEDGER:MAP-->';
const MAP_END = '<!--/LEDGER:MAP-->';

function renderMapInner(packFrom, packTo) {
  const rows = allRowsForTable(packFrom, packTo);
  return [
    '## 武力链（正文已写出的【】+第31章暗账）',
    '',
    renderChain(),
    '',
    '## 每章数值（`流水线/数值账本.js` 同步，勿只改此处）',
    '',
    renderNumTable(rows),
    '',
    renderBreakpoint(packFrom, packTo),
    '',
    '## 章行',
    '',
    renderHang(rows),
  ].join('\n');
}

function patchMap(packFrom, packTo) {
  let map = fs.readFileSync(MAP_PATH, 'utf8').replace(/\r\n/g, '\n');
  const inner = renderMapInner(packFrom, packTo);
  const wrapped = `${MAP_START}\n${inner}\n${MAP_END}\n`;
  if (map.includes(MAP_START) && map.includes(MAP_END)) {
    map = map.replace(new RegExp(`${MAP_START}[\\s\\S]*?${MAP_END}\\n?`), wrapped);
  } else {
    const cut = map.search(/^## 武力链/m);
    map = cut >= 0 ? map.slice(0, cut) + wrapped : map.trimEnd() + '\n\n' + wrapped;
  }
  fs.writeFileSync(MAP_PATH, map, 'utf8');
  return MAP_PATH;
}

function upsertInstructionLedger(packFrom, packTo) {
  const p = path.join(ROOT, '流水线', 'logs', `CLAUDE网页_Ch${packFrom}-${packTo}_写作指令.md`);
  if (!fs.existsSync(p)) return null;
  let t = fs.readFileSync(p, 'utf8').replace(/\r\n/g, '\n');
  const block = renderInstructionBlock(packFrom, packTo);
  if (t.includes('<!--LEDGER-->') && t.includes('<!--/LEDGER-->')) {
    t = t.replace(/<!--LEDGER-->[\s\S]*?<!--\/LEDGER-->/, block);
  } else {
    t = t.replace(/(---\n\n## 接榫)/, `${block}\n\n$1`);
    if (!t.includes('<!--LEDGER-->')) {
      t = t.trimEnd() + '\n\n' + block + '\n';
    }
  }
  fs.writeFileSync(p, t, 'utf8');
  return p;
}

function syncArtifacts(packFrom, packTo) {
  const csv = writeCsv(packFrom, packTo);
  const map = patchMap(packFrom, packTo);
  const ins = upsertInstructionLedger(packFrom, packTo);
  return { csv, map, instruction: ins };
}

module.exports = {
  ATTR,
  PRICE,
  chapters,
  lastWrittenRow,
  snapshotAt,
  nextSpend,
  planRange,
  renderInstructionBlock,
  writeCsv,
  patchMap,
  upsertInstructionLedger,
  syncArtifacts,
  CSV_PATH,
  MAP_PATH,
};

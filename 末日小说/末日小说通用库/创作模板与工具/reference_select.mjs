// reference_select.mjs V1｜只读候选排序及统计；绝不自动通过文学门禁。
// Node.js 18+：node reference_select.mjs --self-test
// node reference_select.mjs select 场景目录.jsonl query.json
// query.json: {"groups":[["寻宝","稀缺"],["反转","代价"]],"limit":12,"reverse_limit":8,"used":{"R04-S013":3},"used_books":{"R04":8},"used_functions":{},"seed":"卷章或批次ID"}
// node reference_select.mjs score scores.json 或 stats events.json；输入示例见自测；原冻结分母与原审批不变。
// 已有XID校验仍运行xid_check.mjs；本工具不替代它或SQLite原库。统计只处理人工核过的语义输入，不从原著关键词推断真实事件。
import {readFileSync} from 'node:fs';
function parseIndex(input){
 const map=new Map(),duplicates=[],invalid=[],conflicts=[];
 for(const [i,line] of input.split(/\r?\n/).entries()){
  if(!line.trim())continue;let r;try{r=JSON.parse(line)}catch{invalid.push(i+1);continue}
  if(!r||!r.scene_id||!r.book_id||!r.chapter_id){invalid.push(i+1);continue}
  if(map.has(r.scene_id)){
   if(JSON.stringify(map.get(r.scene_id))!==JSON.stringify(r))conflicts.push(r.scene_id);
   else duplicates.push(r.scene_id);
   continue;
  }map.set(r.scene_id,r);
 }
 if(invalid.length||conflicts.length)throw Error(JSON.stringify({invalid,conflicts}));
 return {rows:[...map.values()],duplicates};
}

function select(rows,opts={}){
 const q=(opts.groups??[]).map(g=>{if(!Array.isArray(g)||!g.length||g.some(t=>typeof t!=="string"||!t.trim()))throw Error("groups must be arrays of nonempty search terms");return g.map(t=>t.toLowerCase().trim())});
 const limit=opts.limit??12,reverseLimit=opts.reverse_limit??8;
 if(!Number.isSafeInteger(limit)||!Number.isSafeInteger(reverseLimit)||limit<1||limit>100||reverseLimit<0||reverseLimit>100)throw Error("invalid limits");
 const usage=opts.used??{},bookUsage=opts.used_books??{},functionUsage=opts.used_functions??{};
 const seed=String(opts.seed??JSON.stringify(q)); const tie=id=>{let h=2166136261;for(const c of seed+'|'+id){h^=c.codePointAt(0);h=Math.imul(h,16777619)}return h>>>0;};
 for(const o of [usage,bookUsage,functionUsage])if(Object.values(o).some(x=>!Number.isSafeInteger(x)||x<0))throw Error("usage must be nonnegative integer counts");
 const fields=["function_tag","function","reusable","conflict","turn","result","payoff","beat","form"];
 const normalize=r=>fields.map(k=>String(r[k]??"").toLowerCase()).join("\n");
 const get=(o,k)=>Object.hasOwn(o,k)?o[k]:0;
 const candidates=rows.filter(r=>!["REJECTED","错误定位"].includes(r.evidence_status)).map(r=>{
  const hay=normalize(r),matches=q.map(g=>g.filter(t=>hay.includes(t))),groups=matches.filter(g=>g.length).length,terms=matches.flat();
  const prior=get(usage,r.scene_id),bUse=get(bookUsage,r.book_id),fUse=get(functionUsage,r.function_tag??"");
  return {r,groups,terms:[...new Set(terms)],prior,bUse,fUse,rank:groups*8+Math.min(terms.length,6)-Math.min(prior,10)-Math.min(bUse,10)*0.25-Math.min(fUse,10)*0.25};
 });
 const pick=(pool,n,already=[])=>{
  const chosen=[],bc=new Map(),fc=new Map(),ids=new Set(already.map(x=>x.r.scene_id));
  for(const x of already){bc.set(x.r.book_id,(bc.get(x.r.book_id)??0)+1);fc.set(x.r.function_tag,(fc.get(x.r.function_tag)??0)+1)}
  while(chosen.length<n){const remaining=pool.filter(x=>!ids.has(x.r.scene_id));if(!remaining.length)break;
   remaining.sort((a,b)=>{
    const score=x=>x.rank-3*(bc.get(x.r.book_id)??0)-2*(fc.get(x.r.function_tag)??0);
    return score(b)-score(a)||tie(a.r.scene_id)-tie(b.r.scene_id)||a.r.scene_id.localeCompare(b.r.scene_id);
   });const x=remaining[0];chosen.push(x);ids.add(x.r.scene_id);bc.set(x.r.book_id,(bc.get(x.r.book_id)??0)+1);fc.set(x.r.function_tag,(fc.get(x.r.function_tag)??0)+1);
  }return chosen;
 };
 const direct=pick(candidates.filter(x=>x.groups>0),limit);
 // Reverse: explicitly include candidates that did not match the query; prefer unused books/functions/IDs.
 // No claim that these are suitable until a person reads the source.
 const reverse=pick(candidates.filter(x=>x.groups===0).map(x=>({...x,rank:-2*Math.min(x.prior,20)-0.6*Math.min(x.bUse,20)-0.6*Math.min(x.fUse,20)})),reverseLimit,direct);
 const simplify=x=>({scene_id:x.r.scene_id,book_id:x.r.book_id,chapter_id:x.r.chapter_id,function_tag:x.r.function_tag,source_status:x.r.evidence_status??"UNKNOWN",location_ref:x.r.location_ref,matched_terms:x.terms,prior_use:x.prior,verification:"CANDIDATE_ONLY",next:"核原著完整事件及适用条件；有效既有实读证据可I引用，否则补读E"});
 return {scanned:rows.length,eligible:candidates.length,matched:candidates.filter(x=>x.groups>0).length,books_scanned:new Set(rows.map(r=>r.book_id)).size,direct:direct.map(simplify),reverse:reverse.map(simplify),automatic_release:false};
}

function score(input){
 const milli=(n,lo,hi)=>{if(typeof n!=="number"||!Number.isFinite(n)||n<lo||n>hi||Math.abs(n*1000-Math.round(n*1000))>1e-6)throw Error("invalid decimal: "+n);return Math.round(n*1000)};
 const dims=input.dimensions,expected=input.expected;if(!Array.isArray(dims)||!Array.isArray(expected)||!expected.length||new Set(expected).size!==expected.length)throw Error("freeze expected dimension IDs");
 const by=new Map();let total=0,ws=0;const critical=[];
 for(const d of dims){if(!expected.includes(d.id)||by.has(d.id)||!String(d.evidence??"").trim())throw Error("invalid/duplicate/unknown dimension or missing evidence: "+d.id);by.set(d.id,d);
  const w=milli(d.weight,0,100),s=milli(d.score,0,10);ws+=w;total+=w*s;if(d.critical===true&&s<8000)critical.push(d.id);
 }
 if(by.size!==expected.length||ws!==100000)throw Error("missing dimensions or weights do not total 100");
 const threshold=milli(input.threshold??85,0,100)*10000;
 return {exact_score:total/10000000,threshold:threshold/10000000,score_threshold_met:total>=threshold,critical_below_8:critical,arithmetic_only:true,automatic_release:false};
}

function eventStats(input){
 const {start,end,mode,events,payoffs=[],growth=[],already_counted=[]}=input;
 if(!Number.isSafeInteger(start)||!Number.isSafeInteger(end)||start<1||end<start||!["PLAN","ACTUAL"].includes(mode)||!Array.isArray(events))throw Error("invalid window");
 const prior=new Set(already_counted),seen=new Set(),counts=Object.create(null),unknown=[];
 function take(arr,kind){const out=[];for(const x of arr){
  if(typeof x.id!=="string"||!x.id.trim()||seen.has(kind+":"+x.id))throw Error("duplicate or missing ID "+kind+":"+x.id);seen.add(kind+":"+x.id);
  if(x.mode!==mode||x.state!=="CLOSED"||x.verified!==true||!String(x.evidence??"").trim()){unknown.push({id:x.id,kind,state:x.state??"UNKNOWN",mode:x.mode});continue}
  if(!Number.isSafeInteger(x.result_chapter)||x.result_chapter<1)throw Error("invalid chapter "+x.id);
  if(x.result_chapter<start||x.result_chapter>end||prior.has(kind+":"+x.id))continue;
  if(kind==="EVT"&&(!String(x.type??"").trim()||!String(x.line??"").trim()))throw Error("missing event type/line "+x.id);
  if(kind==="P"&&!["S1","S2","S3"].includes(x.tier))throw Error("invalid payoff tier "+x.id);
  if(kind==="G"&&!String(x.actor??"").trim())throw Error("missing growth actor "+x.id);out.push(x);
 }return out}
 const e=take(events,"EVT"),p=take(payoffs,"P"),g=take(growth,"G");
 for(const x of e)counts[x.type]=(counts[x.type]??0)+1;
 const tiers={S1:0,S2:0,S3:0};for(const x of p)tiers[x.tier]++;
 const actors=Object.create(null);for(const x of g)(actors[x.actor]??=[]).push(x.result_chapter);
 for(const a of Object.values(actors))a.sort((x,y)=>x-y);
 const intervals=Object.fromEntries(Object.entries(actors).map(([k,a])=>[k,a.slice(1).map((v,i)=>v-a[i])]));
 return {window:[start,end],mode,unique_events:e.length,E10:10*e.length/(end-start+1),active_lines:new Set(e.map(x=>x.line)).size,type_counts:counts,payoffs:tiers,growth_chapters:actors,growth_intervals:intervals,unknown,automatic_release:false};
}

function selfTest(){
 let n=0;const assert=(v,msg)=>{n++;if(!v)throw Error("test failed: "+msg)},fail=(fn,msg)=>{let b=false;try{fn()}catch{b=true}assert(b,msg)};
 const r1={scene_id:"a",book_id:"b1",chapter_id:"c1",function_tag:"寻宝",function:"惊喜",evidence_status:"VERIFIED"},r2={scene_id:"b",book_id:"b2",chapter_id:"c2",function_tag:"生活",function:"休息",evidence_status:"PRIOR_NOTES"};
 const parsed=parseIndex([r1,r2,r1].map(x=>JSON.stringify(x)).join("\n"));assert(parsed.rows.length===2,"stable ID dedup");assert(parsed.duplicates.length===1,"duplicate reported");fail(()=>parseIndex(JSON.stringify(r1)+"\n"+JSON.stringify({...r1,function:"conflict"})),"conflicting ID");fail(()=>parseIndex("{oops"),"invalid JSONL");
 const result=select(parsed.rows,{groups:[["寻宝","惊喜"]],limit:1,reverse_limit:1});assert(result.direct[0].scene_id==="a","functional search");assert(result.reverse[0].scene_id==="b","reverse discovery");assert(result.direct[0].verification==="CANDIDATE_ONLY","not auto verified");assert(result.automatic_release===false,"no automatic approval");assert(select(parsed.rows,{groups:[["不存在"]],reverse_limit:2}).direct.length===0,"no hallucinated hits");assert(select([...parsed.rows,{...r1,scene_id:"c",evidence_status:"REJECTED"}],{groups:[["寻宝"]]}).eligible===2,"rejected excluded");
 const input={expected:["a","b"],dimensions:[{id:"a",weight:50,score:8.4,critical:true,evidence:"sample"},{id:"b",weight:50,score:8.54,evidence:"sample"}]};assert(score(input).exact_score===84.7,"precision");assert(!score(input).score_threshold_met,"84.7 not pass");assert(score({...input,dimensions:[{...input.dimensions[0],score:7.9},{...input.dimensions[1],score:9.1}]}).critical_below_8[0]==="a","critical separate");fail(()=>score({...input,dimensions:[input.dimensions[0]]}),"missing dimension");fail(()=>score({...input,dimensions:[input.dimensions[0],{...input.dimensions[1],weight:49}]}),"weight mismatch");
 const a={id:"e1",mode:"ACTUAL",state:"CLOSED",verified:true,evidence:"sample",result_chapter:2,type:"探索",line:"l1"};
 const st={start:1,end:10,mode:"ACTUAL",events:[a,{...a,id:"e2",mode:"PLAN"},{...a,id:"e3",state:"OPEN"},{...a,id:"e4",result_chapter:11}],payoffs:[{...a,id:"p1",tier:"S3"}],growth:[{...a,id:"g1",actor:"角色"},{...a,id:"g2",actor:"角色",result_chapter:7}]};
 const x=eventStats(st);assert(x.unique_events===1&&x.E10===1,"actual count");assert(x.unknown.length===2,"plan/open not counted");assert(x.payoffs.S3===1,"tier separate");assert(x.growth_intervals["角色"][0]===5,"growth interval");assert(eventStats({...st,already_counted:["EVT:e1"]}).unique_events===0,"no repeat across window");fail(()=>eventStats({...st,events:[a,a]}),"duplicate event rejected");
 return {passed:n};
}
const [cmd,a,b]=process.argv.slice(2);
try { let out; if(cmd==='--self-test')out=selfTest();else if(cmd==='select'){const p=parseIndex(readFileSync(a,'utf8'));out={...select(p.rows,JSON.parse(readFileSync(b,'utf8'))),duplicate_ids:p.duplicates};}else if(cmd==='score')out=score(JSON.parse(readFileSync(a,'utf8')));else if(cmd==='stats')out=eventStats(JSON.parse(readFileSync(a,'utf8')));else throw Error('usage: --self-test | select index.jsonl query.json | score scores.json | stats events.json');console.log(JSON.stringify(out,null,2)); } catch(e){console.error(String(e));process.exitCode=1;}

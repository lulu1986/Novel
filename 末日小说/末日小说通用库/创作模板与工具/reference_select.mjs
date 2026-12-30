// reference_select.mjs V3｜只读候选排序、统计及作品Map桥接；绝不自动通过文学门禁。
// Node.js 18+：node reference_select.mjs --self-test
// node reference_select.mjs select 场景目录.jsonl query.json
// query.json: {"groups":[["寻宝","稀缺"],["反转","代价"]],"limit":12,"reverse_limit":8,"used":{"R04-S013":3},"used_books":{"R04":8},"used_functions":{},"seed":"卷章或批次ID"}
// node reference_select.mjs score scores.json 或 stats events.json；输入示例见自测；原冻结分母与原审批不变。
// bridge config.json: {workbook:'existing-workbook.json', libraries:{scene_index:'...',chain_index:'...',technique_index:'...',pattern_index:'...',v28_mechanisms:'...',v28_chapters:'...',v28_chains:'...',prototype_index:'...txt',source_event_index:'...txt'},options:{query:{groups:[['探索']],seed:'stable task'},inactive_map_ids:[],rounds:{stage:'XID10',round_limit:2,proposed_round:2,task_aliases:[],defects:{}}}}. Explicit inactive IDs/aliases/limits must come from actual author receipts; output is local, read-only, not a new ledger. Chapter-only match is not same event; line overlap is not verified identity. Multi-book cells are split; declared aliases may be located only by unique known source anchor fully covered by actual recorded reading. `rounds` accepts workbook and options only; frozen_task_root must refer to existing freeze receipt, and renamed roots must be explicitly linked. No content/Map changes.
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
 const usage=opts.used??{},bookUsage=opts.used_books??{},functionUsage=opts.used_functions??{},sourceOverlap=opts.source_overlap??{},chapterOverlap=opts.chapter_overlap??{};
 const seed=String(opts.seed??JSON.stringify(q)); const tie=id=>{let h=2166136261;for(const c of seed+'|'+id){h^=c.codePointAt(0);h=Math.imul(h,16777619)}return h>>>0;};
 for(const o of [usage,bookUsage,functionUsage,sourceOverlap,chapterOverlap])if(Object.values(o).some(x=>!Number.isSafeInteger(x)||x<0))throw Error("usage must be nonnegative integer counts");
 const fields=["function_tag","function","reusable","conflict","turn","result","payoff","beat","form"];
 const normalize=r=>fields.map(k=>String(r[k]??"").toLowerCase()).join("\n");
 const get=(o,k)=>Object.hasOwn(o,k)?o[k]:0;
 const candidates=rows.filter(r=>!["REJECTED","错误定位"].includes(r.evidence_status)).map(r=>{
  const hay=normalize(r),matches=q.map(g=>g.filter(t=>hay.includes(t))),groups=matches.filter(g=>g.length).length,terms=matches.flat();
  const prior=get(usage,r.scene_id),bUse=get(bookUsage,r.book_id),fUse=Math.max(0,...[r.function_tag,r.function,r.reusable,...(r.mechanism_tags??[])].filter(v=>typeof v==="string"&&v.trim()).flatMap(v=>[get(functionUsage,v),get(functionUsage,bridgeNorm(v))])),sUse=get(sourceOverlap,r.scene_id),cUse=get(chapterOverlap,r.scene_id);
  return {r,groups,terms:[...new Set(terms)],prior,bUse,fUse,sUse,cUse,rank:groups*8+Math.min(terms.length,6)-Math.min(prior,10)-Math.min(bUse,10)*0.25-Math.log2(1+fUse)*0.25-Math.min(sUse,10)*0.7-Math.min(cUse,10)*0.12};
 });
 const pick=(pool,n,already=[])=>{
  const chosen=[],bc=new Map(),fc=new Map(),lc=new Map(),ids=new Set(already.map(x=>x.r.scene_id));
  for(const x of already){bc.set(x.r.book_id,(bc.get(x.r.book_id)??0)+1);fc.set(x.r.function_tag,(fc.get(x.r.function_tag)??0)+1);if(x.r.library)lc.set(x.r.library,(lc.get(x.r.library)??0)+1)}
  while(chosen.length<n){const remaining=pool.filter(x=>!ids.has(x.r.scene_id));if(!remaining.length)break;
   remaining.sort((a,b)=>{
    const score=x=>x.rank-3*(bc.get(x.r.book_id)??0)-2*(fc.get(x.r.function_tag)??0)-(x.r.library?1.5*(lc.get(x.r.library)??0):0);
    return score(b)-score(a)||tie(a.r.scene_id)-tie(b.r.scene_id)||a.r.scene_id.localeCompare(b.r.scene_id);
   });const x=remaining[0];chosen.push(x);ids.add(x.r.scene_id);bc.set(x.r.book_id,(bc.get(x.r.book_id)??0)+1);fc.set(x.r.function_tag,(fc.get(x.r.function_tag)??0)+1);if(x.r.library)lc.set(x.r.library,(lc.get(x.r.library)??0)+1);
  }return chosen;
 };
 const direct=pick(candidates.filter(x=>x.groups>0),limit);
 // Reverse: explicitly include candidates that did not match the query; prefer unused books/functions/IDs.
 // No claim that these are suitable until a person reads the source.
 const reverse=pick(candidates.filter(x=>x.groups===0).map(x=>({...x,rank:-2*Math.min(x.prior,20)-0.6*Math.min(x.bUse,20)-0.6*Math.log2(1+x.fUse)-0.7*Math.min(x.sUse,20)-0.12*Math.min(x.cUse,20)})),reverseLimit,direct);
 const simplify=x=>({scene_id:x.r.scene_id,book_id:x.r.book_id,chapter_id:x.r.chapter_id,function_tag:x.r.function_tag,source_status:x.r.evidence_status??"UNKNOWN",location_ref:x.r.location_ref,matched_terms:x.terms,prior_use:x.prior,mechanism_history:x.fUse,mechanism_tags:x.r.mechanism_tags??[],physical_overlap:x.sUse,chapter_overlap:x.cUse,library:x.r.library??"scene",verification:"CANDIDATE_ONLY",next:"核原著完整事件及适用条件；有效既有实读证据可I引用，否则补读E"});
 return {scanned:rows.length,eligible:candidates.length,matched:candidates.filter(x=>x.groups>0).length,books_scanned:new Set(rows.map(r=>r.book_id).filter(b=>typeof b==='string'&&b.trim()&&b.trim().toUpperCase()!=='UNKNOWN').map(b=>b.trim())).size,unknown_book_records:rows.filter(r=>typeof r.book_id!=='string'||!r.book_id.trim()||r.book_id.trim().toUpperCase()==='UNKNOWN').length,direct:direct.map(simplify),reverse:reverse.map(simplify),automatic_release:false};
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
 // Targeted regression for the five reviewer findings. Existing 21 tests above are preserved.
 assert(JSON.stringify(bridgeSpans("L124-L148、L152–L166"))==="[[124,148],[152,166]]","double-L range");
 assert(JSON.stringify(bridgeSpans("L124—L148/160—L171"))==="[[124,148],[160,171]]","mixed range endpoints");
 assert(JSON.stringify(bridgeExplicitChapters("第2章 L124-L148"))==="[2]","line endpoint is not a chapter");
 const unknownBook={...r1,scene_id:"unknown",book_id:"UNKNOWN"};
 assert(select([r1,r2,unknownBook]).books_scanned===2&&select([r1,r2,unknownBook]).unknown_book_records===1,"UNKNOWN not a real book");
 const wa={...r1,scene_id:"a",function_tag:"资源兑现",function:"兑现",mechanism_tags:["兑现"]},wb={...wa,scene_id:"b",function_tag:"资源交易",mechanism_tags:["交易"]};
 assert(select([wa,wb],{groups:[["资源"]],used_functions:{"兑现":999},limit:1}).direct[0].scene_id==="b","mechanism frequency changes ordering");
 const ww={sheets:{"使用说明":[["","","TASK-A"]],"执行记录":[["次序"],["TASK-A"],["TASK-A / XID10｜作者收敛轮1"],["TASK-B / XID10｜作者收敛轮2"],["TASK-A / XID11｜作者收敛轮3"],["TASK-A / XID100｜作者收敛轮4"]]}};
 const wr=bridgeRounds(ww,{stage:"XID10",round_limit:2,proposed_round:2});assert(wr.unique_rounds===1&&wr.out_of_scope.length===3&&wr.decision==="NEXT_RECORDED_ROUND","other tasks/stages isolated");
 ww.sheets["使用说明"][0][2]="TASK-RENAMED";assert(bridgeRounds(ww,{frozen_task_root:"TASK-A",stage:"XID10",proposed_round:2}).decision==="IDENTITY_REVIEW_REQUIRED","unbound current task still flagged");
 assert(bridgeRounds(ww,{frozen_task_root:"TASK-A",task_aliases:["TASK-RENAMED"],stage:"XID10",proposed_round:2}).decision==="NEXT_RECORDED_ROUND","bound current task resumes");
 const mm={sheets:{"参考Map":[["MAP_ID"],["M1","","","A","","","A《甲书》1章 L124-L148","A 资源兑现之后另有代价"]],"参考定位":[["引用"]]}};
 const ll={titles:new Map([["甲书","R01"]]),tagCatalog:["兑现","代价"],records:[{scene_id:"S1",book_id:"R01",chapters:[1],line_spans:[[124,148]],function_tag:"资源兑现"},{scene_id:"S2",book_id:"R01",chapters:[1],line_spans:[[130,140]],function_tag:"别的机制"},{scene_id:"S3",book_id:"R02",chapters:[1],line_spans:[[124,148]],function_tag:"资源兑现"}]};
 const bm=bridgeMap(mm,ll);assert(bm.summary.exact_source_range===1&&bm.usage.exact_source_range_use.S1===1&&!bm.usage.used.S1,"exact source range separate from exact event ID");
 assert(bm.usage.source_overlap.S2===1&&!bm.usage.exact_source_range_use.S2&&!bm.usage.source_overlap.S3,"partial range and other book not promoted");
 assert(bm.usage.used_functions["资源兑现"]===1&&bm.usage.literal_function_overlap["兑现"]===1&&bm.usage.used_functions["代价"]===1,"common mechanism tag history connected and deduped");
 return {passed:n};
}
function bridgeCsv(s){
 const out=[];let row=[],v="",quoted=false;const text=String(s).replace(/^\uFEFF/,"");
 for(let i=0;i<text.length;i++){const c=text[i];if(c==='"'){if(quoted&&text[i+1]==='"'){v+='"';i++}else quoted=!quoted}
 else if(c===","&&!quoted){row.push(v);v=""}
 else if((c==="\r"||c==="\n")&&!quoted){if(c==="\r"&&text[i+1]==="\n")i++;row.push(v);if(row.some(Boolean))out.push(row);row=[];v=""}
 else v+=c;}
 if(quoted)throw Error("unclosed CSV quote");if(v||row.length){row.push(v);out.push(row)}
 if(!out.length)throw Error("empty CSV");const h=out.shift();if(new Set(h).size!==h.length||out.some(r=>r.length!==h.length))throw Error("CSV width/header mismatch");
 return out.map(r=>Object.fromEntries(h.map((k,i)=>[k,r[i]])));
}

function bridgeTable(s,regex){return String(s).split(/\r?\n/).filter(x=>x.startsWith("|")).map(x=>x.split("|").slice(1,-1).map(z=>z.trim())).filter(x=>regex.test(x[0]??""))}

function bridgeNorm(s){return String(s??"").normalize("NFKC").replace(/[\s\p{P}\p{S}]/gu,"").toLowerCase()}

function bridgeChapters(s){
 const out=new Set();for(const m of String(s??"").matchAll(/(?:R\d+-C)?(\d+)(?:\s*(?:末|开头|章)?\s*[-–—至]\s*(?:R\d+-C)?(\d+))?/g)){const a=Number(m[1]),b=Number(m[2]??m[1]);if(a>0&&b>=a&&b-a<=1000&&b<=20000)for(let i=a;i<=b;i++)out.add(i)}return [...out].sort((a,b)=>a-b);
}

function bridgeSpans(s){
 const out=[];const add=(a,b)=>{a=Number(a);b=Number(b??a);if(a>0&&b>=a)out.push([a,b])};
 const re=/L\s*(\d+)(?:\s*[-–—至]\s*L?\s*(\d+))?((?:\s*[、/]\s*\d{3,}\s*[-–—至]\s*L?\s*\d+)*)/gi;
 for(const m of String(s??"").matchAll(re)){add(m[1],m[2]);for(const x of m[3].matchAll(/(\d+)\s*[-–—至]\s*L?\s*(\d+)/gi))add(x[1],x[2])}
 return [...new Map(out.map(x=>[x.join("-"),x])).values()].sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
}

function bridgeOverlap(a,b){return a.some(x=>b.some(y=>Math.max(x[0],y[0])<=Math.min(x[1],y[1])))}

function bridgeIntersect(a,b){return a.some(x=>b.includes(x))}

function bridgeSource(line,titles){
 const m=String(line).match(/^\s*(\S+)\s*《([^》]+)》\s*(.*)$/);if(!m)return null;const [,alias,title,loc]=m,book=titles.get(bridgeNorm(title));
 const first=loc.split(/L\s*\d/i)[0];const tail=[...loc.matchAll(/(?:[、，；;,]|上接)\s*(\d+(?:\s*(?:章|末|开头)?\s*[-–—至]\s*\d+)?)\s*(?:章|末|开头)?\s*L\s*\d/g)].map(x=>x[1]);
 const chapters=bridgeChapters([first,...tail].join("、")),spans=bridgeSpans(loc);
 return {alias,book:book??null,title,chapters,spans,locator:loc,raw:line};
}

function bridgeExplicitChapters(text){
 const cleaned=String(text??"").replace(/L\s*\d+(?:\s*[-–—至]\s*L?\s*\d+)?/gi," ").replace(/[、/,，]\s*\d{3,}\s*[-–—至]\s*\d+(?!\d|\s*章)/g," ");
 const out=[];for(const m of cleaned.matchAll(/(\d+(?:\s*[-–—至]\s*\d+)?(?:\s*[、,，]\s*\d+(?:\s*[-–—至]\s*\d+)?)*)(?:\s*章)/g))out.push(...bridgeChapters(m[1]));
 return [...new Set(out)].sort((a,b)=>a-b);
}

function bridgePrototypeRecords(text,eventIndex,titles){
 if(typeof text!=="string"||!text.trim()||typeof eventIndex!=="string"||!eventIndex.trim())throw Error("prototype_index and source_event_index required; do not silently omit this library");
 const indexed=new Map();for(const line of eventIndex.split(/\r?\n/)){
  const fields=line.trim().split("｜");if(fields.length<4||!/^R\d{2}-/.test(fields[0]))continue;
  const source=fields[0],book=source.slice(0,3),tpl=fields.find(x=>/^TPL-[A-Z0-9-]+$/.test(x));
  const coords=fields.filter(x=>/L\s*\d/.test(x)).join("；");let ch=bridgeExplicitChapters(coords);
  if(!ch.length){const span=fields.slice(1).find(x=>/^\d+(?:\s*[-–—至]\s*\d+)?(?:[、,，]\d+(?:\s*[-–—至]\s*\d+)?)*$/.test(x));if(span)ch=bridgeChapters(span);}
  const entry={source,book,chapters:ch,spans:bridgeSpans(coords),tpl,locator:coords};if(!indexed.has(source))indexed.set(source,[]);indexed.get(source).push(entry);
 }
 const lines=text.replace(/^\uFEFF/,"").split(/\r?\n/);const heads=lines.map((s,i)=>/^TPL-L\d+-\d+｜/.test(s)?i:-1).filter(i=>i>=0);
 if(!heads.length)throw Error("prototype headers missing");const records=[],unresolved=[],seen=new Set();
 for(let i=0;i<heads.length;i++){
  const start=heads[i],stop=heads[i+1]??lines.length,[id,title,status]=lines[start].split("｜");
  if(seen.has(id))throw Error("duplicate existing prototype ID "+id);seen.add(id);
  const body=lines.slice(start+1,stop).filter(Boolean);
  const sourceLines=body.filter(s=>/^(?:源|原文|证据)/.test(s.trim())).map(s=>s.split(/(?:。|必需元素类型|元素候选|节拍[:：]|要素[:：]|必选槽[:：])/)[0]);
  const locator=sourceLines.join("；");const ids=[...new Set(locator.match(/R\d{2}(?:-[A-Za-z0-9]+)+/g)??[])];
  const books=new Set((locator.match(/\bR\d{2}\b/g)??[]));for(const [name,b] of titles)if(name.length>6&&bridgeNorm(locator).includes(name))books.add(b);
  let book=books.size===1?[...books][0]:null,chapters=bridgeExplicitChapters(locator),spans=bridgeSpans(locator),coordinate_status="PROTOTYPE_RECORDED_SOURCE";
  if(book&&(!chapters.length||!spans.length)){
   const found=ids.flatMap(s=>indexed.get(s)??[]).filter(s=>s.book===book&&(!s.tpl||s.tpl===id));
   const unique=new Map(found.map(s=>[JSON.stringify([s.chapters,s.spans]),s]));
   if(unique.size===1){const s=[...unique.values()][0];if(!chapters.length)chapters=s.chapters;if(!spans.length&&(!chapters.length||s.chapters.every(c=>chapters.includes(c))))spans=s.spans;coordinate_status="EXACT_SOURCE_ID_INDEX_LOCATOR";}
  }
  if(!book||!chapters.length){unresolved.push({id,reason:!book?"ambiguous_or_missing_book":"missing_chapter_coordinate"});coordinate_status="UNMAPPED_CANDIDATE";}
  else if(!spans.length){unresolved.push({id,reason:"no_physical_line_range"});coordinate_status="CHAPTER_ONLY_CANDIDATE";}
  records.push({scene_id:id,origin_id:id,library:"prototype",book_id:book??"UNKNOWN",chapter_id:chapters.length?chapters.join(","):"UNKNOWN",chapters,line_spans:spans,function_tag:title??"",function:body.join("\n"),reusable:title??"",evidence_status:status??"UNKNOWN",location_ref:locator||"UNMAPPED",related_ids:ids,coordinate_status});
 }
 return {records,unresolved,header_count:heads.length};
}

function bridgeCandidateWarnings(records,results){
 const known=new Map(records.map(r=>[r.scene_id,r])),ids=[...new Set(results.flatMap(z=>[...z.direct,...z.reverse].map(r=>r.scene_id)))],warnings=[];
 for(let i=0;i<ids.length;i++)for(let j=i+1;j<ids.length;j++){
  const a=known.get(ids[i]),b=known.get(ids[j]);if(!a||!b||a.book_id!==b.book_id||a.book_id==="UNKNOWN")continue;
  const refsA=[a.scene_id,...(a.related_ids??[])],refsB=[b.scene_id,...(b.related_ids??[])];
  const explicit=bridgeIntersect(refsA,refsB),physical=bridgeIntersect(a.chapters??[],b.chapters??[])&&bridgeOverlap(a.line_spans??[],b.line_spans??[]);
  if(explicit||physical)warnings.push({a:a.scene_id,b:b.scene_id,book:a.book_id,relation:explicit?"SHARED_EXISTING_SOURCE_ID":"PHYSICAL_SOURCE_OVERLAP",same_event_confirmed:false});
 }
 return warnings;
}

function bridgeLibraries(inputs){
 const scenes=parseIndex(inputs.scene_index).rows.map(r=>({...r,library:"scene",origin_id:r.scene_id,chapters:bridgeChapters(r.chapter_id),line_spans:bridgeSpans(r.location_ref)}));
 const titles=new Map(scenes.filter(r=>r.book_name).map(r=>[bridgeNorm(r.book_name),r.book_id]));const records=[...scenes];const known=new Map(records.map(r=>[r.scene_id,r]));
 function push(library,id,book,chs,desc,status,locator,spans=[],links=[]){
  if(!id||!book||!chs.length)return false;
  const r={scene_id:id,origin_id:id,book_id:book,chapter_id:chs.join(","),chapters:chs,line_spans:spans,function_tag:desc[0]??"",function:desc.slice(1).join(" "),reusable:desc.join(" "),evidence_status:status||"UNKNOWN",location_ref:locator,library,related_ids:links};records.push(r);if(!known.has(id))known.set(id,r);return true;
 }
 const chainRows=bridgeTable(inputs.chain_index,/^CHAIN-R\d+-\d+$/);for(const r of chainRows)push("event_chain",r[0],r[0].match(/R\d+/)[0],bridgeChapters(r[2]),[r[4],r[3]],r[3],r[2]);
 const techRows=bridgeTable(inputs.technique_index,/^TEC-R\d+-\d+$/);for(const r of techRows)push("technique",r[0],r[0].match(/R\d+/)[0],bridgeChapters(r[2].split(/[,，约L]/)[0]),[r[6],r[4],r[5],r[3],r[7]],r[8],r[2],bridgeSpans(r[2]));
 const patRows=bridgeTable(inputs.pattern_index,/^PAT-[A-Z]+-\d+$/);const unresolvedPatterns=[];
 for(const r of patRows){const refs=(r[2].match(/(?:CHAIN-)?R\d+-(?:S)?\d+/g)??[]).map(x=>known.get(x)).filter(Boolean);if(refs.length&&new Set(refs.map(x=>x.book_id)).size===1){const book=refs[0].book_id,chs=[...new Set(refs.flatMap(x=>x.chapters))].sort((a,b)=>a-b);push("pattern",r[0],book,chs,[r[1]],r[3],r[2],refs.flatMap(x=>x.line_spans??[]),refs.map(x=>x.scene_id))}else unresolvedPatterns.push(r[0]);}
 const mechanismRows=bridgeCsv(inputs.v28_mechanisms);
 const tagCatalog=[...new Set(mechanismRows.flatMap(r=>[r.tag_primary,...String(r.tag_secondary??"").split(",")]).map(bridgeNorm).filter(t=>t.length>=2))].sort();
 for(const r of mechanismRows)push("v28_mechanism",r.mechanism_key,r.book_id,bridgeChapters(r.source_chapters||`${r.chapter_start}-${r.chapter_end}`),[r.mechanism_name,r.pressure,r.choice,r.reversal,r.payoff,r.cost_limit,r.tag_primary,r.tag_secondary],r.legacy_review,r.source_chapters,[],[r.source_record_id]);
 for(const r of bridgeCsv(inputs.v28_chapters))push("v28_chapter",r.chapter_id,r.book_id,bridgeChapters(r.chapter_no),[r.title,r.goal,r.obstacle,r.action,r.reversal,r.payoff,r.cost,r.next_hook],r.old_review_status,`${r.chapter_id}; char ${r.start_char}-${r.end_char}; ${r.reading_scope}`,[],[r.beat_id]);
 for(const r of bridgeCsv(inputs.v28_chains))push("v28_chain",r.account_key,r.book_id,bridgeChapters(r.chapter_span),[r.subject,r.verified_observations,r.accounting_boundary],r.review_status,r.chapter_span,[],[r.source_record_id]);
 const prototypes=bridgePrototypeRecords(inputs.prototype_index,inputs.source_event_index,titles);records.push(...prototypes.records);
 // Existing V28 standard tags are the common vocabulary, not a new database or semantic proof.
 for(const r of records){const text=bridgeNorm([r.function_tag,r.function,r.reusable,r.conflict,r.turn,r.result,r.payoff,r.beat,r.form].join("\n"));r.mechanism_tags=tagCatalog.filter(t=>text.includes(t));}
 const uniq=new Map(),conflicts=[];for(const r of records){if(uniq.has(r.scene_id)){if(JSON.stringify(uniq.get(r.scene_id))!==JSON.stringify(r))conflicts.push(r.scene_id);continue}uniq.set(r.scene_id,r)}if(conflicts.length)throw Error("conflicting library IDs "+JSON.stringify(conflicts));
 return {records:[...uniq.values()],titles,unresolvedPatterns,unresolvedPrototypes:prototypes.unresolved,tagCatalog,counts:Object.fromEntries([...new Set(records.map(x=>x.library))].map(k=>[k,records.filter(x=>x.library===k).length]))};
}

function bridgeSources(text,titles){
 const out=[];for(const line of String(text??"").split(/\r?\n/).filter(Boolean)){
  const parts=line.split(/[；;]\s*(?=(?:[A-Za-z0-9_-]+\s*)?《)/);let inherited="";
  for(let p of parts){p=p.trim();if(p.startsWith("《")&&inherited)p=inherited+" "+p;
   if((p.match(/《/g)??[]).length!==1){out.push({raw:p,book:null,chapters:[],spans:[]});continue;}
   const q=bridgeSource(p,titles);if(!q){out.push({raw:p,book:null,chapters:[],spans:[]});continue;}inherited=q.alias;out.push(q);
  }
 }return out;
}

function bridgeCovers(wide,narrow){return narrow.every(x=>wide.some(y=>y[0]<=x[0]&&y[1]>=x[1]));}

function bridgeAliasAnchors(map,titles){
 const anchors=new Map();for(const row of map.slice(1).filter(r=>r[0])){const declared=new Set(String(row[3]??"").split(/\s+/).filter(Boolean));for(const s of bridgeSources(row[6],titles)){if(!declared.has(s.alias)||!s.book||!s.chapters.length||!s.spans.length)continue;
 const key=JSON.stringify([s.book,s.chapters,s.spans]);if(!anchors.has(s.alias))anchors.set(s.alias,new Map());anchors.get(s.alias).set(key,s);
 }}
 return anchors;
}

function bridgeMap(workbook,lib,opts={}){
 const tabs=workbook.sheets??workbook,map=tabs["参考Map"],loc=tabs["参考定位"];if(!Array.isArray(map)||map[0]?.[0]!=="MAP_ID"||!Array.isArray(loc)||loc[0]?.[0]!=="引用")throw Error("workbook missing canonical headers");
 const reference=new Map(loc.slice(1).filter(r=>r[0]).map(r=>[String(r[0]),r]));const records=lib.records,byId=new Map(records.map(r=>[r.scene_id,r]));
 const inactive=new Set(opts.inactive_map_ids??[]),nodes=[],unknown=[],exact=new Map(),physical=new Map(),chapter=new Map(),books=new Map(),functions=new Map(),exactRange=new Map(),origins=new Map(),anchors=bridgeAliasAnchors(map,lib.titles);let recoveredAliases=0;
 const inc=(m,k,id)=>{if(!m.has(k))m.set(k,new Set());m.get(k).add(id)};
 for(const row of map.slice(1).filter(r=>r[0])){
  const id=String(row[0]);if(nodes.some(n=>n.id===id))throw Error("duplicate MAP_ID "+id);
  const active=!inactive.has(id),declared=String(row[3]??"").split(/\s+/).filter(Boolean);
  const descriptions=String(row[7]??"").split(/\r?\n/);
  const parsed=bridgeSources(row[6],lib.titles);const found=new Set(parsed.filter(x=>x.book&&x.chapters.length&&x.spans.length).map(x=>x.alias));
  for(const a of declared.filter(x=>!found.has(x))){const candidates=anchors.get(a);if(!candidates||candidates.size!==1)continue;const anchor=[...candidates.values()][0];const choices=parsed.filter(s=>s.book===anchor.book&&anchor.chapters.every(c=>s.chapters.includes(c))&&bridgeCovers(s.spans,anchor.spans));if(choices.length===1){const s=choices[0];(s.covered_declared_aliases??=[]).push(a);found.add(a);recoveredAliases++;}}
  const unresolved=declared.filter(x=>!found.has(x));
  const sources=[];for(const s of parsed){if(!s||!s.book||!s.chapters.length||!s.spans.length){unknown.push({map_id:id,source:s?.raw??null,reason:"missing_book_chapter_or_line"});continue}
   const mechanism=s.alias==="本轮实读"?descriptions.filter(x=>x.trim().startsWith("本轮机制：")).map(x=>x.trim().slice("本轮机制：".length)).join(" "):descriptions.filter(x=>x.trim().startsWith(s.alias+" ")||x.trim().startsWith(s.alias+"：")).map(x=>x.trim().slice(s.alias.length).trim()).join(" ");
   const key=JSON.stringify([s.book,s.chapters,s.spans,bridgeNorm(mechanism)]),old=origins.get(key)??{book:s.book,chapters:s.chapters,spans:s.spans,mechanism,aliases:new Set(),map_ids:new Set(),active_ids:new Set()};old.aliases.add(s.alias);for(const a of s.covered_declared_aliases??[])old.aliases.add(a);old.map_ids.add(id);if(active)old.active_ids.add(id);origins.set(key,old);
   if(active){inc(books,s.book,id);if(mechanism)inc(functions,bridgeNorm(mechanism),id)}
   const ref=reference.get(s.alias);const linked=new Set([...(s.raw.match(/R\d+-S\d+|CHAIN-R\d+-\d+|TEC-R\d+-\d+/g)??[]),...(declared.filter(x=>byId.has(x)))]);
   // A project alias may only borrow an explicit index pointer if book AND chapter AND original physical reading overlap.
   if(ref&&lib.titles.get(bridgeNorm(ref[2]))===s.book&&bridgeOverlap(s.spans,bridgeSpans([ref[3],ref[8]].join(" ")))&&bridgeIntersect(s.chapters,bridgeChapters(String(ref[3]).split(/L\d/i)[0])))for(const v of String(ref[4]??"").match(/R\d+-S\d+|CHAIN-R\d+-\d+|TEC-R\d+-\d+/g)??[])linked.add(v);
   const matches=[];for(const r of records){if(r.book_id!==s.book||!bridgeIntersect(r.chapters??[],s.chapters))continue;
    const overlap=bridgeOverlap(r.line_spans??[],s.spans),sameRange=overlap&&bridgeCovers(r.line_spans??[],s.spans)&&bridgeCovers(s.spans,r.line_spans??[])&&r.chapters.length===s.chapters.length&&r.chapters.every(c=>s.chapters.includes(c)),sameMechanism=!!mechanism&&[r.function_tag,r.function,r.reusable].some(v=>bridgeNorm(v)===bridgeNorm(mechanism));
    const explicit=linked.has(r.scene_id)||(r.related_ids??[]).some(x=>linked.has(x));
    const kind=explicit&&overlap?"EXPLICIT_LINK_AND_RANGE":overlap&&sameMechanism?"SAME_RECORDED_MECHANISM_AND_RANGE":sameRange?"EXACT_SOURCE_RANGE":overlap?"PHYSICAL_OVERLAP_ONLY":"CHAPTER_ONLY";
    matches.push({id:r.scene_id,kind});if(active){if(kind==="EXPLICIT_LINK_AND_RANGE"||kind==="SAME_RECORDED_MECHANISM_AND_RANGE")inc(exact,r.scene_id,id);else if(overlap){inc(physical,r.scene_id,id);if(sameRange)inc(exactRange,r.scene_id,id)}else inc(chapter,r.scene_id,id)}
   }
   sources.push({...s,mechanism,origin_key:key,match_status:matches.some(x=>["EXPLICIT_LINK_AND_RANGE","SAME_RECORDED_MECHANISM_AND_RANGE"].includes(x.kind))?"LINKED":matches.some(x=>x.kind==="EXACT_SOURCE_RANGE")?"EXACT_SOURCE_RANGE":matches.some(x=>x.kind==="PHYSICAL_OVERLAP_ONLY")?"OVERLAP_ONLY":matches.length?"CHAPTER_ONLY":"UNMAPPED",matches});
  }
  for(const a of unresolved)unknown.push({map_id:id,alias:a,reason:"declared_alias_has_no_parseable_range"});
  nodes.push({id,active,declared,sources,unresolved});
 }
 if([...inactive].some(id=>!nodes.some(n=>n.id===id)))throw Error("unknown explicitly inactive Map ID");
 // Literal historical mechanism text + existing V28 standard tags; one active MAP_ID per tag.
 // Tag overlap is a ranking heuristic, never an identity or source verification.
 const tagHistory=new Map(),labels=new Set([...(lib.tagCatalog??[]),...records.map(r=>bridgeNorm(r.function_tag)).filter(t=>t.length>=3)]);
 for(const tag of labels)for(const [description,ids] of functions){if(description.includes(tag))for(const id of ids)inc(tagHistory,tag,id)}
 const mechanismUse=new Map([...functions].map(([k,v])=>[k,new Set(v)]));for(const [tag,ids] of tagHistory)for(const id of ids)inc(mechanismUse,tag,id);
 const count=m=>Object.fromEntries([...m].map(([k,v])=>[k,v.size]));
 const physicalCounts=new Map(),chapterCounts=new Map();for(const [k,v] of physical)physicalCounts.set(k,new Set([...v].filter(id=>!exact.get(k)?.has(id))));for(const [k,v] of chapter)chapterCounts.set(k,new Set([...v].filter(id=>!exact.get(k)?.has(id)&&!physical.get(k)?.has(id))));
 const originRows=[...origins.values()].map(x=>({...x,aliases:[...x.aliases],map_ids:[...x.map_ids],active_ids:[...x.active_ids]}));
 const overlapping=[];for(let i=0;i<originRows.length;i++)for(let j=i+1;j<originRows.length;j++){const a=originRows[i],b=originRows[j];if(a.book===b.book&&bridgeIntersect(a.chapters,b.chapters)&&bridgeOverlap(a.spans,b.spans))overlapping.push({a:a.aliases,b:b.aliases,book:a.book,same_mechanism:!!a.mechanism&&bridgeNorm(a.mechanism)===bridgeNorm(b.mechanism),status:"PHYSICAL_SOURCE_OVERLAP_REVIEW",active_maps:[...new Set([...a.active_ids,...b.active_ids])].length})}
 return {nodes,unknown,origin_rows:originRows,overlapping,usage:{used:count(exact),source_overlap:count(physicalCounts),chapter_overlap:count(chapterCounts),used_books:count(books),used_functions:count(mechanismUse),literal_function_overlap:count(tagHistory),exact_source_range_use:count(exactRange)},summary:{map_rows:nodes.length,active:nodes.filter(n=>n.active).length,inactive:nodes.filter(n=>!n.active).length,source_mentions:nodes.reduce((s,n)=>s+n.sources.length,0),origin_groups:origins.size,repeat_origin_groups:originRows.filter(x=>x.active_ids.length>1).length,overlapping_pairs:overlapping.length,linked_sources:nodes.flatMap(n=>n.sources).filter(x=>x.match_status==="LINKED").length,exact_source_range:nodes.flatMap(n=>n.sources).filter(x=>x.match_status==="EXACT_SOURCE_RANGE").length,exact_source_range_candidate_ids:exactRange.size,mechanism_labels_with_history:tagHistory.size,overlap_only:nodes.flatMap(n=>n.sources).filter(x=>x.match_status==="OVERLAP_ONLY").length,chapter_only:nodes.flatMap(n=>n.sources).filter(x=>x.match_status==="CHAPTER_ONLY").length,unmapped:nodes.flatMap(n=>n.sources).filter(x=>x.match_status==="UNMAPPED").length,unparsed:unknown.length,recovered_declared_aliases:recoveredAliases,exact_candidate_ids:exact.size,physical_candidate_ids:physical.size,chapter_candidate_ids:chapter.size}};
}

function bridgeRounds(workbook,opts={}){
 const tabs=workbook.sheets??workbook,rows=tabs["执行记录"],currentRoot=String(tabs["使用说明"]?.[0]?.[2]??"").trim(),root=String(opts.frozen_task_root??currentRoot).trim();if(!root||!currentRoot||!Array.isArray(rows)||rows[0]?.[0]!=="次序")throw Error("missing stable task root/receipt table");
 const stage=String(opts.stage??"XID10"),aliases=new Set([root,...(opts.task_aliases??[])]),rounds=new Map(),unlinked=[],out_of_scope=[];if(!/^XID\d+$/i.test(stage))throw Error("stage must be an existing XID");
 if(root!==currentRoot&&!aliases.has(currentRoot))unlinked.push({reason:"current_batch_not_linked_to_frozen_task",current_root:currentRoot});if(!rows.slice(1).some(r=>String(r[0]??"").trim()===root))unlinked.push({reason:"missing_original_freeze_receipt",root});
 const defs=opts.defects??{};const keys=Object.keys(defs);if(keys.some(k=>!Array.isArray(defs[k])||!defs[k].length))throw Error("defect aliases must be explicit");
 for(const [i,r] of rows.slice(1).entries()){const title=String(r[0]??""),body=r.join("\n");if(!/收敛轮|ROUND\s*[:=]/i.test(title))continue;const identity=title.split(/\s*[/｜|]\s*/)[0].trim();
  const stages=[...title.matchAll(/\bXID\d+\b/gi)].map(m=>m[0].toUpperCase());if(!aliases.has(identity)){out_of_scope.push({row:i+2,reason:"other_task"});continue}if(stages.length&&!stages.includes(stage.toUpperCase())){out_of_scope.push({row:i+2,reason:"other_stage"});continue}
  const match=title.match(/(?:作者)?收敛轮\s*(\d+)|ROUND\s*[:=]\s*(\d+)/i);if(!match||stages.length!==1){unlinked.push({row:i+2,title,reason:"unconfirmed_stage_or_round_within_task"});continue}
  const n=Number(match[1]??match[2]);if(!Number.isSafeInteger(n)||n<1)throw Error("invalid round");
  const defects=keys.filter(k=>[k,...defs[k]].some(a=>body.includes(a)));
  if(!rounds.has(n))rounds.set(n,{round:n,rows:[],defects:new Set(),statuses:new Set()});const q=rounds.get(n);q.rows.push(i+2);defects.forEach(k=>q.defects.add(k));q.statuses.add(String(r[2]??""));
 }
 const list=[...rounds.values()].sort((a,b)=>a.round-b.round).map(r=>({...r,defects:[...r.defects],statuses:[...r.statuses]}));const limit=opts.round_limit;
 if(limit!=null&&(!Number.isSafeInteger(limit)||limit<1))throw Error("invalid existing round limit");
 const proposed=opts.proposed_round;const max=list.at(-1)?.round??0;const issue=proposed==null?null:!Number.isSafeInteger(proposed)||proposed<1?"INVALID":unlinked.length?"IDENTITY_REVIEW_REQUIRED":rounds.has(proposed)?"EXISTING_ROUND_RESUME_NOT_NEW":proposed!==max+1?"NONCONTIGUOUS_ROUND_REVIEW":limit!=null&&proposed>limit?"EXISTING_LIMIT_REACHED":"NEXT_RECORDED_ROUND";
 const defect_history=Object.fromEntries(keys.map(k=>[k,list.filter(r=>r.defects.includes(k)).map(r=>({round:r.round,rows:r.rows}))]));
 return {root,current_root:currentRoot,stage,rounds:list,defect_history,unique_rounds:list.length,max_round:max,existing_limit:limit??null,unlinked,out_of_scope,proposed_round:proposed??null,decision:issue,automatic_release:false,note:"Read-only diagnostic over existing receipts. Keep root and XID stable; record new receipts in existing execution table. Explicit task aliases require verified original identity. Historical pre-convergence R-version labels are not author convergence round receipts."};
}

function bridgeRun(workbook,inputs,opts={}){
 const lib=bridgeLibraries(inputs),map=bridgeMap(workbook,lib,opts),q=opts.query??{};
 const usage={...q,used:map.usage.used,source_overlap:map.usage.source_overlap,chapter_overlap:map.usage.chapter_overlap,used_books:map.usage.used_books,used_functions:map.usage.used_functions};
 const baseline=select(lib.records,{...q,used:{},used_books:{},used_functions:{},source_overlap:{},chapter_overlap:{}}),selected=select(lib.records,usage);
 const by_library=Object.fromEntries(Object.keys(lib.counts).map(k=>[k,select(lib.records.filter(r=>r.library===k),{...usage,limit:Math.min(q.limit??12,2),reverse_limit:1})]));
 return {library_counts:lib.counts,unresolved_patterns:lib.unresolvedPatterns,unresolved_prototypes:lib.unresolvedPrototypes,map,baseline,selected,by_library,candidate_source_warnings:bridgeCandidateWarnings(lib.records,[selected,...Object.values(by_library)]),rounds:bridgeRounds(workbook,opts.rounds??{}),automatic_release:false};
}

const [cmd,a,b]=process.argv.slice(2);
try { let out; if(cmd==='--self-test')out=selfTest();else if(cmd==='select'){const p=parseIndex(readFileSync(a,'utf8'));out={...select(p.rows,JSON.parse(readFileSync(b,'utf8'))),duplicate_ids:p.duplicates};}else if(cmd==='score')out=score(JSON.parse(readFileSync(a,'utf8')));else if(cmd==='stats')out=eventStats(JSON.parse(readFileSync(a,'utf8')));else if(cmd==='rounds'){const c=JSON.parse(readFileSync(a,'utf8')),w=JSON.parse(readFileSync(c.workbook,'utf8'));out=bridgeRounds(w,c.options??{});}else if(cmd==='bridge'){const c=JSON.parse(readFileSync(a,'utf8')),w=JSON.parse(readFileSync(c.workbook,'utf8')),inputs=Object.fromEntries(Object.entries(c.libraries).map(([k,p])=>[k,readFileSync(p,'utf8')]));out=bridgeRun(w,inputs,c.options??{});}else throw Error('usage: --self-test | select index.jsonl query.json | score scores.json | stats events.json | bridge config.json | rounds config.json');console.log(JSON.stringify(out,null,2)); } catch(e){console.error(String(e));process.exitCode=1;}

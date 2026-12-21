// XID辅助结构校验器 V1（明确重建，非历史check_xid.py原件）
// 依据：通用创作流程第15—35行；原R9.106回执136、139行。
// 用法：node xid_structure_validator.mjs --self-test
// 或 node xid_structure_validator.mjs batch.json
// 输入：见selfTest fixture；TEST数据仅示例，不得作为实际证据。
// 历史回执复算与结构校验分离。永不自动放行创作。
import {readFileSync} from "node:fs";
import {pathToFileURL} from "node:url";
function validateXid(batch) {
  // Structure only. All evidence, quality decisions and approvals remain human/editorial assertions.
  const issues=[], error=(code,detail)=>issues.push({code,detail});
  const obj=v=>v!==null&&typeof v==="object"&&!Array.isArray(v);
  const str=v=>typeof v==="string"&&v.trim().length>0;
  const arr=v=>Array.isArray(v)?v:[];
  const seteq=(a,b)=>a.length===b.length&&new Set(a).size===a.length&&a.every(x=>b.includes(x));
  const evidence=e=>obj(e)&&str(e.source)&&str(e.locator)&&str(e.result);
  const validEvidence=r=>arr(r.evidence).length>0&&arr(r.evidence).every(evidence);
  if(!obj(batch)) return {status:"FAIL",issues:[{code:"INVALID_INPUT",detail:"batch must be an object"}],creative_release:false};
  const mode=batch.mode,plan=["PLAN","SCOPED_PLAN"].includes(mode),write=["WRITE","SCOPED_WRITE"].includes(mode);
  const expected=plan?Array.from({length:12},(_,i)=>i+1):write?[13,14,15,16,17]:[];
  if(!expected.length)error("MODE",mode);
  if(!str(batch.batch_id)||!str(batch.flow_version)||!str(batch.baseline)||!str(batch.freeze_receipt))error("FREEZE","Missing batch_id, flow_version, baseline or prior freeze receipt");
  if(!seteq(arr(batch.expected),expected))error("EXPECTED_SET","Expected set must equal mode contract");
  if((mode==="SCOPED_PLAN"||mode==="SCOPED_WRITE")&&!str(batch.scope))error("SCOPE","Scoped mode requires explicit boundary");
  const chapters=arr(batch.chapters);
  if(!chapters.length||chapters.some(n=>!Number.isSafeInteger(n)||n<1)||new Set(chapters).size!==chapters.length)error("CHAPTER_SET","Missing or invalid frozen chapter set");
  const current=new Map(),history=[];
  for(const r of arr(batch.records)){
    if(!obj(r)){error("RECORD","Invalid record");continue;}
    if(r.historical===true){history.push(r.code);continue;}
    if(!expected.includes(r.code)){error("OUT_OF_SCOPE",r.code);continue;}
    if(!current.has(r.code))current.set(r.code,[]);
    current.get(r.code).push(r);
  }
  const done=[],pass=[],invalidEvidence=[];
  for(const code of expected){
    const rows=current.get(code)||[];
    if(rows.length!==1){error(rows.length?"DUPLICATE":"MISSING",code);continue;}
    const r=rows[0];
    if(!["DONE","PARTIAL","PENDING","REWORK"].includes(r.execution))error("EXECUTION_ENUM",code);
    if(!["PASS","FAIL","HOLD","REWORK","BLOCKER","UNKNOWN"].includes(r.quality))error("QUALITY_ENUM",code);
    if(r.batch_id!==batch.batch_id||!str(r.version)){error("RECORD_IDENTITY",code);continue;}
    if(!arr(r.chapters).length||new Set(r.chapters).size!==r.chapters.length||r.chapters.some(n=>!chapters.includes(n))){error("RECORD_CHAPTERS",code);continue;}
    if(!validEvidence(r)){invalidEvidence.push(code);error("EVIDENCE_FIELDS",code);continue;}
    if(r.execution==="DONE"){done.push(code);if(r.quality==="PASS")pass.push(code);}
    if(r.quality==="BLOCKER")error("BLOCKER",code);
  }
  const coverage=arr(batch.chapter_coverage),covered=new Set();
  for(const c of coverage){
    if(!obj(c)||!chapters.includes(c.chapter)||covered.has(c.chapter)){error("CHAPTER_COVERAGE_DUPLICATE_OR_OUTSIDE",c?.chapter);continue;}
    covered.add(c.chapter);
    if(!evidence(c.evidence))error("CHAPTER_EVIDENCE",c.chapter);
    if(!["ASSIGNED","SKIP","REVIEWED"].includes(c.status)||c.status==="SKIP"&&!str(c.reason))error("CHAPTER_STATUS",c.chapter);
    if(plan&&c.status==="REVIEWED")error("PLAN_FUN_STATUS",c.chapter);
  }
  for(const n of chapters)if(!covered.has(n))error("CHAPTER_MISSING",n);
  const cards=arr(batch.cards),written=arr(batch.card_readback),ids=new Map(),actual=new Map();
  if(!Array.isArray(batch.cards)||!Array.isArray(batch.card_readback))error("CARD_REGISTER","Explicit frozen cards and readback arrays required, even if empty");
  for(const c of cards){
    if(!obj(c)||!str(c.id)||ids.has(c.id)||!chapters.includes(c.chapter)||!arr(c.reference_ids).length||!c.reference_ids.every(str)){error("CARD_INVALID",c?.id);continue;}
    ids.set(c.id,c);
  }
  for(const c of written){
    if(!obj(c)||!str(c.id)||actual.has(c.id)||!ids.has(c.id)){error("CARD_READBACK_UNEXPECTED",c?.id);continue;}
    actual.set(c.id,c);
    const original=ids.get(c.id);
    if(c.chapter!==original.chapter||!seteq(arr(c.reference_ids),original.reference_ids)||!evidence(c.evidence))error("CARD_READBACK_MISMATCH",c.id);
  }
  for(const id of ids.keys())if(!actual.has(id))error("CARD_MISSING",id);
  if(plan)for(const c of coverage)if(obj(c)&&c.status==="ASSIGNED"&&![...ids.values()].some(x=>x.chapter===c.chapter))error("ASSIGNED_WITHOUT_CARD",c.chapter);
  if(plan)for(const c of ids.values())if(!coverage.some(x=>obj(x)&&x.chapter===c.chapter&&x.status==="ASSIGNED"))error("CARD_WITHOUT_ASSIGNMENT",c.id);
  if(write){
    const approval=batch.plan_approval;
    if(!obj(approval)||approval.status!=="PASS"||!evidence(approval.evidence)||!chapters.every(n=>arr(approval.chapters).includes(n))||!evidence(batch.writing_authorization))error("PLAN_OR_WRITE_APPROVAL","Corresponding approved PLAN/D6 and separate writing authorization required");
  }
  if(!Array.isArray(batch.warnings))error("WARNING_REGISTER","Explicit warning register required");
  for(const w of arr(batch.warnings)){
    if(!obj(w)||!str(w.id)||!["BLOCKER","MAJOR","MINOR"].includes(w.severity)||!["OPEN","CLOSED"].includes(w.status))error("WARNING_INVALID",w?.id);
    else if(w.severity==="BLOCKER"&&w.status==="OPEN")error("OPEN_BLOCKER",w.id);
    else if(w.status==="CLOSED"&&!evidence(w.resolution))error("WARNING_CLOSURE_EVIDENCE",w.id);
  }
  const missing_done=expected.filter(x=>!done.includes(x)),missing_pass=expected.filter(x=>!pass.includes(x));
  const rate=n=>expected.length?Math.round(n/expected.length*10000)/100:null;
  return {status:!issues.length&&!missing_done.length&&!missing_pass.length?"STRUCTURE_PASS":"FAIL",expected,done,pass,missing_done,missing_pass,invalidEvidence,execution_percent:rate(done.length),quality_percent:rate(pass.length),historical_ignored:history,issues,creative_release:false,limit:"结构与字段检查，不证明证据真实，不代替D6/W4、评分、参考率、30模块、作者审批及其他硬门。"};
}
function recountHistorical018(line){
  const rows=[...line.matchAll(/(?:^|[；】])\s*(\d{2})\s+(DONE|PARTIAL|PENDING|REWORK)\/(PASS|REWORK|FAIL|HOLD|BLOCKER|UNKNOWN)/g)].map(m=>({code:Number(m[1]),execution:m[2],quality:m[3]}));
  const expected=Array.from({length:12},(_,i)=>i+1);
  const done=expected.filter(c=>rows.filter(r=>r.code===c).length===1&&rows.some(r=>r.code===c&&r.execution==="DONE"));
  const pass=done.filter(c=>rows.some(r=>r.code===c&&r.quality==="PASS"));
  return {rows,recorded:rows.length,recorded_done:done,explicit_quality_pass:pass,execution_upper_bound:done.length/12*100,explicit_pass_percent:pass.length/12*100,creative_release:false,limit:"只复算原回执字面登记，不承认旧证据自动有效。"};
}
function selfTest(){
 const ev={source:"TEST_ONLY",locator:"L1",result:"synthetic"};
 const fixture=()=>({batch_id:"TEST",flow_version:"TEST",baseline:"TEST",freeze_receipt:"TEST",mode:"SCOPED_PLAN",scope:"TEST only",expected:Array.from({length:12},(_,i)=>i+1),chapters:[1,2],records:Array.from({length:12},(_,i)=>({code:i+1,batch_id:"TEST",version:"TEST",execution:"DONE",quality:"PASS",evidence:[ev],chapters:[1,2]})),chapter_coverage:[{chapter:1,status:"ASSIGNED",evidence:ev},{chapter:2,status:"SKIP",reason:"TEST",evidence:ev}],cards:[{id:"FUN-TEST",chapter:1,reference_ids:["REF-TEST"]}],card_readback:[{id:"FUN-TEST",chapter:1,reference_ids:["REF-TEST"],evidence:ev}],warnings:[]});
 const test=(name,change,predicate)=>{const b=fixture();change(b);const r=validateXid(b);return {name,pass:predicate(r),status:r.status,done:r.done?.length,quality:r.pass?.length,issues:r.issues.map(x=>x.code)}};
 const fails=r=>r.status==="FAIL";
 return [
 test("positive",()=>{},r=>r.status==="STRUCTURE_PASS"&&!r.creative_release),
 test("missing04",b=>b.records.splice(3,1),r=>fails(r)&&r.done.length===11),
 test("duplicate04",b=>b.records.push({...b.records[3]}),r=>fails(r)&&r.done.length===11),
 test("historical_duplicate",b=>b.records.push({...b.records[3],historical:true}),r=>r.status==="STRUCTURE_PASS"),
 test("out_of_scope",b=>b.records.push({...b.records[3],code:13}),fails),
 test("no_evidence07",b=>b.records[6].evidence=[],r=>fails(r)&&r.done.length===11),
 test("quality_FAIL08",b=>b.records[7].quality="FAIL",r=>fails(r)&&r.done.length===12&&r.pass.length===11),
 test("partial03",b=>b.records[2].execution="PARTIAL",r=>fails(r)&&r.done.length===11),
 test("reduced_expected",b=>b.expected.pop(),fails),
 test("chapter_missing",b=>b.chapter_coverage.pop(),fails),
 test("card_missing",b=>b.card_readback=[],fails),
 test("reference_mismatch",b=>b.card_readback[0].reference_ids=["BAD"],fails),
 test("skip_no_reason",b=>b.chapter_coverage[1].reason="",fails),
 test("blocker",b=>b.warnings.push({id:"W05",severity:"BLOCKER",status:"OPEN"}),fails),
 test("write_without_approval",b=>{b.mode="WRITE";b.expected=[13,14,15,16,17];b.records=b.records.slice(0,5).map((r,i)=>({...r,code:13+i}));},fails),
 test("write_with_approval",b=>{b.mode="WRITE";b.expected=[13,14,15,16,17];b.records=b.records.slice(0,5).map((r,i)=>({...r,code:13+i}));b.plan_approval={status:"PASS",chapters:[1,2],evidence:ev};b.writing_authorization=ev;},r=>r.status==="STRUCTURE_PASS"&&!r.creative_release)
 ];
}
export {validateXid,recountHistorical018,selfTest};
if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href){
 const arg=process.argv[2];
 try {
  const result=arg==="--self-test"?selfTest():validateXid(JSON.parse(readFileSync(arg,"utf8")));
  console.log(JSON.stringify(result,null,2));
  process.exitCode=Array.isArray(result)?(result.every(x=>x.pass)?0:1):(result.status==="STRUCTURE_PASS"?0:1);
 } catch(e){console.error(String(e));process.exitCode=2;}
}

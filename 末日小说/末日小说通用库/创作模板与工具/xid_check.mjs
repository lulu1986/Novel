// 新建辅助校验器（不是历史 check_xid.py 原件）。合同：通用创作流程XID01—17。Node.js 18+，无外部依赖。
// 用法：node xid_check.mjs --self-test；node xid_check.mjs <ledger.json>。输入字段见 validateXid，checked必须有实际读证。
import fs from 'node:fs';
import {pathToFileURL} from 'node:url';
function validateXid(input) {
  // 结构与证据登记校验，不是文学质量判定或授权系统。
  const errors = [], warnings = [];
  if (!input || typeof input !== "object") return {errors:["INPUT_REQUIRED"],candidate_for_human_review:false};
  const mode = input.mode, plan = mode==="PLAN" || mode==="SCOPED_PLAN", write = mode==="WRITE" || mode==="SCOPED_WRITE";
  if (!plan && !write) errors.push("MODE_INVALID");
  const required = Array.from({length:plan?12:write?5:0},(_,i)=>i+(plan?1:13));
  const other = Array.from({length:17},(_,i)=>i+1).filter(x=>!required.includes(x));
  const expected = Array.isArray(input.expected)?input.expected:[];
  if(JSON.stringify([...expected].sort((a,b)=>a-b))!==JSON.stringify(required)) errors.push("EXPECTED_SET_INVALID");
  if(typeof input.batch_id!=="string"||!input.batch_id.trim()) errors.push("BATCH_ID_REQUIRED");
  const chapters=Array.isArray(input.chapters)?input.chapters:[];
  const unique=new Set(chapters);
  if(!chapters.length||chapters.some(x=>!Number.isInteger(x)||x<=0)||unique.size!==chapters.length)errors.push("CHAPTER_SET_INVALID");
  const statuses=new Set(["DONE","PARTIAL","PENDING","REWORK","NOT_DUE"]);
  const qualities=new Set(["PASS","FAIL","HOLD","REWORK","NOT_DUE"]);
  const by=new Map();
  for(const row of Array.isArray(input.rows)?input.rows:[]){
    if(!row||!Number.isInteger(row.code)||row.code<1||row.code>17){errors.push("ROW_CODE_INVALID");continue;}
    if(row.historical===true)continue; // 历史记录仅作追溯，不能当现行凭证
    if(!by.has(row.code))by.set(row.code,[]);
    by.get(row.code).push(row);
    if(!statuses.has(row.status)||!qualities.has(row.quality))errors.push("STATE_INVALID:"+row.code);
    if(other.includes(row.code)&&(row.status!=="NOT_DUE"||row.quality!=="NOT_DUE"))errors.push("OUT_OF_SCOPE:"+row.code);
    if(required.includes(row.code)&&row.status==="NOT_DUE")errors.push("REQUIRED_NOT_DUE:"+row.code);
  }
  const registered=[],reported_done=[],reported_pass=[],valid_done=[],valid_pass=[],duplicate=[],unverified=[];
  for(const code of required){
    const rr=by.get(code)||[];
    if(rr.length===0)continue;
    registered.push(code);
    if(rr.length!==1){duplicate.push(code);errors.push("DUPLICATE_CURRENT:"+code);continue;}
    const r=rr[0];
    if(r.status!=="DONE"){
      if(r.quality==="PASS")errors.push("PASS_WITHOUT_DONE:"+code);
      continue;
    }
    reported_done.push(code);if(r.quality==="PASS")reported_pass.push(code);
    const evidence=Array.isArray(r.evidence)?r.evidence:[];
    const validEvidence=evidence.length>0&&evidence.every(e=>e&&typeof e.locator==="string"&&e.locator.trim()&&e.checked===true);
    if(!validEvidence){unverified.push(code);continue;}
    if(r.chapters && (!Array.isArray(r.chapters)||r.chapters.some(x=>!unique.has(x)))){errors.push("ROW_CHAPTER_OUTSIDE:"+code);continue;}
    valid_done.push(code);
    if(r.quality==="PASS")valid_pass.push(code);
  }
  for(const [code,rr] of by)if(other.includes(code)&&rr.length>1)errors.push("DUPLICATE_OUT_OF_SCOPE:"+code);
  const subtract=(a,b)=>a.filter(x=>!b.includes(x));
  const scan=Array.isArray(input.chapter_scan)?input.chapter_scan:[];
  const scanBy=new Map();
  for(const r of scan){
    if(!r||!unique.has(r.chapter)){errors.push("SCAN_CHAPTER_OUTSIDE");continue;}
    if(scanBy.has(r.chapter))errors.push("SCAN_DUPLICATE:"+r.chapter);
    scanBy.set(r.chapter,r);
    if(!["ASSIGNED","SKIP","REVIEWED"].includes(r.state)||typeof r.evidence!=="string"||!r.evidence.trim())errors.push("SCAN_EVIDENCE_INVALID:"+r.chapter);
  }
  const missing_chapters=chapters.filter(x=>!scanBy.has(x));
  const cardExpected=Array.isArray(input.fun_expected)?input.fun_expected:[];
  const cardWritten=Array.isArray(input.fun_written)?input.fun_written:[];
  const key=c=>c&&typeof c.id==="string"&&c.id.trim()&&Number.isInteger(c.chapter)&&unique.has(c.chapter)?c.id+"@"+c.chapter:null;
  const eKeys=cardExpected.map(key),wKeys=cardWritten.map(key);
  if([...eKeys,...wKeys].some(k=>!k))errors.push("FUN_INVALID");
  if(new Set(eKeys).size!==eKeys.length||new Set(cardExpected.map(c=>c?.id)).size!==cardExpected.length)errors.push("FUN_EXPECTED_DUPLICATE");
  if(new Set(wKeys).size!==wKeys.length||new Set(cardWritten.map(c=>c?.id)).size!==cardWritten.length)errors.push("FUN_WRITTEN_DUPLICATE");
  const missing_fun=eKeys.filter(k=>!wKeys.includes(k)),extra_fun=wKeys.filter(k=>!eKeys.includes(k));
  if(!Array.isArray(input.fun_expected)||!Array.isArray(input.fun_written))errors.push("FUN_SETS_NOT_DECLARED");
  if(missing_chapters.length)warnings.push("CHAPTER_SCAN_INCOMPLETE");
  if(missing_fun.length||extra_fun.length)errors.push("FUN_MAPPING_MISMATCH");
  for(const c of cardWritten)if(!c||typeof c.evidence!=="string"||!c.evidence.trim())errors.push("FUN_WRITEBACK_EVIDENCE_MISSING");
  if(plan)for(const r of scan){
    if(r?.state==="ASSIGNED"&&!cardExpected.some(c=>c?.chapter===r.chapter))errors.push("ASSIGNED_WITHOUT_CARD:"+r.chapter);
    if(r?.state==="SKIP"&&cardExpected.some(c=>c?.chapter===r.chapter))errors.push("SKIP_WITH_CARD:"+r.chapter);
    if(r?.state==="REVIEWED")errors.push("PLAN_SCAN_NOT_CLASSIFIED:"+r.chapter);
  }
  const blockers=Array.isArray(input.blockers)?input.blockers:null;
  if(blockers===null)errors.push("BLOCKERS_NOT_DECLARED");
  const manual=input.manual_gates||{};
  const gateKeys=plan?["author_lock","reference_evidence","continuity","quality_review","all_applicable_hard_gates"]:["approved_plan","reference_evidence","continuity","quality_review","all_applicable_hard_gates","author_write_authorization"];
  const gate_missing=gateKeys.filter(k=>!(manual[k]?.passed===true&&typeof manual[k]?.evidence==="string"&&manual[k].evidence.trim()));
  const pct=n=>required.length?Number((100*n/required.length).toFixed(2)):0;
  const structurally_ready=errors.length===0&&valid_done.length===required.length&&valid_pass.length===required.length&&missing_chapters.length===0&&missing_fun.length===0&&extra_fun.length===0;
  return {mode,expected:required,registered,reported_done,reported_pass,valid_done,valid_pass,
    missing_or_incomplete:subtract(required,valid_done),quality_not_passed:subtract(required,valid_pass),unverified,duplicate,
    recorded_done_percent:pct(reported_done.length),recorded_pass_percent:pct(reported_pass.length),execution_percent:pct(valid_done.length),quality_percent:pct(valid_pass.length),
    missing_chapters,missing_fun,extra_fun,errors,warnings,gate_missing,blockers:blockers??["UNDECLARED"],
    structurally_ready,candidate_for_human_review:structurally_ready&&blockers?.length===0&&gate_missing.length===0,
    full_release_authorized:false,notice:"仅结构与凭证登记核验；checked和manual_gates须来自实际人工/AI读证，不由本程序证明。专项不放行全量创作，任何模式均不自动授权写作或发布。"};
}
function selfTest(){
 const base=()=>({batch_id:"TEST",mode:"PLAN",expected:Array.from({length:12},(_,i)=>i+1),chapters:[118,119],
 rows:Array.from({length:12},(_,i)=>({code:i+1,status:"DONE",quality:"PASS",evidence:[{locator:"fixture",checked:true}]})),
 chapter_scan:[{chapter:118,state:"ASSIGNED",evidence:"fixture"},{chapter:119,state:"SKIP",evidence:"fixture"}],
 fun_expected:[{id:"F001",chapter:118}],fun_written:[{id:"F001",chapter:118,evidence:"fixture"}],blockers:[],
 manual_gates:Object.fromEntries(["author_lock","reference_evidence","continuity","quality_review","all_applicable_hard_gates"].map(k=>[k,{passed:true,evidence:"fixture"}]))});
 const cases=[
 ["complete",()=>{},r=>r.candidate_for_human_review&&!r.full_release_authorized],
 ["missing04",x=>x.rows=x.rows.filter(r=>r.code!==4),r=>r.execution_percent===91.67&&!r.candidate_for_human_review],
 ["duplicate04",x=>x.rows.push({...x.rows[3]}),r=>r.duplicate.includes(4)&&r.execution_percent===91.67],
 ["empty07",x=>x.rows[6].evidence=[],r=>r.execution_percent===91.67],
 ["unchecked07",x=>x.rows[6].evidence[0].checked=false,r=>r.execution_percent===91.67],
 ["quality08",x=>x.rows[7].quality="FAIL",r=>r.execution_percent===100&&r.quality_percent===91.67],
 ["partial03",x=>{x.rows[2].status="PARTIAL";x.rows[2].quality="REWORK"},r=>r.execution_percent===91.67],
 ["required_not_due",x=>{x.rows[2].status="NOT_DUE";x.rows[2].quality="NOT_DUE"},r=>r.errors.includes("REQUIRED_NOT_DUE:3")],
 ["out_of_scope",x=>x.rows.push({code:13,status:"DONE",quality:"PASS",evidence:[{locator:"x",checked:true}]}),r=>r.errors.includes("OUT_OF_SCOPE:13")],
 ["shrink_denominator",x=>x.expected.pop(),r=>r.errors.includes("EXPECTED_SET_INVALID")],
 ["chapter_gap",x=>x.chapter_scan.pop(),r=>r.missing_chapters.includes(119)&&!r.candidate_for_human_review],
 ["wrong_fun_chapter",x=>x.fun_written[0].chapter=119,r=>r.errors.includes("FUN_MAPPING_MISMATCH")],
 ["blocker",x=>x.blockers.push("W05"),r=>!r.candidate_for_human_review],
 ["manual_gate_absent",x=>delete x.manual_gates.reference_evidence,r=>!r.candidate_for_human_review],
 ["historical_duplicate",x=>x.rows.push({...x.rows[3],historical:true}),r=>r.structurally_ready],
 ["write_no_approved_plan",x=>{x.mode="WRITE";x.expected=[13,14,15,16,17];x.rows=x.rows.slice(0,5).map((r,i)=>({...r,code:13+i}));x.chapter_scan.forEach(r=>r.state="REVIEWED")},r=>r.structurally_ready&&r.gate_missing.includes("approved_plan")&&!r.candidate_for_human_review],
 ["scoped_never_releases",x=>x.mode="SCOPED_PLAN",r=>r.candidate_for_human_review&&!r.full_release_authorized]
 ];
 return cases.map(([name,mutate,check])=>{const x=base();mutate(x);const r=validateXid(x);return {name,pass:!!check(r)}});
}
export {validateXid,selfTest};
if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href){
 const arg=process.argv[2];
 if(arg==='--self-test'){const r=selfTest();console.log(JSON.stringify(r,null,2));if(r.some(x=>!x.pass))process.exitCode=1;}
 else if(arg){const r=validateXid(JSON.parse(fs.readFileSync(arg,'utf8')));console.log(JSON.stringify(r,null,2));if(!r.candidate_for_human_review)process.exitCode=1;}
 else {console.error('Usage: node xid_check.mjs --self-test | ledger.json');process.exitCode=2;}
}

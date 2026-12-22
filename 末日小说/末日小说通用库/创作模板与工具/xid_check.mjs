// XID辅助校验器 V2：合并旧原型及现行工具全部必要门禁，非历史check_xid.py原件。唯一现行入口。
// Node.js 18+；--self-test 或 ledger.json；输入格式见selfTest（测试证据不得用于实创作）。历史018只用recountHistorical018复算。
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
function validateXid(b){
 const issues=[],err=(code,detail)=>issues.push({code,detail}),obj=v=>v!==null&&typeof v==="object"&&!Array.isArray(v),str=v=>typeof v==="string"&&v.trim().length>0,arr=v=>Array.isArray(v)?v:[],seteq=(a,b)=>a.length===b.length&&new Set(a).size===a.length&&a.every(x=>b.includes(x));
 if(!obj(b))return {status:"FAIL",issues:[{code:"INVALID_INPUT"}],creative_release:false};
 const ev=e=>obj(e)&&str(e.source)&&str(e.locator)&&str(e.result)&&e.checked===true;
 const plan=["PLAN","SCOPED_PLAN"].includes(b.mode),write=["WRITE","SCOPED_WRITE"].includes(b.mode),expected=plan?Array.from({length:12},(_,i)=>i+1):write?[13,14,15,16,17]:[];
 if(!expected.length)err("MODE",b.mode);
 if(![b.batch_id,b.flow_version,b.baseline,b.scope,b.authorization,b.freeze_receipt].every(str))err("FREEZE","Missing batch, flow version, baseline, scope, authorization or prior saved freeze receipt");
 if(!seteq(arr(b.expected),expected))err("EXPECTED_SET","Frozen denominator must match mode");
 const ch=arr(b.chapters);if(!ch.length||ch.some(n=>!Number.isSafeInteger(n)||n<1)||new Set(ch).size!==ch.length)err("CHAPTER_SET");
 if(!Array.isArray(b.records))err("RECORDS_REQUIRED");
 const current=new Map(),ignored=[];
 for(const r of arr(b.records)){
 if(!obj(r)||!Number.isInteger(r.code)||r.code<1||r.code>17){err("RECORD_CODE");continue}
 if(r.historical===true){ignored.push(r.code);continue}
 if(!current.has(r.code))current.set(r.code,[]);
 current.get(r.code).push(r);
 if(!expected.includes(r.code)){if(r.execution!=="NOT_DUE"||r.quality!=="NOT_DUE"||!str(r.reason)||r.batch_id!==b.batch_id||!str(r.version))err("OUT_OF_SCOPE",r.code);continue}
 }
 const done=[],pass=[],reported_done=[],reported_pass=[],unverified=[];
 for(const [code,rs] of current)if(rs.length!==1)err("DUPLICATE_CURRENT",code);
 for(const code of expected){const rs=current.get(code)||[];if(rs.length!==1){if(!rs.length)err("MISSING",code);continue}const r=rs[0];
 if(!["DONE","PARTIAL","PENDING","REWORK"].includes(r.execution)||!["PASS","FAIL","HOLD","REWORK","BLOCKER","UNKNOWN"].includes(r.quality)){err("STATE",code);continue}
 if(r.quality==="BLOCKER")err("BLOCKER",code);
 if(r.execution!=="DONE"&&r.quality==="PASS")err("PASS_WITHOUT_DONE",code);
 if(r.execution==="DONE"){reported_done.push(code);if(r.quality==="PASS")reported_pass.push(code);}
 if(r.batch_id!==b.batch_id||!str(r.version)||!str(r.sequence)||!str(r.next_or_resolution)){err("RECORD_IDENTITY",code);continue}
 if(!arr(r.chapters).length||new Set(r.chapters).size!==r.chapters.length||r.chapters.some(n=>!ch.includes(n))){err("RECORD_CHAPTERS",code);continue}
 if(!arr(r.evidence).length||!r.evidence.every(ev)){unverified.push(code);err("EVIDENCE_UNVERIFIED",code);continue}
 if(r.execution==="DONE"){done.push(code);if(r.quality==="PASS")pass.push(code)}
 }
 const coverage=new Map();for(const c of arr(b.chapter_coverage)){if(!obj(c)||!ch.includes(c.chapter)||coverage.has(c.chapter)){err("CHAPTER_COVERAGE",c?.chapter);continue}coverage.set(c.chapter,c);if(!ev(c.evidence)||!["ASSIGNED","SKIP","REVIEWED"].includes(c.status)||c.status==="SKIP"&&!str(c.reason)||plan&&c.status==="REVIEWED")err("CHAPTER_EVIDENCE_OR_STATUS",c.chapter);}
 const missing_chapters=ch.filter(n=>!coverage.has(n));for(const n of missing_chapters)err("CHAPTER_MISSING",n);
 const cards=new Map(),written=new Map();if(!Array.isArray(b.cards)||!Array.isArray(b.card_readback))err("CARD_REGISTER");
 for(const c of arr(b.cards)){if(!obj(c)||!str(c.id)||cards.has(c.id)||!ch.includes(c.chapter)||!arr(c.reference_ids).length||!c.reference_ids.every(str)||new Set(c.reference_ids).size!==c.reference_ids.length){err("CARD_INVALID",c?.id);continue}cards.set(c.id,c)}
 for(const c of arr(b.card_readback)){if(!obj(c)||!str(c.id)||written.has(c.id)||!cards.has(c.id)){err("CARD_READBACK_UNEXPECTED",c?.id);continue}written.set(c.id,c);const f=cards.get(c.id);if(c.chapter!==f.chapter||!seteq(arr(c.reference_ids),f.reference_ids)||!ev(c.evidence))err("CARD_READBACK_MISMATCH",c.id)}
 for(const id of cards.keys())if(!written.has(id))err("CARD_MISSING",id);
 if(plan){for(const [n,c] of coverage)if(c.status==="ASSIGNED"&&![...cards.values()].some(x=>x.chapter===n))err("ASSIGNED_WITHOUT_CARD",n);for(const c of cards.values())if(coverage.get(c.chapter)?.status!=="ASSIGNED")err("CARD_WITHOUT_ASSIGNMENT",c.id)}
 if(write){const a=b.plan_approval;if(!obj(a)||a.status!=="PASS"||!ev(a.evidence)||!ch.every(n=>arr(a.chapters).includes(n))||!ev(b.writing_authorization))err("PLAN_OR_WRITE_APPROVAL")}
 if(!Array.isArray(b.warnings))err("WARNING_REGISTER");
 const warningIds=new Set();for(const w of arr(b.warnings)){if(!obj(w)||!str(w.id)||warningIds.has(w.id)||!["BLOCKER","MAJOR","MINOR"].includes(w.severity)||!["OPEN","CLOSED"].includes(w.status)){err("WARNING_INVALID",w?.id);continue}warningIds.add(w.id);if(w.status==="OPEN"&&w.severity==="BLOCKER")err("OPEN_BLOCKER",w.id);if(w.status==="CLOSED"&&!ev(w.resolution))err("WARNING_CLOSURE_EVIDENCE",w.id);}
 if(!Array.isArray(b.blockers))err("BLOCKER_REGISTER");else if(b.blockers.length)err("BLOCKERS_OPEN",b.blockers);
 const keys=plan?["author_lock","reference_evidence","continuity","quality_review","all_applicable_hard_gates"]:["approved_plan","reference_evidence","continuity","quality_review","all_applicable_hard_gates","author_write_authorization"];
 const gate_missing=keys.filter(k=>!(b.manual_gates?.[k]?.passed===true&&ev(b.manual_gates[k].evidence)));
 const missing_done=expected.filter(x=>!done.includes(x)),missing_pass=expected.filter(x=>!pass.includes(x)),pct=n=>expected.length?Math.round(n/expected.length*10000)/100:0;
 const structurally_ready=!issues.length&&!missing_done.length&&!missing_pass.length;
 return {status:structurally_ready&&!gate_missing.length?"READY_FOR_HUMAN_REVIEW":"HOLD",expected,registered:expected.filter(c=>current.has(c)),reported_done,reported_pass,done,pass,missing_done,missing_pass,unverified,missing_chapters,historical_ignored:ignored,execution_percent:pct(done.length),quality_percent:pct(pass.length),recorded_done_percent:pct(reported_done.length),recorded_pass_percent:pct(reported_pass.length),issues,gate_missing,structurally_ready,candidate_for_human_review:structurally_ready&&!gate_missing.length,creative_release:false,full_release_authorized:false,limit:"仅结构与登记核验，不能自行证明来源/时间/证据真实性。人工实读、D6/W4、30模块、评分、参考率、作者授权等原门禁不可替代。"};
}
function recountHistorical018(line){const rows=[...line.matchAll(/(?:^|[；】])\s*(\d{2})\s+(DONE|PARTIAL|PENDING|REWORK)\/(PASS|REWORK|FAIL|HOLD|BLOCKER|UNKNOWN)/g)].map(m=>({code:Number(m[1]),execution:m[2],quality:m[3]}));const expected=Array.from({length:12},(_,i)=>i+1),done=expected.filter(c=>rows.filter(r=>r.code===c).length===1&&rows.some(r=>r.code===c&&r.execution==="DONE")),pass=done.filter(c=>rows.some(r=>r.code===c&&r.quality==="PASS"));return {rows,recorded:rows.length,recorded_done:done,explicit_quality_pass:pass,execution_upper_bound:done.length/12*100,explicit_pass_percent:pass.length/12*100,creative_release:false,limit:"仅历史回执字面复算，不承认旧证据自动有效。"}}
function selfTest(){
 const ev=()=>({source:"TEST_ONLY",locator:"L1",result:"synthetic",checked:true});
 const fixture=()=>({batch_id:"TEST",flow_version:"TEST",baseline:"TEST",scope:"TEST",authorization:"TEST",freeze_receipt:"TEST",mode:"PLAN",expected:Array.from({length:12},(_,i)=>i+1),chapters:[1,2],records:Array.from({length:12},(_,i)=>({code:i+1,batch_id:"TEST",version:"TEST",sequence:String(i+1),next_or_resolution:"TEST",execution:"DONE",quality:"PASS",evidence:[ev()],chapters:[1,2]})),chapter_coverage:[{chapter:1,status:"ASSIGNED",evidence:ev()},{chapter:2,status:"SKIP",reason:"TEST",evidence:ev()}],cards:[{id:"FUN-TEST",chapter:1,reference_ids:["REF-TEST"]}],card_readback:[{id:"FUN-TEST",chapter:1,reference_ids:["REF-TEST"],evidence:ev()}],warnings:[],blockers:[],manual_gates:Object.fromEntries(["author_lock","reference_evidence","continuity","quality_review","all_applicable_hard_gates"].map(k=>[k,{passed:true,evidence:ev()}]))});
 const fail=r=>!r.candidate_for_human_review&&!r.creative_release;
 const write=b=>{b.mode="WRITE";b.expected=[13,14,15,16,17];b.records=b.records.slice(0,5).map((r,i)=>({...r,code:13+i}));b.chapter_coverage.forEach(c=>c.status="REVIEWED");b.manual_gates.approved_plan={passed:true,evidence:ev()};b.manual_gates.author_write_authorization={passed:true,evidence:ev()};};
 const cases=[
 ["positive",()=>{},r=>r.candidate_for_human_review&&!r.creative_release],["missing04",b=>b.records.splice(3,1),r=>fail(r)&&r.done.length===11],["duplicate04",b=>b.records.push({...b.records[3]}),r=>fail(r)&&r.done.length===11],["historical_duplicate",b=>b.records.push({...b.records[3],historical:true}),r=>r.candidate_for_human_review],["out_of_scope",b=>b.records.push({...b.records[3],code:13}),fail],["no_evidence07",b=>b.records[6].evidence=[],r=>fail(r)&&r.done.length===11],["unchecked07",b=>b.records[6].evidence[0].checked=false,r=>fail(r)&&r.done.length===11],["quality_fail08",b=>b.records[7].quality="FAIL",r=>fail(r)&&r.done.length===12&&r.pass.length===11],["partial03",b=>{b.records[2].execution="PARTIAL";b.records[2].quality="REWORK"},r=>fail(r)&&r.done.length===11],["partial_pass",b=>b.records[2].execution="PARTIAL",fail],["required_not_due",b=>{b.records[2].execution="NOT_DUE";b.records[2].quality="NOT_DUE"},fail],["reduced_expected",b=>b.expected.pop(),fail],["chapter_missing",b=>b.chapter_coverage.pop(),fail],["card_missing",b=>b.card_readback=[],fail],["reference_mismatch",b=>b.card_readback[0].reference_ids=["BAD"],fail],["wrong_fun_chapter",b=>b.card_readback[0].chapter=2,fail],["skip_no_reason",b=>b.chapter_coverage[1].reason="",fail],["blocker",b=>b.warnings.push({id:"W05",severity:"BLOCKER",status:"OPEN"}),fail],["explicit_blocker",b=>b.blockers.push("W05"),fail],["closed_warning_unverified",b=>b.warnings.push({id:"W05",severity:"BLOCKER",status:"CLOSED",resolution:{...ev(),checked:false}}),fail],["manual_gate_missing",b=>delete b.manual_gates.reference_evidence,fail],["write_without_approval",write,fail],["write_with_approval",b=>{write(b);b.plan_approval={status:"PASS",chapters:[1,2],evidence:ev()};b.writing_authorization=ev()},r=>r.candidate_for_human_review&&!r.creative_release],["scoped_never_releases",b=>b.mode="SCOPED_PLAN",r=>r.candidate_for_human_review&&!r.full_release_authorized],["freeze_missing",b=>delete b.freeze_receipt,fail],["batch_mismatch",b=>b.records[0].batch_id="OTHER",fail],["chapter_evidence_unchecked",b=>b.chapter_coverage[0].evidence.checked=false,fail],["reference_duplicate",b=>b.cards[0].reference_ids.push("REF-TEST"),fail],["scope_missing",b=>{b.mode="SCOPED_PLAN";delete b.scope},fail],["warning_register_missing",b=>delete b.warnings,fail],["record_sequence_missing",b=>delete b.records[0].sequence,fail],["record_chapter_missing",b=>delete b.records[0].chapters,fail],["not_due_with_reason",b=>b.records.push({code:13,batch_id:"TEST",version:"TEST",execution:"NOT_DUE",quality:"NOT_DUE",reason:"write not due"}),r=>r.candidate_for_human_review],["not_due_without_reason",b=>b.records.push({code:13,batch_id:"TEST",version:"TEST",execution:"NOT_DUE",quality:"NOT_DUE"}),fail]];
 return cases.map(([name,mutate,check])=>{const b=fixture();mutate(b);const r=validateXid(b);return {name,pass:!!check(r)}})
}
export {validateXid,recountHistorical018,selfTest};
if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href){try{const arg=process.argv[2];if(!arg)throw Error('Usage: node xid_check.mjs --self-test | ledger.json');const r=arg==='--self-test'?selfTest():validateXid(JSON.parse(readFileSync(arg,'utf8')));console.log(JSON.stringify(r,null,2));process.exitCode=Array.isArray(r)?(r.every(x=>x.pass)?0:1):(r.candidate_for_human_review?0:1);}catch(e){console.error(String(e));process.exitCode=2;}}

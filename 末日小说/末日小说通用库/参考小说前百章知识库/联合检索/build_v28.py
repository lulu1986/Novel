#!/usr/bin/env python3
"""V28 reproducible overlay. No legacy rows changed. Python 3 standard library only."""
import argparse, collections, csv, hashlib, json, re, shutil, sqlite3
from pathlib import Path
P=argparse.ArgumentParser(); P.add_argument('--base',type=Path,required=True); P.add_argument('--sources',type=Path,required=True);P.add_argument('--out',type=Path,required=True);args=P.parse_args();out=args.out;out.mkdir(parents=True,exist_ok=True)
db=out/'七本小说前100章_七书联合验收_V28.sqlite';shutil.copy2(args.base,db);c=sqlite3.connect(db);c.row_factory=sqlite3.Row
books={r['book_id']:dict(r) for r in c.execute('select * from books')};versions={'R04':'V15','R01':'V27','R02':'V18','R03':'V20','R05':'V22','R07':'V24','R06':'V26'};order=list(versions)
texts={b:(args.sources/Path(r['source_path']).name).read_text(encoding='utf-8') for b,r in books.items()};chap={(r['book_id'],r['chapter_no']):dict(r) for r in c.execute('select * from chapters')}
assert set(chap)=={(b,n) for b in books for n in range(1,101)}
assert all(hashlib.sha256(texts[b][r['start_char']:r['end_char']].encode()).hexdigest()==r['sha256'] for (b,n),r in chap.items())
assert c.execute('pragma integrity_check').fetchone()[0]=='ok'
def rows(t,w=''): return [dict(r) for r in c.execute(f'select * from {t} {w}')]
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def table(n,ddl):c.execute(f'create table {n} ({ddl})')
def put(t,*a):c.execute(f'insert into {t} values ({",".join("?" for _ in a)})',a)
# All public v28_* tables are non-destructive, versioned overlays.
table('v28_books','book_id text primary key, title text, release_order integer, per_book_version text, source_filename text, file_sha256 text, normalized_text_sha256 text, source_chars integer, reading_limit text')
for i,b in enumerate(order,1):
 p=args.sources/Path(books[b]['source_path']).name;put('v28_books',b,books[b]['title'],i,versions[b],p.name,hashlib.sha256(p.read_bytes()).hexdigest(),sha(texts[b]),len(texts[b]),'前100章阶段性核验；不承诺逐字精读或全量语义验证')
table('v28_evidence','evidence_key text primary key, book_id text, chapter_no integer, start_char integer, end_char integer, excerpt_sha256 text, excerpt text, unique(book_id,chapter_no,start_char,end_char)')
table('v28_evidence_alias','source_table text, source_record_id text, book_id text, chapter_no integer, legacy_start integer, legacy_end integer, exact_start integer, exact_end integer, evidence_key text, coordinate_status text, legacy_review text, primary key(source_table,source_record_id)')
pool={};aliases={};audit=collections.Counter();quarantine=[]
def span(b,n,a,z):
 r=chap[b,n];return isinstance(a,int) and isinstance(z,int) and r['start_char']<=a<z<=r['end_char']
def evidence(b,n,a,z):
 assert span(b,n,a,z),(b,n,a,z)
 k=(b,n,a,z)
 if k not in pool:
  eid=f'{b}-C{n:04d}-{a}-{z}'; x=texts[b][a:z];pool[k]=eid;put('v28_evidence',eid,b,n,a,z,sha(x),x)
 return pool[k]
def reg(t,i,b,n,a,z,excerpt=None,status=''):
 i=str(i); orig=(a,z);mark='EXACT_RANGE' if excerpt is not None else 'SOURCE_SLICE_ONLY'
 if excerpt is not None and not (span(b,n,a,z) and texts[b][a:z]==excerpt):
  h=chap[b,n]; txt=texts[b][h['start_char']:h['end_char']]; pos=txt.find(excerpt) if excerpt else -1
  if pos>=0 and txt.find(excerpt,pos+1)<0: a=h['start_char']+pos;z=a+len(excerpt);mark='RELOCATED_UNIQUE_EXACT'
  else: mark='QUARANTINE_AMBIGUOUS_OR_NOT_FOUND';a=z=None
 if not span(b,n,a,z):mark='QUARANTINE_RANGE';a=z=None
 key=evidence(b,n,a,z) if a is not None else None
 put('v28_evidence_alias',t,i,b,n,*orig,a,z,key,mark,status or '');audit[t,mark]+=1
 if key:aliases[(t,i)]=key
 else:quarantine.append((t,i,b,n,mark))
 return key
for t,idcol,aa,zz,ex,st in [
 ('chapter_evidence','evidence_id','source_start_char','source_end_char','excerpt','status'),('evidence_windows','evidence_id','source_start_char','source_end_char','excerpt','evidence_grade'),('event_evidence_reaudit','event_id','evidence_start','evidence_end','evidence_excerpt','assessment'),('event_semantic_review','event_id','evidence_start','evidence_end','source_excerpt','review_status'),('late_chapter_confirmed_facts','fact_id','source_start','source_end','source_excerpt','verification'),('rule_evidence_catalog','rule_id','evidence_start','evidence_end','source_excerpt','assessment'),('vehicle_level_verified','level','panel_start','panel_end','source_excerpt','verification'),('monster_verified_profiles','id','source_start','source_end','source_excerpt','review_status')]:
 for r in rows(t):reg(t,r[idcol],r['book_id'],r['chapter_no'],r[aa],r[zz],r[ex],r[st])
raw_events={r['event_id']:r for r in rows('verified_events')}
for r in rows('compound_event_evidence'):
 ev=raw_events[r['event_id']];reg('compound_event_evidence',f"{r['event_id']}:{r['seq']}",ev['book_id'],ev['chapter_no'],r['source_start'],r['source_end'],r['source_excerpt'],r['evidence_role'])
# Authoritative factual index. Never infer completed state from name or evidence match.
table('v28_facts','fact_key text primary key,book_id text,chapter_no integer,category text,subject text,raw_state text,claim text,source_table text,source_record_id text,primary_evidence_key text,review_status text,usage_class text,boundary text')
table('v28_record_evidence','record_type text,record_key text,evidence_key text,role text,origin text,primary key(record_type,record_key,evidence_key,role)')
linkset=set()
def link(typ,rid,ek,role,origin):
 if ek and (typ,rid,ek,role) not in linkset:
  linkset.add((typ,rid,ek,role));put('v28_record_evidence',typ,rid,ek,role,origin)
corrections=[]
def fact(t,i,b,n,cat,sub,state,claim,a=None,z=None,review='',boundary='',ek=None,use='SOURCE_REVIEW_REQUIRED'):
 i=str(i);fk=t+':'+i
 if not ek and a is not None:ek=reg(t,i,b,n,a,z,status=review)
 if not ek:use='CHAPTER_ONLY_CANDIDATE' if use!='LIMITED_COMPOUND' else use
 if any(x in str(state).upper() for x in ['CONFLICT','HYPOTHESIS','GUESS','DREAM','VISION','REPORT','INFERENCE','PLAN','ANNOUNCED','OFFER','NOT_','PENDING','UNCONFIRMED','预告','计划','推测','自述','待','矛盾','未','报价']):
  if use=='SOURCE_REVIEW_REQUIRED':use='QUALIFIED_STATE_REVIEW_REQUIRED'
 put('v28_facts',fk,b,n,cat,sub,state,claim,t,i,ek,review,use,boundary or '使用前回读；原状态不得自动视为完成、到账或普遍规则')
 link('fact',fk,ek,'PRIMARY_LOCATOR',t);return fk
native_topics={r['topic_id']:r['topic_name'] for r in rows('work_topics')}
for r in rows('topic_facts',"where book_id in ('R01','R04','R06')"):
 note='';state=r['state'];claim=r['detail'];i=r['fact_id'];b=r['book_id']
 if b=='R04' and state=='SOURCE_ARITHMETIC_CONFLICT' and '完全闭合' in claim:
  state='CONFIRMED_LEDGER_CLOSED';corrections.append((b,r['chapter_no'],'topic_facts',i,r['state'],state,'原句账已闭合；源冲突表标RESOLVED_MULTI_CHAPTER_LEDGER，非未决冲突'));note='分配仅按此链核算，不作为所有药剂全量余额'
 fact('topic_facts',i,b,r['chapter_no'],native_topics.get(r['topic_id'],r['fact_type'])+' / '+r['fact_type'],r['subject'],state,claim,r['source_start_char'],r['source_end_char'],r['review_status'],note)
for r in rows('r02_major_facts'):
 claim=r['claim'];state=r['state'];n=r['chapter_no'];i=r['fact_id'];a,z=r['source_start'],r['source_end'];note=r['note'] or ''
 if i=='R02-F0082':
  old=claim;claim='截至本章陆尸累计吸收五枚二级核心，尚未达到三级或瓶颈；不是本章新增五枚';needle='已经吸收了五枚二级辐射核心';pos=texts['R02'].find(needle,chap['R02',89]['start_char'],chap['R02',89]['end_char']);assert pos>=0;a,z=pos,pos+len(needle);corrections.append(('R02',89,'r02_major_facts',i,old,claim,'原著明确“已经吸收了五枚”；账本CUMULATIVE_NOT_ADDITIVE'))
 if n==51 and '实际花100' in claim:note+=' 第51章叙述实付100币；第50章刷新提示不超过100可免费，两个口径冲突，不能擅自改成免费或重复扣费。'
 fact('r02_major_facts',i,'R02',n,native_topics.get(r['topic_id'],r['topic_id']),r['subject'],state,claim,a,z,r['review_grade'],note)
for r in rows('r03_topic_facts'):fact('r03_topic_facts',r['id'],'R03',r['chapter_no'],native_topics.get(r['topic_id'],r['topic_id']),r['subject'],r['event_state'],r['claim'],r['source_start'],r['source_end'],r['review_status'])
for t,b in [('r05_v21_facts','R05'),('r07_v23_facts','R07')]:
 for r in rows(t):fact(t,r['fact_id'],b,r['chapter_no'],r['category'],r['subject'],r['state'],r['claim'],review=r['review_status'],ek=aliases['chapter_evidence',r['evidence_id']])
# R04: event archive contains chapter candidates and multi-claim summaries. Separate re-audited vs candidate, no false promotion.
sem={r['event_id']:r for r in rows('event_semantic_review')};compound={r['event_id']:r for r in rows('compound_event_final_review')};ent={r['entity_id']:r for r in rows('verified_entities')}
for r in rows('verified_events',"where book_id='R04'"):
 i=r['event_id'];n=r['chapter_no'];s=sem.get(i);co=compound.get(i);ek=aliases.get(('event_semantic_review',i));use='CHAPTER_ONLY_CANDIDATE';note='旧事件候选；未获单条充分语义证据前不得作为确定事实'
 if s and s['review_status']=='CONFIRMED_EXPLICIT_SOURCE':use='SOURCE_REVIEW_REQUIRED';note=s['verdict_reason']
 if co:use='LIMITED_COMPOUND';note=co['assessment']+'；'+co['note']
 if not ek:
  # existing R04 evidence_windows may support a limited event, only a locator, not full semantics
  ww=[x for x in rows('evidence_windows',f"where record_id='{i}' and book_id='R04'")];ek=aliases.get(('evidence_windows',ww[0]['evidence_id'])) if ww else None
 fk=fact('verified_events',i,'R04',n,r['event_kind'],ent.get(r['entity_id'],{}).get('name','未明主体'),co['assessment'] if co else 'EVENT_SUMMARY',r['description'],review=(s['review_status'] if s else r['verification']),boundary=note,ek=ek,use=use)
 for x in rows('compound_event_evidence',f"where event_id='{i}'"):link('fact',fk,aliases.get(('compound_event_evidence',f"{i}:{x['seq']}")),x['evidence_role'],'compound_event_evidence')
for r in rows('late_chapter_confirmed_facts'):fact('late_chapter_confirmed_facts',r['fact_id'],'R04',r['chapter_no'],r['category'],r['subject'],r['stage'],r['claim'],review=r['verification'],boundary=r['notes'],ek=aliases['late_chapter_confirmed_facts',r['fact_id']])
for r in rows('vehicle_level_verified'):fact('vehicle_level_verified',r['level'],'R04',r['chapter_no'],'载具升级面板','Lv'+str(r['level']),r['completion_status'],f"物防={r['defense']}；魔抗={r['magic_resistance']}；吨位={r['tonnage']}；空间={r['space_m3']}；装备={r['weapons']}；材料条件={r['materials_and_conditions']}",review=r['verification'],boundary=r['limitation'],ek=aliases['vehicle_level_verified',str(r['level'])])
for r in rows('monster_verified_profiles'):fact('monster_verified_profiles',r['id'],'R04',r['chapter_no'],'怪物档案',r['entity_name'],r['rank_assessment'],f"阶位={r['rank']}；表现={r['observed_behavior']}；属性={r['attributes']}；收获={r['loot']}",review=r['review_status'],boundary=r['limitations'],ek=aliases['monster_verified_profiles',r['id']])
# Targeted actual source observations not new world rules.
def extra(i,b,n,cat,sub,state,claim,needle,note):
 h=chap[b,n];a=texts[b].find(needle,h['start_char'],h['end_char']);assert a>=0,(b,n,needle);return fact('V28_SOURCE_RECHECK',i,b,n,cat,sub,state,claim,max(h['start_char'],a-220),min(h['end_char'],a+len(needle)+380),'V28_TARGETED_SOURCE_RECHECK',note)
extra('R02-V28-F01','R02',50,'交易规则','特殊刷新卡','RULE_ANNOUNCED','免费选一项；超过100求生币才不生效','若商品价格超过100求生币，此作用不生效','51章却明确实付100币，原著计价矛盾，实付款按叙述另记')
extra('R02-V28-F02','R02',93,'能力等级','陆深','NARRATOR_WORDING','叙述直接使用陆深实力达到2级的说法','陆深实力达到2级后','78章为类比；93/98章实际使用二级称谓，但未见系统化人类等级面板')
extra('R02-V28-F03','R02',98,'能力等级','陆深和陆尸','CHARACTER_JUDGMENT','陆深自认自己与陆尸均有2级实力','他和陆尸如今都拥有2级的实力','人物判断；不推出普遍规则')
extra('R02-V28-F04','R02',97,'能力等级','陆尸','STOCK_CUMULATIVE','累计吸收近十枚二级核心，仍在二级瓶颈','已经吸收了将近10枚2级辐射核心','累计量不可与89章五枚再相加；尚未升三级')
extra('R04-V28-F041','R04',41,'战斗状态','敌方车队','OBSERVED','车队受困，尚不能记为全灭','整个车队被堵在狭窄的山谷里','阶段结果不等于最终伤亡')
extra('R04-V28-F042','R04',42,'人物关系','苍狼堂与胡炜','CHARACTER_REPORT','被俘司机自述胡炜为三队队长兼副堂主','他叫胡炜，是三队的队长，也是副堂主','人物供述，非独立确认')
extra('R04-V28-F043','R04',43,'团队职责','柳溪','ACCEPTED','柳溪同意兼负责采购事宜','也负责采购事宜','结合后文答复；同意不等于已经完成采购')
extra('R04-V28-F044','R04',44,'空间规则','四级房车','NARRATOR_WORDING','四级空间增加10万立方米；叙述称以后每升一级空间扩大一倍','空间又扩容了10万立方米','原著叙述规则；与后续面板逐级核对')
extra('R04-V28-F046','R04',46,'战斗结果','掠夺者','OBSERVED','十几只掠夺者被消灭','十几只足以屠杀一支标准玩家小队的掠夺者','十几只不是精确数量')
extra('R04-V28-F047','R04',47,'医疗状态','柳溪','OBSERVED','柳溪实际苏醒，恢复不等于完全痊愈','缓缓睁开了眼睛','结合解毒前后语境')
extra('R04-V28-F048','R04',48,'队员加入','白灵','COMPLETED','白灵实际进入房车，专属医生实验室尚属后续建设','白灵欢天喜地地钻进房车','实验室不能计为已建')
extra('R04-V28-F049','R04',49,'研发限制','再生药剂','HYPOTHESIS','再生及进化药剂仍为理论，缺材料、时间及实验条件','目前只能是个理论','人物研发设想，不是制造成功')
extra('R04-V28-F050','R04',50,'势力规模','杨安桐车队','OBSERVED','出动25辆改装车组成的车队','一支由二十五辆全副武装的精锐改装车组成的小型车队','此处记出动规模，不是最终损失')
extra('R04-V28-F051','R04',51,'能力限制','白灵','NARRATOR_WORDING','控制丧尸范围为3公里','白灵控制丧尸的范围是3公里','不能推出所有精神系能力范围')
extra('R04-V28-F052','R04',52,'能力规则','林辉','NARRATOR_WORDING','主动预知未来3秒；被动预知未来3秒内对自身的致命伤害','能主动预知未来3秒的画面','预知不等于保证规避')
extra('R04-V28-F053','R04',53,'实际收获','侦查雷达芯片','COMPLETED','取得一枚侦查雷达芯片1.0','侦查雷达芯片（1.0）x 1','获得不等于升级完成')
extra('R04-V28-F056','R04',56,'防御实测','房车自动修复','OBSERVED','自动修复词条实际触发，表面白印愈合','词条生效：自动修复','此处不是任何破坏均可瞬间恢复的证明')
extra('R04-V28-F057','R04',57,'战利品','人面枭','COMPLETED','击杀4阶人面枭取得1单位高强度钛合金','高强度钛合金 x 1单位','不把近似弹药消耗强制记为精确数')
extra('R04-V28-F058','R04',58,'捕获结果','人面枭','OBSERVED','被麻醉的人面枭被暴君搬入车内，未确认死亡','像提小鸡一样拎起人面枭','捕获与击杀分开记录')
extra('R04-V28-F060','R04',60,'能力代价','精神攻击','OBSERVED','遭精神攻击后出现San减10提示','【San -10！】','具体抗性结论仍应回读上下文')
# Build ID resolver across both evidence stores, never silently select among divergent spans.
eidkeys=collections.defaultdict(set)
for (t,i),key in aliases.items():
 if t in ('chapter_evidence','evidence_windows'):eidkeys[i].add(key)
# Some duplicate IDs denote old anchor vs longer context; both remain valid windows, choose precise chapter_evidence when present; store also context.
def getek(eid):return aliases.get(('chapter_evidence',eid)) or aliases.get(('evidence_windows',eid))
# Identity and relationship indexes
table('v28_entities','entity_id text primary key,book_id text,canonical_id text,canonical_name text,name text,category text,first_chapter integer,description text,limits text,review_status text,identity_basis text')
canon={r['old_entity_id']:r for r in rows('canonical_entities')}
for i,r in ent.items():
 m=canon.get(i,{});cid=m.get('canonical_entity_id',i);assert ent[cid]['book_id']==r['book_id'];put('v28_entities',i,r['book_id'],cid,ent[cid]['name'],r['name'],r['category'],r['first_chapter'],r['description'],r['limits'],r['status'],m.get('source_basis','原记录，未自动跨书合并'))
table('v28_relations','relation_key text primary key,book_id text,chapter_no integer,subject_id text,subject_name text,object_id text,object_name text,relation_type text,description text,source_locator text,source_table text,usage_limit text')
def canonical(i):return canon.get(i,{}).get('canonical_entity_id',i) if i else None
for r in rows('verified_relations',"where book_id!='R02'"):
 a,b=canonical(r['subject_id']),canonical(r['object_id']);
 assert all(i not in ent or ent[i]['book_id']==r['book_id'] for i in (a,b))
 an=ent[a]['name'] if a in ent else (a or '未明'); bn=ent[b]['name'] if b in ent else (b or '未明'); a=a if a in ent else None; b=b if b in ent else None
 put('v28_relations',r['relation_id'],r['book_id'],r['chapter_no'],a,an,b,bn,r['relation_type'],r['description'],r['source_locator'],'verified_relations','关系是该章变化，不自动等于永久同盟；正文引用前重读')
for r in rows('r02_relation_changes'):
 def getid(name):
  ids=[i for i,e in ent.items() if e['book_id']=='R02' and e['name']==name];return ids[0] if len(ids)==1 else None
 a,b=getid(r['subject']),getid(r['object']);put('v28_relations',r['id'],'R02',r['chapter_no'],a,r['subject'],b,r['object'],r['relation_kind'],r['change_description'],f"R02-C{r['chapter_no']:04d};source_chars={r['source_start']}:{r['source_end']}",'r02_relation_changes','文本对象保留；无ID不猜身份')
table('v28_ledgers','ledger_key text primary key,book_id text,chapter_no integer,resource text,owner text,raw_state text,quantity text,observation text,primary_evidence_key text,source_table text,source_record_id text,accounting_limit text')
def ledger(t,i,b,n,sub,owner,state,qty,obs,limit,ek=None,a=None,z=None):
 if not ek and a is not None:ek=reg(t,i,b,n,a,z,status='账目原文定位')
 key=t+':'+str(i);put('v28_ledgers',key,b,n,sub,owner,state,qty,obs,ek,t,str(i),limit or '仅事件观察，不能直接累加；余额须核对全链');link('ledger',key,ek,'PRIMARY_LOCATOR',t)
for r in rows('r01_v27_resource_ledger'):ledger('r01_v27_resource_ledger',r['id'],'R01',r['chapter_no'],r['resource'],'见原文',r['state'],'见观察',r['observation'],r['boundary'],getek(r['source_evidence_id']))
for r in rows('r02_resource_ledger'):ledger('r02_resource_ledger',r['id'],'R02',r['chapter_no'],r['resource'],r['owner'],r['state'],r['quantity'],r['direction'],r['limitations'],a=r['source_start'],z=r['source_end'])
for r in rows('r03_resource_ledger'):ledger('r03_resource_ledger',r['id'],'R03',r['chapter_no'],r['resource'],r['owner'],r['flow_state'],r['quantity'],r['direction'],r['limitations'],a=r['source_start'],z=r['source_end'])
for t,b in [('r05_v21_resource_ledger','R05'),('r06_v25_state_ledger','R06'),('r07_v23_state_ledger','R07')]:
 for r in rows(t):ledger(t,r['record_id'],b,r['chapter_no'],r['subject'],'见原文',r['state'],'见观察',r['claim'],r['accounting_limit'],getek(r['evidence_id']))
# R04 no full independent ledger: selected source-backed fact observations, explicitly not full transaction table.
for r in rows('v28_facts',"where book_id='R04' and (source_table='topic_facts' or source_table='late_chapter_confirmed_facts')"):
 if re.search('药剂|材料|物资|资源|交易|悬赏|合成|入账|分配|消耗|装备|武器|升级',r['category']):
  ledger('R04_FACT_OBSERVATION',r['source_record_id'],'R04',r['chapter_no'],r['subject'],'见原文',r['raw_state'],'见观察',r['claim'],'从已核验专题事实投影；非全量流水；跨表与同事件可能重复',r['primary_evidence_key'])
# Reuse source links with typed keys where available; ambiguity stays in archive.
for t in ['r01_v27_record_evidence','r06_v25_record_evidence','r07_v23_record_evidence']:
 for r in rows(t):
  key=r['record_table']+':'+r['record_id'];ek=getek(r['evidence_id']);assert ek,(t,r)
  if c.execute('select 1 from v28_facts where fact_key=?',(key,)).fetchone():link('fact',key,ek,r.get('evidence_role',r.get('role','证据')),t)
  elif c.execute('select 1 from v28_ledgers where ledger_key=?',(key,)).fetchone():link('ledger',key,ek,r.get('evidence_role',r.get('role','证据')),t)
  elif r['record_table']=='plot_beats':link('chapter',r['record_id'],ek,r.get('evidence_role',r.get('role','证据')),t)
for r in rows('r05_v22_evidence_links'):
 ek=getek(r['evidence_id']);assert ek
 for typ,prefix,col in [('fact','r05_v21_facts','fact_key'),('ledger','r05_v21_resource_ledger','ledger_key')]:
  key=prefix+':'+r['record_id'];table_name='v28_facts' if typ=='fact' else 'v28_ledgers'
  if c.execute(f'select 1 from {table_name} where {col}=?',(key,)).fetchone():link(typ,key,ek,r['role'],'r05_v22_evidence_links')
# Explicit cross-chapter account entry point.
table('v28_accounts','account_key text primary key,book_id text,subject text,chapter_span text,verified_observations text,accounting_boundary text,source_table text,source_record_id text,review_status text')
def account(t,i,b,sub,span,obs,lim,rev='阶段性实证，需回读'):put('v28_accounts',t+':'+i,b,sub,span,obs,lim,t,i,rev)
for r in rows('r01_v27_chains'):account('r01_v27_chains',r['id'],'R01',r['topic'],f"{r['chapter_start']}-{r['chapter_end']}",r['confirmed_chain'],r['unresolved'],r['assessment'])
for r in rows('r02_v18_chain_audit'):account('r02_v18_chain_audit',r['chain_id'],'R02',r['chain_name'],f"{r['chapter_start']}-{r['chapter_end']}",r['state_changes']+'；'+r['actual_quantities'],r['unresolved'],r['review_status'])
for r in rows('r03_v20_cross_chain'):account('r03_v20_cross_chain',r['id'],'R03',r['subject'],r['chapter_range'],r['conclusion'],r['limits'])
for r in rows('r05_v22_accounts'):account('r05_v22_accounts',r['account_id'],'R05',r['subject'],r['chapter_span'],r['opening_or_condition']+'；'+r['changes']+'；'+r['result'],r['limits'])
for r in rows('r06_v26_cross_chains'):account('r06_v26_cross_chains',r['chain_id'],'R06',r['subject'],f"{r['chapter_start']}-{r['chapter_end']}",r['verified_path'],r['accounting_boundary'],r['status'])
for r in rows('r07_v24_ledger_chains'):account('r07_v24_ledger_chains',r['id'],'R07',r['subject'],r['chapters'],r['verified_chain'],r['accounting_limit'])
for r in rows('source_conflicts',"where book_id='R04'"):
 if 'LEDGER' in r['disposition'] or 'ARITHMETIC' in r['disposition'] or '合金' in r['subject']:
  account('source_conflicts',r['conflict_id'],'R04',r['subject'],f"{r['chapter_start']}-{r['chapter_end']}",r['claim_a']+'；'+r['claim_b'],r['consequence']+'；'+r['disposition'],r['status'])
# Risk index (per-source, no merging of potentially different warnings).
table('v28_risks','risk_key text primary key,book_id text,chapter_start integer,chapter_end integer,subject text,issue text,disposition text,source_table text,source_record_id text')
def risk(t,i,b,a,z,sub,issue,disp):put('v28_risks',t+':'+i,b,a,z,sub,issue,disp,t,i)
for r in rows('source_conflicts'):risk('source_conflicts',r['conflict_id'],r['book_id'],r['chapter_start'],r['chapter_end'],r['subject'],r['claim_a']+'；'+r['claim_b'],r['consequence']+'；'+r['disposition']+'；'+r['status'])
for r in rows('r01_v27_risks'):risk('r01_v27_risks',r['id'],'R01',r['chapter_start'],r['chapter_end'],r['subject'],r['source_status']+'；'+r['lower_risk_conclusion'],r['limit_text'])
for r in rows('r02_unresolved_claims'):
 disp=r['resolution']
 if r['id']=='R02-Q02':
  disp='78章类比；93章叙述和98章人物明确使用2级称谓。无统一面板，不否认已用称谓。';corrections.append(('R02',93,'r02_unresolved_claims',r['id'],r['resolution'],disp,'V28重读93/98章'))
 risk('r02_unresolved_claims',r['id'],'R02',r['chapter_start'],r['chapter_end'],r['topic'],r['issue'],disp)
for r in rows('r03_ambiguities'):risk('r03_ambiguities',r['id'],'R03',r['chapter_start'],r['chapter_end'],r['issue_type'],r['description'],r['adjudication']+'；'+r['review_status'])
risk('V28_SOURCE_RECHECK','R02-FREE-100','R02',50,51,'100币免费条件与实付','50章说明价格不超过100可免费；51章明写花费100币购买','并列保留；实际付款叙述作为观察，不推断原因或额外扣费')
risk('V28_SOURCE_RECHECK','R02-TASK','R02',23,100,'猎杀任务结算','23章发布50币奖励；44章尚需两只二级腐尸；扫描23—100章任务/奖励相关文本未取得明确到账证据','未闭合；不能记50币已得')
# Mechanism index with manually assigned universal tags based on reviewed source cards; separate story facts.
table('v28_mechanisms','mechanism_key text primary key,book_id text,chapter_start integer,chapter_end integer,mechanism_name text,expectation text,pressure text,choice text,reversal text,payoff text,cost_limit text,next_hook text,source_table text,source_record_id text,legacy_review text,originality_rule text,source_chapters text,tag_primary text,tag_secondary text,usage_limit text')
# 68 reviewed mechanisms: manual classification in chapter order. Classification, not new facts.
TAG={
'R01':['信息优势,资源稀缺,时间压力','防御建设,资源筹备,兑现','资源稀缺,灾害变化,价值反转','人际冲突,信息暴露,冲突升级','防御实测,冲突升级,能力限制','信任合作,互惠,人际边界','势力竞争,防御实测,冲突升级','组织治理,资源分配,能力兑现','探索获利,势力竞争,代价'],
'R02':['危机转收益,能力兑现,资源交易','探索获利,时间压力,资源稀缺','信任合作,互惠,资产获得','防御建设,危机转收益,冲突升级','能力限制,成长试验,生产建设','信息优势,探索获利,冲突升级','组织治理,资源分配,资源交易','生产建设,成长试验,能力限制','组织治理,资源分配,人际冲突'],
'R03':['信息优势,规则利用,能力兑现','规则利用,能力兑现,人际冲突','规则利用,资源分配,能力成长','信息优势,能力兑现,组织治理','知识技能,资源筹备,成长试验','强敌压迫,危机转收益,代价','伏笔回收,能力限制,价值反转','身份反转,信任合作,组织治理','规则利用,信息优势,能力成长','伏笔回收,强敌压迫,规则利用'],
'R04':['资源稀缺,能力兑现,价值反转','升级兑现,防御建设,资源筹备','升级兑现,能力限制,防御建设','探索获利,强敌压迫,代价','能力限制,资源分配,能力成长','资源交易,组织治理,资源筹备','能力限制,价值反转,强敌压迫','能力兑现,冲突升级,代价','升级兑现,资源筹备,时间压力','身份反转,势力竞争,信息优势'],
'R05':['时间压力,资源筹备,防御建设','信任合作,人际边界,互惠','资源分配,组织治理,探索获利','成长试验,能力限制,升级兑现','信任合作,知识技能,互惠','危机转收益,资源交易,代价','知识技能,资源交易,互惠','灾害变化,能力限制,成长试验','信任合作,人际边界,代价','人际冲突,信息暴露,信任合作'],
'R06':['资源稀缺,能力兑现,知识技能','危机转收益,生产建设,组织治理','信任合作,资源分配,势力竞争','升级兑现,能力限制,互惠','资源交易,规则利用,价值反转','规则利用,升级兑现,成长试验','组织治理,生产建设,信任合作','成长试验,生产建设,升级兑现','资源交易,资产获得,能力兑现','组织治理,生产建设,能力限制'],
'R07':['能力兑现,时间压力,危机转收益','生产建设,能力限制,成长试验','时间压力,防御建设,危机转收益','能力成长,成长试验,能力限制','资产获得,资源筹备,代价','生产建设,升级兑现,防御实测','势力竞争,信息优势,冲突升级','生产建设,升级兑现,资源交易','能力限制,危机转收益,灾害变化','信任合作,生产建设,防御建设']}
table('v28_mechanism_tags','mechanism_key text,tag text,is_primary integer,primary key(mechanism_key,tag)')
def mech(b,i,a,z,title,expected,pressure,choice,turn,pay,cost,hook,t,rev,orig,src,idx):
 key=t+':'+i; tags=TAG[b][idx].split(',');limit='叙事归纳，不是原著事实；来源章及窗口须回读；仅迁移通用机制，不复制原作连续独特事件。'
 put('v28_mechanisms',key,b,a,z,title,expected,pressure,choice,turn,pay,cost,hook,t,i,rev,orig,src,tags[0],','.join(tags[1:]),limit)
 for j,tag in enumerate(tags):put('v28_mechanism_tags',key,tag,int(j==0))
 # source chapter lists or exact evidence IDs. For source chapters only, chapter evidence is locator not proof.
 actual=[];eklist=[]
 for token in re.findall(r'R\d\d-[A-Z0-9-]+',src or ''):
  ek=getek(token)
  if ek:eklist.append(ek)
 for ek in set(eklist):link('mechanism',key,ek,'SOURCE_RECORD_WINDOW',t)
 if not eklist:
  # chapter lists can be pure numeric; otherwise use range endpoints; identify as chapter navigation only
  actual=[int(k) for k in re.findall(r'\b\d+\b',src or '')] if re.fullmatch(r'[\d,，\s]+',src or '') else [a,z]
  for n in set(actual):
   if not (a<=n<=z and (b,n) in chap):continue
   for e in c.execute('select evidence_key from v28_evidence where book_id=? and chapter_no=? order by end_char-start_char desc limit 2',(b,n)):
    link('mechanism',key,e[0],'CHAPTER_NAVIGATION_NOT_SEMANTIC_PROOF',t)
 return key
for b in order:
 if b=='R02':
  rr=rows('r02_v18_mechanism_audit','order by chapter_start')
  # V18 fields reversed/misaligned in some rows. Use cost + source-derived phase summary, not generic swapped columns.
  r02_revision=[('伤害来源转化为可出售资源','出售后兑换天赋，天赋受能量约束'),('稀缺主粮变成可储备资源','获得储粮但运输耗时、外出受辐射限制'),('救助后的回礼不等于全收','取得独立核心；接受必要回礼、拒收八枚核心'),('迁居的新防线也会招致更强危险','列车与冰砖防守形成阶段保障，原住处被搜刮'),('直接吞食核心失败，转由天赋辅助','购买腐尸后实际突破二级，辐射种植仍需解决'),('环境与伪装优势改变争夺条件','采集特殊资源并获得合作机会；暴露实力'),('建设期规则与贡献决定收益预期','工程组织成形；凝灵药剂增强能力，分成仍属方案'),('恶劣天气迫使室内研发','制造核心、播种30㎡，尚未收获、陆尸未升三级'),('建造贡献成为公共权益争议','宿舍定价及初建者权益得到说明；实际租金未完全核算')]
  for i,r in enumerate(rr):
   js=json.loads(r['evidence_json']);src=','.join(str(x['chapter']) for x in js);turn,pay=r02_revision[i];key=mech(b,r['mechanism_id'],r['chapter_start'],r['chapter_end'],r['mechanism_tag'],r['source_cause'],r['source_cause'],r['choice'],turn,pay,r['verified_cost'],r['further_consequence'],'r02_v18_mechanism_audit',r['review_status'],r['originality_constraint'],src,i)
   for j,x in enumerate(js):
    a,z=map(int,x['chars'].split(':'));ek=reg('r02_v18_mechanism_audit',f"{r['mechanism_id']}:{j}",b,x['chapter'],a,z,x.get('excerpt'),r['review_status']);link('mechanism',key,ek,'EDITORIAL_SOURCE_WINDOW','r02_v18_mechanism_audit')
 else:
  for i,r in enumerate(rows('curated_creative_mechanisms',f"where book_id='{b}' order by chapter_start,chapter_end,id")):
   cost=r['cost_or_limit'];turn=r['turn'];pay=r['earned_payoff'];hook='见结束章剧情卡；不提前确认下一阶段结果'
   if b=='R03' and r['chapter_end']==100:
    old=cost;cost='手臂重伤、精神亏空，99章实际耗一滴灵液；五名幸存者献祭已完成；水妖最终死亡未证实';corrections.append((b,99,'curated_creative_mechanisms',r['id'],old,cost,'第99章复读及V20专题事实：实际献祭已完成，非仅风险'))
   if b=='R06' and r['chapter_start']==86:pay='高级资源交易约定及已实际取得101枚建城令（100新增+原件）；款项到账按单笔事实核对'
   key=mech(b,r['id'],r['chapter_start'],r['chapter_end'],r['mechanism_tag'],r['phase'],r['pressure'],r['choice'],turn,pay,cost,hook,'curated_creative_mechanisms',r['review_status'],r['originality_rule'],r['source_chapters'],i)
   if b=='R03':
    rr=rows('r03_story_chains',f"where chapter_start={r['chapter_start']} and chapter_end={r['chapter_end']}");assert len(rr)==1
    for j,x in enumerate(json.loads(rr[0]['evidence_json'])):
     a,z=map(int,x['chars'].split(':'));ek=reg('r03_story_chains',f"{rr[0]['id']}:{j}",b,x['chapter'],a,z,x.get('anchor'),rr[0]['review_status']);link('mechanism',key,ek,'EDITORIAL_SOURCE_ANCHOR','r03_story_chains')
   if b in ('R05','R06','R07'):
    t={'R05':'r05_v21_chain_evidence','R06':'r06_v25_chain_evidence','R07':'r07_v23_chain_evidence'}[b]
    for x in rows(t,f"where chain_id='{r['id']}'"):
     link('mechanism',key,getek(x['evidence_id']),'CHAIN_LINK',t)
assert c.execute('select count(*) from v28_mechanisms').fetchone()[0]==68
# Chapter-level navigation + coverage. Preserve reviewed beats exactly (no hallucinated full semantic proof).
table('v28_chapters','book_id text,chapter_no integer,title text,chapter_id text,start_char integer,end_char integer,chapter_sha256 text,beat_id text,goal text,obstacle text,action text,reversal text,payoff text,cost text,next_hook text,old_review_status text,reading_scope text,evidence_count integer,fact_count integer,source_review_fact_count integer,primary key(book_id,chapter_no)')
beats={(r['book_id'],r['chapter_no']):r for r in rows('plot_beats')}; assert len(beats)==700
for (b,n),r in chap.items():
 bb=beats[b,n];es=c.execute('select count(*) from v28_evidence where book_id=? and chapter_no=?',(b,n)).fetchone()[0];fc=c.execute('select count(*) from v28_facts where book_id=? and chapter_no=?',(b,n)).fetchone()[0];fs=c.execute("select count(*) from v28_facts where book_id=? and chapter_no=? and usage_class!='CHAPTER_ONLY_CANDIDATE' and primary_evidence_key is not null",(b,n)).fetchone()[0]
 assert es>0 and fc>0 and fs>0,(b,n,es,fc,fs)
 scope=c.execute('select scope from reading_audit where book_id=? and chapter_no=?',(b,n)).fetchone()[0]
 # No automatic certification from old labels.
 put('v28_chapters',b,n,r['title'],r['chapter_id'],r['start_char'],r['end_char'],r['sha256'],bb['beat_id'],bb['goal'],bb['obstacle'],bb['action'],bb['turn'],bb['payoff'],bb['cost'],bb['next_hook'],bb['verification'],scope,es,fc,fs)
 for e in c.execute('select evidence_key from v28_evidence where book_id=? and chapter_no=? order by end_char-start_char desc limit 3',(b,n)):link('chapter',bb['beat_id'],e[0],'CHAPTER_NAVIGATION_NOT_FULL_PROOF','v28_chapters')
# Correction overlay audit; old tables deliberately preserved.
table('v28_corrections','book_id text,chapter_no integer,source_table text,record_id text,old_value text,new_value text,reason text')
for x in corrections:put('v28_corrections',*x)
table('v28_tag_dictionary','tag text primary key,search_synonyms text,definition text')
TAGS={'信息优势':('情报,信息差,预知,解析,洞察','先取得可验证信息再作选择'),'资源稀缺':('缺粮,缺水,缺油,稀缺,短缺','资源不足与价值变化驱动选择'),'时间压力':('倒计时,时限,灾前,期限','限时事件制造紧迫'),'能力兑现':('金手指,爽点,实战,能力','既有能力解决当前问题并有实际回报'),'升级兑现':('升级,强化,进化,晋升,等级','前置条件与完成、使用验证分离'),'能力限制':('限制,代价,上限,反噬,消耗','能力约束保留未来冲突'),'能力成长':('成长,属性,训练,进阶','通过成本提高自身能力'),'成长试验':('试验,研发,测试,失败,验证','先验假设、失败、重新选择与观察'),'资源筹备':('储备,囤货,筹备,材料','积累资源使后续危机有解'),'资源交易':('交易,市场,经济,报价,价格,货币','实际交换及成本结算'),'资源分配':('分配,分红,利益,奖励','资源共享及权责矛盾'),'防御建设':('防御,加固,基地,安全屋,房车','建设防护并承担投入'),'防御实测':('测试防护,围攻,抗击,实战','阻止危机是防护的实际回报'),'探索获利':('探索,搜集,搜刮,战利品','外部行动所得及成本'),'危机转收益':('逆袭,反杀,战后收益,转危为机','把威胁转成可利用的收益'),'价值反转':('价值变化,反差,低估,反转','原本被低估或无价值对象重新定价'),'信任合作':('盟友,伙伴,合作,信任,入队','行动证明合作价值'),'人际边界':('边界,拒绝,关系,选择','人物保留自主利益与关系边界'),'人际冲突':('背叛,敌意,纠纷,道德','人际目标不一致升级'),'互惠':('报恩,回礼,回报,合作','双方各有付出及所得'),'知识技能':('技能,技术,人才,知识','知识和技能形成非装备优势'),'势力竞争':('公会,联盟,组织,势力','不同组织之间利益冲突'),'组织治理':('团队,管理,人口,治理,规则','发展引出治理问题'),'生产建设':('工业,生产,农业,建造,制造','从一次性资源转向长期生产'),'强敌压迫':('强敌,压迫,逃生,危机','超出原有能力的外部压力'),'冲突升级':('冲突,升级冲突,围攻,反击','第一次障碍发展为更强压力'),'信息暴露':('暴露,秘密,泄密,后果','既有优势引出暴露风险'),'伏笔回收':('伏笔,回收,旧道具,兑现','早期信息或资源成为后续破局条件'),'规则利用':('规则,系统,任务,选择,条件','掌握规则并在边界内重新选择'),'身份反转':('身份,倒戈,阵营,伪装','角色身份或阵营变化重塑局势'),'资产获得':('领地,建城,资产,产权','短期成本换取长期可用资产'),'灾害变化':('灾害,极寒,辐射,天灾','环境变化令上一阶段方案失效'),'代价':('代价,损失,消耗,伤亡','收益必须保留对应约束和损失'),'兑现':('收获,回报,兑现,收益','实际结果与期待区分')}
for tag in sorted({t for v in TAG.values() for x in v for t in x.split(',')}):
 syn,definition=TAGS[tag];put('v28_tag_dictionary',tag,syn,definition)
# Candidate auto tags remain separate and explicitly not default.
c.execute("create view v28_legacy_candidates as select mechanism_id,book_id,chapter_start,chapter_end,mechanism_tag,verification from creative_mechanisms where verification like 'AUTO_TAG%'")
c.execute('create view v28_topics as select t.*,b.title as book_title from work_topics t join v28_books b using(book_id)')
c.execute('create view v28_ready_mechanisms as select m.*,b.title as book_title from v28_mechanisms m join v28_books b using(book_id)')
c.execute("create view v28_fact_lookup as select f.*,b.title book_title,e.start_char,e.end_char from v28_facts f join v28_books b using(book_id) left join v28_evidence e on e.evidence_key=f.primary_evidence_key where usage_class!='CHAPTER_ONLY_CANDIDATE'")
c.execute('create view v28_canonical_entities as select * from v28_entities where entity_id=canonical_id')
for t,cols in [('v28_facts','book_id,chapter_no'),('v28_evidence','book_id,chapter_no'),('v28_ledgers','book_id,chapter_no'),('v28_mechanisms','book_id,chapter_start'),('v28_record_evidence','record_type,record_key'),('v28_mechanism_tags','tag,mechanism_key'),('v28_risks','book_id,chapter_start,chapter_end'),('v28_entities','book_id,canonical_id'),('v28_relations','book_id,chapter_no')]:c.execute(f'create index {t}_idx on {t}({cols})')
# final QA gates: validate every new pool slice and link, preserve all prior tables and views.
assert not quarantine,quarantine[:20]
for e in rows('v28_evidence'):
 assert span(e['book_id'],e['chapter_no'],e['start_char'],e['end_char']) and texts[e['book_id']][e['start_char']:e['end_char']]==e['excerpt'] and sha(e['excerpt'])==e['excerpt_sha256']
assert not c.execute('select count(*) from v28_record_evidence l left join v28_evidence e using(evidence_key) where e.evidence_key is null').fetchone()[0]
assert c.execute('select count(*) from v28_chapters').fetchone()[0]==700
for k in ['goal','obstacle','action','reversal','payoff','cost','next_hook']:
 assert not c.execute(f"select count(*) from v28_chapters where {k} is null or trim({k})='' ").fetchone()[0]
 assert not c.execute(f'select book_id,{k},count(*) from v28_chapters group by 1,2 having count(*)>=4').fetchall(),k
for m in rows('v28_mechanisms'):
 assert c.execute('select count(*) from v28_record_evidence where record_type=\'mechanism\' and record_key=?',(m['mechanism_key'],)).fetchone()[0]>0,m
# record evidence links: all exact source IDs in source relations resolve in union.
linkcheck={}
for t in ['r01_v27_record_evidence','r01_v27_fact_links','r05_v22_evidence_links','r05_v21_chain_evidence','r06_v25_record_evidence','r06_v25_chain_evidence','r06_v26_cross_links','r07_v23_record_evidence','r07_v23_chain_evidence']:
 rr=rows(t);bad=[r['evidence_id'] for r in rr if not getek(r['evidence_id'])];assert not bad,(t,bad[:5]);linkcheck[t]=len(rr)
c.commit();c.execute('attach database ? as prior',(str(args.base.resolve()),));unchanged=0
for name, in c.execute("select name from prior.sqlite_master where type='table' order by name").fetchall():
 # FTS virtual table content is covered by its backing tables; compare rows including multiplicity via count and set equality.
 q='"'+name.replace('"','""')+'"';n1=c.execute(f'select count(*) from main.{q}').fetchone()[0];n2=c.execute(f'select count(*) from prior.{q}').fetchone()[0];assert n1==n2,name
 assert not c.execute(f'select * from main.{q} except select * from prior.{q} limit 1').fetchone(),name
 assert not c.execute(f'select * from prior.{q} except select * from main.{q} limit 1').fetchone(),name
 unchanged+=1
c.execute('detach database prior');assert c.execute('pragma integrity_check').fetchone()[0]=='ok'
table('v28_book_coverage','book_id text primary key,title text,version text,chapter_count integer,chapter_hash_pass integer,chapters_with_evidence integer,chapters_with_fact_or_candidate integer,chapters_with_source_review_fact integer,fact_index_records integer,chapter_only_candidates integer,evidence_unique_ranges integer,raw_entities integer,canonical_entities integer,relations integer,ledger_observations integer,accounts integer,editorial_mechanisms integer,risks integer')
for b in order:
 def cnt(t,extra=''):return c.execute(f'select count(*) from {t} where book_id=? {extra}',(b,)).fetchone()[0]
 put('v28_book_coverage',b,books[b]['title'],versions[b],100,100,cnt('v28_chapters','and evidence_count>0'),cnt('v28_chapters','and fact_count>0'),cnt('v28_chapters','and source_review_fact_count>0'),cnt('v28_facts'),cnt('v28_facts',"and usage_class='CHAPTER_ONLY_CANDIDATE'"),cnt('v28_evidence'),cnt('v28_entities'),cnt('v28_canonical_entities'),cnt('v28_relations'),cnt('v28_ledgers'),cnt('v28_accounts'),cnt('v28_mechanisms'),cnt('v28_risks'))
table('v28_quality_gates','criterion text primary key,result text,evidence text,limit_note text')
reloc=sum(v for (t,s),v in audit.items() if s=='RELOCATED_UNIQUE_EXACT');nwin=len(pool)
for x in [('SQLite完整性','PASS','integrity_check=ok','不等于内容语义证明'),('源章冻结','PASS','700/700 SHA256，7部原著文件指纹','使用相同UTF8文本及换行归一方式'),('剧情卡结构','PASS','700/700；7字段非空；单书没有同字段重复>=4','内容属之前关键场景核读'),('统一证据','PASS',f'{nwin}个去重精确范围；{reloc}条旧坐标唯一重定位；0隔离失败','仅字面位置验证；语义须结合上下文'),('事实入口','PASS_WITH_LIMIT','V18/V20等独立表与其他作品当前入口统一；R04旧事件候选分级','700章均有非候选有定位事实；不等于各章全部事实已审定；候选除外'),('机制入口','PASS_WITH_LIMIT','68条编辑归纳，201条自动候选隔离；人工跨书标签','机制仅检索辅助，前100章之外不推断'),('关系与身份','PASS_WITH_LIMIT','按已审核别名映射；未知对象保留文本','不自动合并、非全人物身份审计'),('关联引用','PASS',f'{sum(linkcheck.values())}个既有证据ID关联均在两个证据库并集中解析','关联并不证明复合结论全部成立'),('资源与任务状态','PASS_WITH_LIMIT','统一事件观察和跨章账；保留原文状态及未知余额','禁止跨表累加、禁止把预告当实得'),('历史保护','PASS',f'{unchanged}张旧表行数和双向差集一致','旧表为历史档案，不作为V28默认入口'),('统合使用边界','PASS_WITH_LIMIT','允许参考检索、原创规划、按需回读','不承诺全文精读；新书作者锁和写作卡优先')]:put('v28_quality_gates',*x)
c.commit();assert c.execute('pragma integrity_check').fetchone()[0]=='ok'
def export(t,name,where=''):
 q=c.execute(f'select * from {t} {where}');f=out/name
 with f.open('w',encoding='utf-8-sig',newline='') as h:
  w=csv.writer(h);w.writerow([x[0] for x in q.description]);w.writerows(q)
for t,name in [('v28_books','七书原著清单'),('v28_topics','作品独有专题目录'),('v28_book_coverage','七书覆盖与分级统计'),('v28_chapters','700章剧情索引'),('v28_facts','统一事实索引'),('v28_ledgers','资源与能力流水索引'),('v28_accounts','跨章实证账索引'),('v28_entities','实体身份索引'),('v28_relations','关系变化索引'),('v28_mechanisms','68条跨书创作机制'),('v28_mechanism_tags','机制标签关联'),('v28_tag_dictionary','跨书标签字典'),('v28_risks','原著风险与边界索引'),('v28_record_evidence','记录证据关联'),('v28_evidence_alias','原文坐标与旧记录映射'),('v28_corrections','联合验收语义修正留痕'),('v28_quality_gates','联合验收门槛')]:export(t,'V28_'+name+'.csv')
export('v28_evidence','V28_去重原文证据索引.csv')
export('v28_evidence_alias','V28_旧坐标重定位明细.csv',"where coordinate_status='RELOCATED_UNIQUE_EXACT'")
summary={'counts':{t:c.execute(f'select count(*) from {t}').fetchone()[0] for t in ['v28_books','v28_topics','v28_chapters','v28_facts','v28_fact_lookup','v28_evidence','v28_evidence_alias','v28_record_evidence','v28_ledgers','v28_accounts','v28_entities','v28_canonical_entities','v28_relations','v28_mechanisms','v28_mechanism_tags','v28_tag_dictionary','v28_risks','v28_legacy_candidates','v28_corrections']},'realigned':reloc,'unchanged_tables':unchanged,'all_source_link_checks':linkcheck,'coordinate_by_table':[{'table':t,'status':s,'count':v} for (t,s),v in sorted(audit.items())],'books':rows('v28_book_coverage'),'full_text_verified':False,'base_sha256':hashlib.sha256(args.base.read_bytes()).hexdigest()}
(out/'V28_统计与校验.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps(summary,ensure_ascii=False,indent=2));c.close()

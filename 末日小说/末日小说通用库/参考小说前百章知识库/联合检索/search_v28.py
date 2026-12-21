#!/usr/bin/env python3
"""Read-only V28 search. Chinese substring matching; explicit synonym mapping for mechanism tags."""
import argparse, sqlite3, json, hashlib, sys
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--db',type=Path,default=Path(__file__).with_name('七本小说前100章_七书联合验收_V28.sqlite'))
p.add_argument('kind',choices=['mechanism','chapter','fact','ledger','account','entity','relation','risk','topic','evidence','tags','coverage'])
p.add_argument('--book',choices=[f'R{i:02d}' for i in range(1,8)])
p.add_argument('--chapter',type=int,choices=range(1,101),metavar='1..100');p.add_argument('--query',default='');p.add_argument('--tag',action='append',default=[]);p.add_argument('--key');p.add_argument('--limit',type=int,default=12);p.add_argument('--sources',type=Path);p.add_argument('--full-chapter',action='store_true');p.add_argument('--include-candidates',action='store_true');a=p.parse_args()
if not 1<=a.limit<=100: p.error('--limit must be 1..100')
if a.full_chapter and (a.kind!='chapter' or not a.book or not a.chapter or not a.sources):p.error('--full-chapter requires chapter --book --chapter --sources')
c=sqlite3.connect(a.db.resolve().as_uri()+'?mode=ro',uri=True);c.row_factory=sqlite3.Row
T={'mechanism':'v28_ready_mechanisms','chapter':'v28_chapters','fact':'v28_facts' if a.include_candidates else 'v28_fact_lookup','ledger':'v28_ledgers','account':'v28_accounts','entity':'v28_canonical_entities','relation':'v28_relations','risk':'v28_risks','topic':'v28_topics','evidence':'v28_evidence','tags':'v28_tag_dictionary','coverage':'v28_book_coverage'}
t=T[a.kind];cols=[x[1] for x in c.execute('pragma table_info('+t+')')];rs=[dict(r) for r in c.execute('select * from '+t)];tags=[dict(r) for r in c.execute('select * from v28_tag_dictionary')]
if a.book:rs=[r for r in rs if r.get('book_id')==a.book]
if a.chapter:
 def in_ch(r):return r.get('chapter_no')==a.chapter or (isinstance(r.get('chapter_start'),int) and isinstance(r.get('chapter_end'),int) and r['chapter_start']<=a.chapter<=r['chapter_end'])
 if not any(x in cols for x in ['chapter_no','chapter_start']):p.error('this entry has no numeric chapter filter; use --query or --book')
 rs=[r for r in rs if in_ch(r)]
if a.key:rs=[r for r in rs if a.key in [str(v) for v in r.values()]]
if a.tag:
 if a.kind!='mechanism':p.error('--tag is for mechanism')
 for term in a.tag:
  matches={r['tag'] for r in tags if term==r['tag'] or term in r['search_synonyms'].split(',')}
  if not matches:p.error('unknown tag or exact synonym: '+term+'; use tags')
  rs=[r for r in rs if matches & set([r['tag_primary'],*r['tag_secondary'].split(',')])]
for term in a.query.split():rs=[r for r in rs if term.casefold() in json.dumps(r,ensure_ascii=False).casefold()]
count=len(rs);rs=rs[:a.limit]
B={r['book_id']:dict(r) for r in c.execute('select * from v28_books')};cache={}
def verify(b,n):
 if b not in cache:cache[b]=(a.sources/B[b]['source_filename']).read_text(encoding='utf-8')
 r=c.execute('select * from v28_chapters where book_id=? and chapter_no=?',(b,n)).fetchone();s=cache[b][r['start_char']:r['end_char']];assert hashlib.sha256(s.encode()).hexdigest()==r['chapter_sha256'],f'{b}章{n}原文不匹配';return s
for r in rs:
 k={'mechanism':'mechanism_key','fact':'fact_key','chapter':'beat_id','ledger':'ledger_key','relation':'relation_key','entity':'entity_id'}.get(a.kind)
 if k and k in r:
  links=[dict(x) for x in c.execute('select l.role,e.evidence_key,e.book_id,e.chapter_no,e.start_char,e.end_char from v28_record_evidence l join v28_evidence e using(evidence_key) where l.record_type=? and l.record_key=? order by e.chapter_no,e.start_char',(a.kind,r[k]))];r['evidence_links']=links
  if a.sources:
   for x in links:verify(x['book_id'],x['chapter_no']);x['source_range_sha_checked']=True
 if a.sources and a.kind=='evidence':
  verify(r['book_id'],r['chapter_no']);assert cache[r['book_id']][r['start_char']:r['end_char']]==r['excerpt'];r['source_range_sha_checked']=True
 if a.kind=='chapter' and a.sources:
  s=verify(r['book_id'],r['chapter_no']);r['source_chapter_sha_checked']=True
  if a.full_chapter:r['original_chapter_text']=s
print(json.dumps({'kind':a.kind,'matching':count,'returned':len(rs),'warning':'检索与哈希核验不等于语义重读。需实际阅读原著完整相关事件。未核事实、计划、复合摘要不得作为既定结果。','records':rs},ensure_ascii=False,indent=2))

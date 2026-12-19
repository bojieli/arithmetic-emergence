from pathlib import Path
import json,csv,statistics
rows=[];checks=[];done=0
for f in sorted(Path('results').glob('*/*/*.out')):
 ref=Path('../../round1425/pulse')/f
 if not ref.exists():continue
 old={(r['noise'],r['b']):r for r in json.loads(ref.read_text()) if r['window']==1200}
 data=json.loads(f.read_text())
 assert len(old)==len(data)
 for r in data:
  y=old.pop((r['noise'],r['b']))
  checks.extend(abs(y[k]-r[k]) for k in ['end','endpair'])
  r['run']=int(f.parts[1])
 rows.extend(data);done+=1
assert max(checks,default=0)<1e-7
print(done,'of 120 batches',len(checks),'checks',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 groups={}
 for x in rows:
  k=tuple(x[j] for j in ('run','width','h','dt','seed','noise'))
  groups.setdefault(k,[]).append(x)
 cases={}
 for k,v in groups.items():
  if k[-1]==0:continue
  paired=v+groups[k[:-1]+(0,)]
  assert len(paired)==4
  cases.setdefault(k[:4]+k[-1:],[]).append(paired)
 for key,g in sorted(cases.items()):
  a=sum(all(abs(x['common'])>x['endpair']/2 for x in pair) for pair in g)
  b=sum(all(x['actual']==x['predicted'] for x in pair) for pair in g)
  print(key,len(g),'common,correct',a,b,'median worst relative',statistics.median(max(x['relative'] for x in p) for p in g),'max common, differential',*[max(abs(x[k]) for p in g for x in p) for k in ['common','difference']])

from pathlib import Path
import csv,json,statistics
refs={(int(r['run']),int(r['seed']),int(r['code'])):float(r['peak']) for r in csv.DictReader(open('../../round1539/forecast/summary.csv')) if r['loc']=='observer' and r['p']=='2'}
rows=[];seen=set();checks=[]
for f in sorted(Path('results').glob('*/*/*.out')):
 run=int(f.parents[1].name)
 code,seed=map(int,f.stem.split('_')[-2:])
 k=run,seed,code
 a=json.loads(f.read_text())
 checks.extend(a['checks'])
 r=a['result']
 if r is not None:
  if k not in refs:continue
  checks.append(abs(r['blind']-refs[k]))
  rows.append(dict(run=run,seed=seed,code=code,**r))
 assert k not in seen
 seen.add(k)
assert max(checks,default=0)<1e-8
print(len(seen),'of 48 batches',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for run,code in sorted({(r,c) for r,s,c in seen}):
  g=[r for r in rows if r['run']==run and r['code']==code]
  if g:print(run,code,len(g),sum(r['noise']>r['basis'] for r in g),sum(r['rateFixed']<=.5*r['noise'] for r in g),{k:statistics.median(r[k] for r in g) for k in ['clean','noisy','cleanRate','blind','noise','rateFixed','basis']})

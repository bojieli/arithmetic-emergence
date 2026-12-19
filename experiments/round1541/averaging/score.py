from pathlib import Path
import csv,json,statistics
refs={(int(r['run']),int(r['seed']),int(r['code'])):r for r in csv.DictReader(open('../../round1540/readout/summary.csv'))}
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
  checks.extend([abs(r['measured']-float(refs[k]['blind'])),abs(r['clean']-float(refs[k]['clean']))])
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
  if not g:continue
  for key in ['measured','target','reading','clean','rate']:
   pairs=[(r[key],r[key+'Avg']) for r in g]
   print(run,code,key,len(g),sum(a>b for a,b in pairs),statistics.median(a for a,b in pairs),statistics.median(b for a,b in pairs),'losses',[r['seed'] for r in g if r[key]<r[key+'Avg']])

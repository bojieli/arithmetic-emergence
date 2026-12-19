import json,csv,statistics
from pathlib import Path
rows=[];seen={}
for f in sorted(Path('results').glob('*/*/*.out')):
 _,h,d,_,_,s=map(float,f.stem.split('_'))
 run=int(f.parts[1]);k=(run,h,d,int(s))
 assert k not in seen
 x=dict(run=run,h=h,dt=d,seed=int(s),**json.loads(f.read_text()))
 seen[k]=x;rows.append(x)
print(len(rows),'of 48 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for run,h,d in sorted(set(k[:3] for k in seen)):
  g=[r for k,r in seen.items() if k[:3]==(run,h,d)]
  print(run,h,d,len(g),sum(r['offset']>.5 for r in g),sum(r['constant']<r['linear'] for r in g),sum(r['constant']<r['zero'] for r in g),*[statistics.median(r[k] for r in g) for k in ('offset','trend','residual','constant','linear')])
  if run==1495:
   pairs=[(r,seen[1466,h,d,r['seed']]) for r in g if (1466,h,d,r['seed']) in seen]
   assert all(r['full']==p['full'] for r,p in pairs)
   print('matched',len(pairs),'lower offset share',sum(r['offset']<p['offset'] for r,p in pairs))

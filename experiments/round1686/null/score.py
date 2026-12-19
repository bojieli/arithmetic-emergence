from pathlib import Path
from jobs import schedule
import csv,json
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();rows=[]
for p in sorted(Path('results').glob('*/*.out')):
 _,h,d,_,_,seed=expected[p.name]
 assert p.name not in seen
 seen.add(p.name)
 data=json.loads(p.read_text())
 for lam,r in zip([0,1,2,3,4],data['rows'],strict=True):
  assert lam==r['arm'] and r['scaled']<=r['retention']+1e-10
  valid=r['core'] and r['retention']>=.5 and r['energy']<=1e-5 and r['charge']<.001
  violation=r['bound'] is not None and r['bound']>500
  assert violation==(r['first'] is not None)
  rows.append(dict(seed=seed,h=h,dt=d,valid=valid,violation=violation,joint=valid and violation,**r))
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for e in sorted(set(r['arm'] for r in rows)):
  g=[r for r in rows if r['arm']==e]
  print(e,len(g),sum(r['valid'] for r in g),sum(r['joint'] for r in g))

from pathlib import Path
from jobs import schedule
import json,math,csv
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
seen=set();rows=[]
c=math.sqrt(.95/4)
levels=[.45,.65,.9,1.1,1.45]
fast=c*math.sqrt(sum(v*v for v in levels)*sum(v**-2 for v in levels))/5
for p in sorted(Path('results').glob('*/*.out')):
 _,h,d,_,_,seed=expected[p.name]
 assert p.name not in seen
 seen.add(p.name)
 data=json.loads(p.read_text())
 assert len(data['rows'])==10 and len(data['flight'])==5
 for arm,r in enumerate(data['flight']):
  g=[data['rows'][j] for j in (arm,arm+5)]
  energy=max(x['energy'] for x in g)
  physical=all(x['core'] and x['far'] and x['retention']>=.5 for x in g)
  valid=r['valid'] and energy<=1e-5
  v=r['speed'][0] if r['speed'] else None
  passed=valid and (abs(v-fast)<abs(v-c) if arm==4 else abs(v/c-1)<(.01 if arm==0 else .05))
  rows.append(dict(seed=seed,h=h,dt=d,arm=arm,energy=energy,readable=physical,passed=passed,joint=physical and passed,**r))
print(len(seen),'of 24 batches',c,fast)
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(r['seed'],r['h'],r['arm'],r['passed'],r['joint'],r['speed'],r['half'],r['fixed'],r['energy'])

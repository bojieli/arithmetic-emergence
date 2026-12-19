from jobs import schedule
from pathlib import Path
import csv,json,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
rows=[];seen=set();checks=[];hashes={}
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,profile,probe,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 digest=data['sha256']
 assert digest not in hashes
 hashes[digest]=f
 a=data['rows']
 assert len(a)==10
 if not probe:
  ref=Path('../../round1304/coupling')/f
  if ref.exists():
   for x,y in zip(a[::2],json.loads(ref.read_text())['rows'],strict=True):
    checks.append(max(abs(x[k]-y['pair' if k=='firstpair' else k]) for k in ['ordinary','central','firstpair','retention','charge','energy']))
 for i,x in enumerate(a):
  assert (x['h'],x['dt'],x['seed'],x['eps'],x['noise'],x['lam'])==(h,d,seed,[0,.01,.003][probe],[1e-6,1e-5][i%2],(i//2)/4)
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert x['joint']==(x['timing'] and x['physical'])
  rows.append(x)
print(len(seen),'of 147 batches, R1304 checks',len(checks),'max difference',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 print('zero accepted',sum(x['accepted'] for x in rows if not x['eps']),'worst endpoint energy discrepancy',max(x['energy'] for x in rows))
 groups={}
 for x in rows:groups.setdefault(tuple(x[k] for k in ['lam','eps','noise','h','dt']),[]).append(x)
 for key,g in sorted(groups.items()):
  print(*key,len(g),'accepted,exact,inferred,readout,timing,physical,joint',*[sum(x[k] for x in g) for k in ('accepted','exact','inferred','readout','timing','physical','joint')])
 assert max(checks,default=0)<1e-9

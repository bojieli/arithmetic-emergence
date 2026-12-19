from jobs import schedule
from pathlib import Path
import csv,json,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
rows=[];seen=set();checks=[];hashes={}
for f in sorted(Path('results').glob('*/*.out')):
 s,h,d,_,_,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 digest=data['sha256']
 assert digest not in hashes
 hashes[digest]=f
 a=data['rows']
 assert len(a)==20
 base=Path('../../round1308/transfer/results/1301')/f.parent.name/f.name
 ref=json.loads(base.read_text()) if base.exists() else None
 for j,x in enumerate(a):
  assert (x['scale'],x['h'],x['dt'],x['seed'],x['stop'],x['noise'],x['eps'])==(s,h,d,seed,[4800,round(4800*s*s)][j%2],[1e-6,1e-5][j//2%2],[0,.001,.003,.006,.01][j//4])
  assert all(math.isfinite(v) for v in x.values() if v is not None)
  assert not x['joint'] or x['scaled_joint']
  if j%2==0 and ref:
   y=ref[j//2]
   assert all(x[k]==y[k] for k in ('accepted','exact','inferred','bands','readable','readout'))
   if y['accepted']:checks.append(max(abs(x[k]-y[k]) for k in ('pair','individual','error')))
  rows.append(x)
print(len(seen),'of 144 batches, accepted prefix checks',len(checks),max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 Path('raw.sha256').write_text(''.join(f'{k}  {v.parent.name}/{v.stem}.raw\n' for k,v in hashes.items()))
 print('worst endpoint energy error',max(x['energy'] for x in rows))
 groups={}
 for x in rows:groups.setdefault(tuple(x[k] for k in ['scale','h','dt','eps','noise','stop']),[]).append(x)
 for key,g in sorted(groups.items()):
  print(*key,len(g),'min fractions',min(x['retention'] for x in g),min(x['scaled'] for x in g),'infer,readout,timing,physical,fixed joint,scaled joint',*[sum(x[k] for x in g) for k in ('inferred','readout','timing','physical','joint','scaled_joint')])
 assert max(checks,default=0)<1e-6

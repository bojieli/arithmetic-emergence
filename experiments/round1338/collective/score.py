from jobs import schedule
from pathlib import Path
import json,csv,math
expected={'_'.join(map(str,j))+'.out':j for _,j in schedule()}
assert len(expected)==24
rows=[];seen=set();checks=[];digests=set()
for f in sorted(Path('results').glob('*/*.out')):
 s,h,dt,case,_,seed=expected[f.name]
 assert f.name not in seen
 seen.add(f.name)
 data=json.loads(f.read_text())
 assert data['sha256'] not in digests and len(data['rows'])==15
 digests.add(data['sha256'])
 ref=next(Path('../../round1316/interference/results').glob('*/'+f.name),None)
 if ref:base=json.loads(ref.read_text())['rows']
 for i,x in enumerate(data['rows']):
  assert (x['detector'],x['eps'])==(['site','uniform','smooth'][i//5],[0,.001,.003,.006,.01][i%5])
  assert all(math.isfinite(v) for k,v in x.items() if k!='detector')
  if ref and i<5:
   g=base[8*i:8*i+8:2]
   for k,y in [('pair',g[0]['pair']),('individual',max(g[0]['rate0'],g[0]['rate1'])),('charge',max(t['drift'] for t in g)),('retention',min(t['retention'] for t in g))]:checks.append(abs(x[k]-y))
  x.update(scale=s,h=h,dt=dt,case=case)
  rows.append(x)
print(len(seen),'of 24 batches, overlap checks',len(checks),'maximum',max(checks,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for x in rows:
  if not x['eps']:print(x['case'],x['scale'],x['h'],x['dt'],x['detector'],x['pair']*1e6,x['individual']*1e6,x['timing'],x['physical'])
 assert max(checks,default=0)<1e-8

from pathlib import Path
import numpy as np,csv,statistics,sys
source=Path('../../round1538/separation')
sys.path.insert(0,str(source))
from score import decode,signed,locations
refs={(int(r['run']),int(r['seed']),int(r['code']),r['loc'],float(r['eps'])):r for r in csv.DictReader(open(source/'individual.csv'))}
rows=[];seen=set();checks=[]
for run,base in [(1479,Path('../../round1480/profile')),(1497,source)]:
 for f in sorted((base/'results'/str(run)).glob('*/*.out')):
  code,seed=map(int,f.stem.split('_')[-2:])
  key=(run,seed,code)
  if key+('site',.01) not in refs:continue
  assert key not in seen
  seen.add(key)
  for loc,ages in decode(f,3).items():
   data=[]
   for eps,y in zip([.003,.006,.01],ages,strict=True):
    a=signed(y,loc,2/3)
    ref=refs.get(key+(loc,eps))
    assert (ref is None)==(a is None)
    if a is None:continue
    g=a[0]
    checks.extend([abs(g[abs(g).argmax()]-float(ref['peak'])),abs(g[-1]-float(ref['end']))])
    data.append(g)
   if len(data)<3:continue
   x,y,z=data
   for p in [0,1,2]:
    w=(10**p-3**p)/(6**p-3**p) if p else 1
    pred=x+w*(y-x)
    err=pred-z
    j=int(abs(err).argmax())
    rows.append(dict(run=run,seed=seed,code=code,loc=loc,p=p,peak=abs(err[j]),time=j*.5,rms=np.sqrt(np.mean(err**2)),relative=abs(err[j])/abs(z).max(),rate=abs(err[2400:]-err[:-2400]).max()/1200,end=err[-1]))
assert max(checks,default=0)<1e-10
print(len(seen),'of 48 batches',len(checks),'checks',max(checks,default=0))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for run,code in sorted({(r,c) for r,s,c in seen}):
  for loc in locations:
   sub=[r for r in rows if (r['run'],r['code'],r['loc'])==(run,code,loc)]
   if not sub:continue
   a,b,c=[np.array([r['peak'] for r in sub if r['p']==p]) for p in range(3)]
   print(run,code,loc,'covered',len(c),'quadratic wins',sum(c<np.minimum(a,b)),'median peaks',*[float(np.median(v)) for v in [a,b,c]],'median relative quadratic',statistics.median(r['relative'] for r in sub if r['p']==2))

import csv
from pathlib import Path
from jobs import schedule
from estimator import estimate
from pilot import graph
import numpy as np
def column(g):
 M=(np.diag(g.sum(axis=0))-g.astype(float))/8
 e,U=np.linalg.eigh(M)
 select=abs(e-e[1])<1e-9
 c=U[:,select]@U[0,select]
 return np.sort(c/c[0])
expected={'_'.join(map(str,j))+'.out':(rank,j) for rank,j in schedule()}
seen=set();rows=[];control=0;neg=set()
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 rank,(_,h,d,_,_,seed)=expected[f.name]
 a=np.loadtxt(f)
 assert a.shape==(4802,381) and np.isfinite(a).all()
 assert np.all(a[:,0]==np.arange(len(a))//2*.5) and np.all(a[:,1]==np.arange(len(a))%2)
 ref=next(Path('../../round1285/finite/results').glob('*/'+f.name))
 b=np.loadtxt(ref,usecols=(6,7,8,9)).reshape(2401,5,4)
 control=max(control,np.max(abs(b[:,:2]-a[:,2:6].reshape(2401,2,4))))
 for case in [0,1]:
  if case==0 and (h,d) in neg:continue
  if case==0:neg.add((h,d))
  rng=np.random.default_rng(128700+2*rank+case)
  perm=rng.permutation(125)
  signal=a[case::2,6:].reshape(2401,3,125)[:,:,perm]
  for error in ([0,1e-9,1e-8,1e-7,1e-6,1e-5] if case else [0]):
   data=signal if not error else signal+rng.uniform(-error,error,signal.shape)
   g,r,gap=estimate(data,h)
   declare=r==125 and gap>=.1 and np.array_equal(g,g.T)
   truth=graph()[np.ix_(perm,perm)]
   mistakes=np.count_nonzero(g!=truth)//2
   status=('wrong' if mistakes else 'exact') if declare else 'abstain'
   delta=np.max(abs(column(g)-column(graph()))) if status=='exact' else None
   rows.append(dict(h=h,dt=d,seed=seed,disturbed=case,bound=error,rank=r,gap=gap,missing_directed=mistakes,status=status,band_error=delta,pilot=int(rank==0)))
print(len(seen),'of 24 batches, baseline and disturbed projection checks, max difference',control)
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for case,err in sorted({(x['disturbed'],x['bound']) for x in rows}):
  group=[x for x in rows if (x['disturbed'],x['bound'])==(case,err)]
  print(case,err,'exact abstain wrong',*[sum(x['status']==s for x in group) for s in ('exact','abstain','wrong')],'min rank',min(x['rank'] for x in group),'min gap',min(x['gap'] for x in group),'worst band error',max((x['band_error'] for x in group if x['status']=='exact'),default=None))

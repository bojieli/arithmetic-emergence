import numpy as np,csv
from models import models
from estimator import solve
from jobs import schedule
from pathlib import Path
rows=[]
seen=set()
expected={'_'.join(map(str,j))+'.out':(rank,j) for rank,j in schedule()}
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 rank,(_,h,d,_,_,seed)=expected[f.name]
 raw=np.fromfile(f,dtype='<f8')
 assert np.isfinite(raw).all()
 B=raw[:250].reshape(2,125)
 assert np.ptp(B[0])==0 and np.all(np.unique(B[1],return_counts=True)[1]==25)
 a=raw[250:].reshape(2401,2,379)
 assert np.array_equal(a[0,0],a[0,1])
 for case in (0,1):
  rng=np.random.default_rng(1290000+2*rank+case)
  perm=rng.permutation(125)
  signal=a[:,case,4:].reshape(2401,3,125)[:,:,perm]
  z=a[:,case,:4:2]+1j*a[:,case,1:4:2]
  inc=np.angle(z[1:]*z[:-1].conj())
  minimum=(abs(z)/abs(z[0])).min()
  good=minimum>.05 and inc.min()>0 and inc.max()<np.pi
  for error in [0,1e-6,1e-5]:
   g,b,refit,ok,gap,ratio=solve(signal if error==0 else signal+rng.uniform(-error,error,signal.shape),h)
   predicted=int(np.ptp(refit)>.05) if ok else None
   exact=np.array_equal(g,models[0][np.ix_(perm,perm)])
   dev=np.max(abs(np.sqrt(refit/B[case,perm])-1)) if ok else None
   status=('pass' if exact and predicted==case and dev<.01 else 'fail') if ok else 'abstain'
   rows.append(dict(seed=seed,h=h,dt=d,case=case,error=error,readable=good,low=minimum,mininc=inc.min(),maxinc=inc.max(),gap=gap,accepted=ok,exact=ok and exact,pred=predicted,speed_error=dev,status=status))
print(len(seen),'of 24 batches')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for case,err in sorted({(x['case'],x['error']) for x in rows}):
  group=[x for x in rows if (x['case'],x['error'])==(case,err)]
  print(case,err,len(group),'pass fail abstain',*[sum(x['status']==s for x in group) for s in ('pass','fail','abstain')],'readable',sum(x['readable'] for x in group),'graph',sum(x['exact'] for x in group),'class',sum(x['pred']==case for x in group),'worst speed',max((x['speed_error'] for x in group if x['accepted']),default=None))

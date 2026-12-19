from estimator import solve
from models import models
from jobs import schedule
from pathlib import Path
import numpy as np,csv
rows=[]
for rank,job in schedule():
 _,h,d,_,_,seed=job
 f=next(Path('../../round1288/twins/results').glob('*/'+'_'.join(map(str,job))+'.out'))
 a=np.fromfile(f,dtype='<f8').reshape(2401,-1,3,125)
 for case in (0,1):
  rng=np.random.default_rng(128800+4*rank+case)
  perm=rng.permutation(125)
  signal=a[:,case][:,:,perm]
  for error in [0,1e-6,1e-5]:
   g,B,refit,ok,gap,ratio=solve(signal if error==0 else signal+rng.uniform(-error,error,signal.shape),h)
   truth=models[case][np.ix_(perm,perm)]
   status=('exact' if np.array_equal(g,truth) else 'wrong') if ok else 'abstain'
   rows.append(dict(seed=seed,h=h,dt=d,case=case,error=error,B=B,refit=refit,ratio=ratio,status=status,gap=gap))
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for err in [0,1e-6,1e-5]:
 a=[x for x in rows if x['error']==err]
 print(err,'exact abstain wrong',*[sum(x['status']==s for x in a) for s in ['exact','abstain','wrong']])
 for k in ['B','refit']:
  y=np.array([x[k] for x in a if np.isfinite(x[k])])
  if len(y):
   rel=np.abs(np.sqrt(np.maximum(y,0)/.95)-1)
   print(k,len(y),'range',min(y),max(y),'speed error <1%',sum(rel<.01),'max error',max(rel))

import csv
import numpy as np
from pathlib import Path
from jobs import schedule
from estimator import estimate

def graph(carry):
 a=np.zeros((125,125),bool)
 for i in range(125):
  x,y,z=i//5%5,i//25,i%5
  xx=25*((y+carry*(x==4))%5)+5*((x+1)%5)+z
  yy=25*((y+1)%5)+5*x+(z+x)%5
  for j in [xx,yy]:a[i,j]=a[j,i]=True
 assert np.all(a.sum(0)==4)
 return a

def moment(g):
 return int(np.trace(np.linalg.matrix_power(g.astype(int),5)))

models=[graph(0),graph(1)]
moments=list(map(moment,models))
assert moments[0]!=moments[1]
print('traces of A^5',moments)
expected={'_'.join(map(str,j))+'.out':(rank,j) for rank,j in schedule()}
seen=set();rows=[];controls=0;diff=[]
for f in sorted(Path('results').glob('*/*.out')):
 assert f.name not in seen
 seen.add(f.name)
 rank,(_,h,d,_,_,seed)=expected[f.name]
 B=4 if seed==9 else 2
 a=np.fromfile(f,dtype='<f8').reshape(2401,B,3,125)
 assert np.isfinite(a).all() and np.array_equal(a[0,0],a[0,1])
 diff.append(np.max(abs(a[:,0]-a[:,1])))
 if B==4:
  assert np.array_equal(a[:,2],a[:,3])
  controls+=a[:,2].size
 for case in range(B):
  rng=np.random.default_rng(128800+4*rank+case)
  perm=rng.permutation(125)
  signal=a[:,case][:,:,perm]
  for bound in ([0,1e-6,1e-5] if case<2 else [0]):
   data=signal if bound==0 else signal+rng.uniform(-bound,bound,signal.shape)
   g,r,gap=estimate(data,h)
   declare=r==125 and gap>=.1 and np.array_equal(g,g.T)
   trace=moment(g) if declare else None
   predicted=moments.index(trace) if trace in moments else None
   truth=models[case%2][np.ix_(perm,perm)]
   misses=np.count_nonzero(g!=truth)//2
   status=('exact' if misses==0 and predicted==case%2 else 'wrong') if declare else 'abstain'
   rows.append(dict(seed=seed,h=h,dt=d,model=case%2,disturbed=int(case<2),bound=bound,status=status,rank=r,gap=gap,missing_directed=misses,trace=trace))
print(len(seen),'of 24 batches','identical undisturbed pairs of readings',controls,'min peak model difference',min(diff,default=None))
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for case,model,err in sorted({(x['disturbed'],x['model'],x['bound']) for x in rows}):
  group=[x for x in rows if (x['disturbed'],x['model'],x['bound'])==(case,model,err)]
  print(case,model,err,'exact abstain wrong',*[sum(x['status']==s for x in group) for s in ('exact','abstain','wrong')],'min rank',min(x['rank'] for x in group),'min gap',min(x['gap'] for x in group))

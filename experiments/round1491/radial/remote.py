from pathlib import Path
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
import hashlib,json,numpy as np
for name,hsh in files.items():assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==hsh
controls=[]
for name in names:
 _,hs,ds,_,_,ss=Path(name).stem.split('_')
 h=float(hs);d=float(ds);seed=int(ss)
 raw=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 assert hashlib.sha256(raw).hexdigest()==hashes[name]
 controls.append(raw[:2401,0,13:].copy())
assert np.array_equal(*controls)
rng=np.random.default_rng([1340,seed,3,round(h*10),round(d*1e5)])
perm=rng.permutation(125)
X=controls[0].reshape(-1,3,125)[:,:,perm]
rows=[]
for noise in [1e-6,1e-5]:
 a=X+rng.uniform(-noise,noise,(9601,3,125))[:2401]
 for side in [0,2]:
  scramble=np.random.default_rng([1491,seed,round(h*10),round(d*1e5),side]).permutation(125)
  trial=a[:,side][:,scramble]
  for method in ['center','normalized']:
   def transform(x):
    y=x-x.mean(axis=1,keepdims=True)
    if method=='normalized':y/=np.linalg.norm(y,axis=1,keepdims=True)
    return y
   ref=transform(a[:,1]);other=transform(trial)
   for end in [4,16,64,300,1200]:
    n=end*2+1
    cost=cdist(ref[:n].T,other[:n].T,'sqeuclidean')
    i,j=linear_sum_assignment(cost)
    assert np.array_equal(i,np.arange(125)) and len(set(j))==125
    greedy=cost.argmin(axis=1)
    rows.append(dict(noise=noise,side=side,method=method,end=end,wrong=int(sum(scramble[j]!=i)),nearest=int(sum(scramble[greedy]!=i)),cost=float(cost[i,j].sum())))
print(json.dumps(dict(seed=seed,h=h,dt=d,rows=rows),allow_nan=False))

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
  for method in ['center']:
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
    x=ref[:n].T.copy()
    y=other[:n].T[j].copy()
    xy=x@y.T
    loss=np.diag(xy)[:,None]-xy
    dx=cdist(x,x,'cityblock')
    dy=cdist(y,y,'cityblock')
    den=2*np.maximum(dx,dy)
    np.fill_diagonal(den,1.)
    ties=(loss+loss.T)/den
    np.fill_diagonal(ties,np.inf)
    u,v=np.unravel_index(ties.argmin(),ties.shape)
    hi=float(ties[u,v])
    assert hi>0
    left=x[u]-x[v];right=y[u]-y[v]
    if dx[u,v]>dy[u,v]:left,right=right,left
    residual=float(abs((left-2*hi*np.sign(right))@right))
    assert residual<1e-11
    penalty=dx+dy
    def stable(delta):
     edges=loss-delta*penalty-(2*n*delta**2+1e-12)
     np.fill_diagonal(edges,0)
     return np.array_equal(linear_sum_assignment(edges)[1],i)
    assert not stable(hi)
    lower,upper=0.,hi
    for _ in range(28):
     mid=(lower+upper)/2
     if stable(mid):lower=mid
     else:upper=mid
    if lower:assert stable(lower)
    rows.append(dict(noise=noise,side=side,end=end,wrong=int(sum(scramble[j]!=i)),nearest=int(sum(scramble[greedy]!=i)),lower=lower,upper=hi,residual=residual,swap=[int(u),int(v)]))
print(json.dumps(dict(seed=seed,h=h,dt=d,rows=rows),allow_nan=False))

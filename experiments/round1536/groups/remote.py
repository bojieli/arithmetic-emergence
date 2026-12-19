from pathlib import Path
import numpy as np,hashlib,json
from fit import continuous
def width(X,h,noise):
 z=X[1:,1]-1
 C=z.T@z
 d=np.diag(C)
 dist=d[:,None]+d[None,:]-2*C
 idx=np.argsort(dist,axis=1)
 M=np.zeros((125,125),dtype=bool)
 M[np.arange(125)[:,None],idx[:,:5]]=True
 if not np.array_equal(M@M,M) or not np.array_equal(M,M.T):return None,None,None
 r=np.arange(125)
 margin=float(np.min(dist[r,idx[:,5]]/np.maximum(dist[r,idx[:,4]],1e-20)))
 residual=(X[0]-1)@(np.eye(125)-M/5)
 p=(residual**2).sum(axis=1)-100*noise**2/3
 w=float(np.sqrt(40*h/np.log(p[0]/p[2]))) if p.min()>0 and p[0]>p[2] else None
 return w,margin,M
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 data=json.loads(Path(name).read_text())['rows']
 rows=[]
 for i in range(2,5):
  x=data[10+2*i]
  h,d,seed=x['h'],x['dt'],x['seed']
  rng=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  X=a[:2401,i,13:].reshape(-1,3,125)[:,:,perm]
  for j,n in enumerate([1e-6,1e-5]):
   r=data[10+2*i+j]
   T=X+rng.uniform(-n,n,(9601,3,125))[:2401]
   lam,B=continuous(T,h)
   for val,k in [(lam,'estimate'),(B,'B')]:
    assert (val is None and r[k] is None) or abs(val-r[k])<1e-8
   w,gap,M=width(T,h,n)
   exact=bool(M is not None and np.array_equal(M,perm[:,None]%25==perm[None,:]%25))
   rows.append(dict(seed=seed,eps=x['eps'],noise=n,width=w,gap=gap,partition=M is not None,exact=exact,ratio=float(w/(20*np.sqrt(B/.95))) if w and B and B>0 else None))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))

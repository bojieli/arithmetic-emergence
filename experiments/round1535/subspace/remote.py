from pathlib import Path
import numpy as np,hashlib,json
from fit import continuous
def width(X,h,noise):
 Y=X-X.mean(axis=2,keepdims=True)
 z=Y[1:,1]
 e,V=np.linalg.eigh(z.T@z)
 U=V[:,-4:]
 assert np.linalg.norm(U.sum(axis=0))<1e-8 and e[-5]>0
 residual=Y[0]-(Y[0]@U)@U.T
 p=(residual**2).sum(axis=1)-120*noise**2/3
 w=float(np.sqrt(40*h/np.log(p[0]/p[2]))) if p.min()>0 and p[0]>p[2] else None
 return w,float(e[-4]/e[-5])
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
   w,gap=width(T,h,n)
   rows.append(dict(seed=seed,eps=x['eps'],noise=n,width=w,gap=gap,ratio=float(w/(20*np.sqrt(B/.95))) if w and B and B>0 else None))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))

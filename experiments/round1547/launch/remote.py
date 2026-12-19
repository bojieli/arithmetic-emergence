from pathlib import Path
import numpy as np,hashlib,json
from fit import continuous
def partition(X):
 z=X[1:,1]-1
 C=z.T@z
 d=np.diag(C)
 dist=d[:,None]+d[None,:]-2*C
 idx=np.argsort(dist,axis=1)
 M=np.zeros((125,125),dtype=bool)
 M[np.arange(125)[:,None],idx[:,:5]]=True
 if not np.array_equal(M@M,M) or not np.array_equal(M,M.T):return None
 r=np.arange(125)
 margin=float(np.min(dist[r,idx[:,5]]/np.maximum(dist[r,idx[:,4]],1e-20)))
 return M
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 records=json.loads(Path(name).read_text())['rows']
 rows=[]
 for i in range(1,5):
  x=records[11+2*i]
  h,d,seed=x['h'],x['dt'],x['seed']
  rng=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  X=a[:2401,i,13:].reshape(-1,3,125)[:,:,perm]
  rng.uniform(-1e-6,1e-6,(9601,3,125))
  X+=rng.uniform(-1e-5,1e-5,X.shape)
  lam,B=continuous(X,h)
  for val,k in [(lam,'estimate'),(B,'B')]:
   assert (val is None and x[k] is None) or abs(val-x[k])<1e-8
  M=partition(X)
  gram=None
  if M is not None:
   residual=(X[0]-1)@(np.eye(125)-M/5)
   gram=(residual@residual.T).tolist()
  exact=bool(M is not None and np.array_equal(M,perm[:,None]%25==perm[None,:]%25))
  rows.append(dict(eps=x['eps'],gram=gram,exact=exact))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))

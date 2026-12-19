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
src=Path('fit.py').read_text()
exec(src.replace('def continuous(', 'def extended(').replace('2401','9601'))
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(58801,5,388))
 records=json.loads(Path(name).read_text())['rows']
 rows=[]
 for i in (2,4):
  x=records[11+2*i]
  h,d,seed=x['h'],x['dt'],x['seed']
  perm=np.random.default_rng([1340,seed,i,round(h*10),round(d*1e5)]).permutation(125)
  X=a[:9601,i,13:].reshape(-1,3,125)[:,:,perm]
  X+=np.random.default_rng([1519,seed,i,rep]).uniform(-1e-5,1e-5,X.shape)
  lam,B=extended(X,h)
  M=partition(X[:2401])
  gram=None
  if M is not None:
   residual=(X[0]-1)@(np.eye(125)-M/5)
   gram=(residual@residual.T).tolist()
  exact=bool(M is not None and np.array_equal(M,perm[:,None]%25==perm[None,:]%25))
  rows.append(dict(eps=x['eps'],gram=gram,exact=exact,lam=lam,B=B))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))

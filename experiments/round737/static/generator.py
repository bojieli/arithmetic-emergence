from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor
import numpy as np,sys,ctypes as ct
sys.path.insert(0,'../../round718/mixing')
from cell import *
left=indices(steps.values()).T
@lru_cache(None)
def prepare(n):
 P=np.eye(N)[left].mean(axis=1)
 Q=np.array([np.linalg.matrix_power(P,t) for t in range(n+1)])
 # entry for relative offset current * start^-1
 inv=np.array([next(i for i,t in enumerate(G) if mul(g,t)==G[0]) for g in G])
 perm=indices(G)[:,inv]
 cdf=Q[:n, left,0]
 cdf/=np.where(cdf.sum(axis=2,keepdims=True)>0,cdf.sum(axis=2,keepdims=True),1)
 cdf=cdf.cumsum(axis=2);cdf[:,:,-1]=1
 return P,Q,perm,cdf
def gen(n,seed):
 P,Q,perm,cdf=prepare(n)
 rng=np.random.default_rng([n,seed,737])
 loop=np.empty((3,n,n,n),np.uint8);cut=np.empty_like(loop)
 for i in range(3):
    r=loop[i].swapaxes(2,2-i)
    q=cut[i].swapaxes(2,2-i)
    j=rng.integers(N,size=(n,n))
    r[:,:,0]=q[:,:,0]=j
    for t in range(1,n):
      u=rng.random((n,n))
      cur=r[:,:,t-1]
      nxt=(u[:,:,None]>cdf[n-t,perm[cur,j],:3]).sum(axis=2)
      r[:,:,t]=left[cur,nxt]
      q[:,:,t]=left[q[:,:,t-1],(4*u).astype(np.int32)]
    assert np.all((left[r[:,:,-1]]==j[:,:,None]).any(axis=2))
 return cut,loop

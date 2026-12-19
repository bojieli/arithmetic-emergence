import numpy as np
from scipy.linalg import eig
from scipy.special import j0,roots_legendre
from functools import lru_cache
@lru_cache(None)
def radial(h=1.,n=1000,W=70):
 if h==0:
  x,w=roots_legendre(64)
  x=(x+1)*20
  v=2*x/W**2
  return v,w[None,:]*20*np.exp(-x)*j0(np.array([0,10,20])[:,None]*np.sqrt(v))
 i=np.arange(n)
 L=np.zeros((n,n))
 L[0,:3]=[60,-64,4]
 for k in range(1,n):
  j=np.array([abs(k-2),k-1,k,k+1,k+2])
  co=np.array([1-1/k,-16+8/k,30,-16-8/k,1+1/k])
  for b,c in zip(j,co):
   if b<n:L[k,b]+=c
 # diagonal similarity to reduce condition number
 d=np.sqrt(np.where(i>0,i,.125))
 w,X=eig((L/(12*h*h))*d[:,None]/d[None,:],overwrite_a=True)
 assert abs(w.imag).max()<1e-9 and min(w.real)>0
 v=X.real/d[:,None]
 c=np.linalg.solve(v,np.exp(-.5*(i*h/W)**2))
 ix=np.rint(np.array([0,10,20])/h).astype(int);assert np.allclose(ix*h,[0,10,20])
 t=v[ix,:]*c[None,:]
 mask=w.real<(.23)**2
 # high frequency projection residual bounded by sum absolute coefficients
 print('radial h,n,active modes, discarded L1',h,n,mask.sum(),abs(t[:,~mask]).sum(axis=1))
 return w.real[mask],t[:,mask]
if __name__=='__main__':
 for h,n in [(1,1000),(1,1350),(.5,1750),(2,500)]:
  v,t=radial(h,n)
  print('launch',np.sum(t,axis=1),'lap',t@v)

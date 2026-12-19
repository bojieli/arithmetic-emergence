import itertools as it
import numpy as np
def scan(n,F):
 x=np.array(list(F));j=np.arange(n)
 U=np.roll(np.eye(n),1,axis=1)
 affine=(np.diff(x,n=2,axis=1)%n==0).all(axis=1)
 connected=np.any(x!=x[:,:1],axis=1)
 for q in range(1,(n+1)//2):
  a=4-2*np.cos(2*np.pi*(x[:,None,:]*q+j[None,:,None])/n)
  h=(a[...,None]*np.eye(n)-U-U.T)/8
  e=np.linalg.eigvalsh(h)
  m=np.sqrt(np.maximum(e[:,:,0],0))
  d=np.ptp(m,axis=1)/np.max(m,axis=1)
  v=np.max(np.ptp(e,axis=1),axis=1)
  z=connected&~affine
  i=np.where(z)[0][d[z].argmin()]
  print(n,q,len(x),sum(connected),sum(affine&connected),sum(d<1e-10),sum(v<1e-10),'closest',x[i],d[i],m[i])
  if n==5:
   idx=np.flatnonzero(z&(d<1e-10));print('false',x[idx[:5]])
   np.savetxt('scan%d.txt'%q,np.c_[x,d,v,m],fmt='%.14g')
scan(5,it.product(range(5),repeat=5))
scan(7,it.permutations(range(7)))

import numpy as np
def four(q,h,origin):
 j=np.rint(36-origin[:3]/h).astype(int)
 k=np.angle(q[1,j[1]+1]*q[1,j[1]-1].conj())/(2*h)
 w=np.angle(q[0,j[0]]*q[2,j[2]].conj())/2
 return k/w,(1/h+abs(k/w))/w
def fit(q,h,origin,x,D):
 rows=[];ph=[];last=None;lastz=None
 for t in range(D+1):
  z=origin[t]+h*np.arange(-36,37)
  use=(abs(z-x[t])<=8+1e-10)&(abs(z-x[D])<=D-t+1e-10)
  if not use.any():continue
  assert abs(z[0]-x[t])>8 and z[0]<x[t]<z[-1] and z[-1]-x[t]>8
  u=q[t,use];z=z[use]
  assert min(abs(u))>1e-12 and max(abs(z-x[D]))<=D-t+1e-9
  a=np.unwrap(np.angle(u))
  if len(z)>1:assert max(abs(np.diff(a)))<np.pi/2
  i=np.argmin(abs(z-x[t]))
  if last is not None:
   a-=2*np.pi*np.round((a[i]-last)/(2*np.pi))
   assert abs(a[i]-last)<np.pi/2
  last=a[i]
  rows.extend([[1,j,-t] for j in z]);ph.extend(a)
 X=np.array(rows);B=np.linalg.pinv(X)
 c,k,w=B@ph;v=k/w
 assert w>0 and abs(v)<1
 return v,np.linalg.norm(B[1]-v*B[2],1)/w,len(ph),max(abs(X@[c,k,w]-ph))

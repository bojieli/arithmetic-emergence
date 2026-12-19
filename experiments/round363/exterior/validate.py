import numpy as np
from scipy.special import roots_legendre
p=np.fromfile('main.p').reshape(-1,15)
d=np.fromfile('main.bin').reshape(-1,7)
idx={tuple(x):i for i,x in enumerate(p[:,:3])}
v=p[:,5:10]+1j*p[:,10:]
A,B=162.5,187.5
for m in [(0,0,0),(1,0,0),(0,3,-2),(3,4,1),(7,-2,-5)]:
 k,q=d[(d[:,:3]==m).all(1)][0,3:5]
 l=np.array([idx.get(tuple(x),-1) for x in p[:,:3]-m])
 i=np.flatnonzero(l>=0);j=l[i]
 w=p[i,3];z=p[j,3]
 c=p[i,4]*p[j,4]*(v[i]*v[j].conj()).sum(1)
 ans=0j
 for lo,hi,n in [(0,A,240),(A,B,64)]:
  x,h=roots_legendre(n);s=lo+(x+1)*(hi-lo)/2
  a=np.maximum(A-s,0);b=B-s
  G=(np.cos(k*a)-np.cos(k*b))/k**2 if k else (b*b-a*a)/2
  for r in range(0,n,24):
   sl=slice(r,r+24)
   u=s[sl,None]*w;t=s[sl,None]*z
   f=2*(np.cos(u)*np.cos(t)-2*z/w*np.sin(u)*np.sin(t))@c
   ans+=np.dot((G*h)[sl],f)*(hi-lo)/(2*(B-A))
 print(m,q,ans,abs(ans.real-q)/abs(q))
 assert abs(ans.real-q)<1e-8*abs(q)

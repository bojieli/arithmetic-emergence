import numpy as np
from scipy.special import j0,j1,roots_legendre
for n,m in [(2400,180),(4800,360)]:
 x,w=roots_legendre(n);k=2*(1+x);w=2*w*k*k*np.exp(-.5*((k-1)/.2)**2)
 s,t=roots_legendre(m);r=36*np.sin(np.pi/4*(s+1))
 dr=36*np.pi/4*np.cos(np.pi/4*(s+1))*t
 weights=4*np.pi*r*dr*np.sqrt(36**2-r**2)
 u=0
 for l,sign in [(k,1),(k+2*np.pi,-1)]:
  a=r[:,None]*l
  b=w*l
  phi=l[:,None]*np.array([0.,200.,500.,900.])
  u=u+sign*np.stack([j0(a)@(b[:,None]*np.sin(phi)),j1(a)@(b[:,None]*np.cos(phi))])
 e=.5*weights@np.sum(u*u,axis=0)
 standing=.5*weights@(np.pi*j0(np.pi*r))**2
 print(n,m,'standing',standing,'packet',e,'ratio',e/e[0])
 t=np.arange(901)
 err=0
 for i in range(0,len(t),50):
  phase=t[i:i+50,None]*k
  err=max(err,max(abs((np.cos(phase)-np.cos(phase+t[i:i+50,None]*2*np.pi))@w)))
 print('axis residual',err,'standing',max(abs(np.sin(t*np.pi))))
 assert e[0]>0 and max(e[1:]/e[0])<.01

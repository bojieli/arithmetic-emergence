import numpy as np
from evaluate import width
from numpy.polynomial.legendre import leggauss
nodes,weights=leggauss(4)
def integrate(t,r,a,h):
 f,V,K,G,H,v,g,z,zt,zr=a
 lo=np.maximum(-1.,(t-225-width)/r)
 hi=np.minimum(1.,(t-225)/r)
 dx=np.maximum(hi-lo,0)
 out=np.zeros((4,2))
 for n,w in zip(nodes,weights):
  m=lo+.5*(1+n)*dx
  x=(t-225-m*r)/width
  p=60*(1-6*x+6*x*x)/width**3
  y=.125*h*w*dx*(1-m*m)*r**4*p
  out[:,0]+=(y*(K+2*m*H+m*m*G)).sum(1)
  out[:,1]+=(y*(v+m*g)**2).sum(1)
 return out

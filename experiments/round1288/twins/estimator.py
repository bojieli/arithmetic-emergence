import numpy as np
from math import comb

def design(traces,h):
 # Centered second derivative with order 16 in sampling interval .5.
 m=8
 X=traces[:,1,:]
 c=X[m:-m]
 a=np.zeros_like(c)
 for k in range(1,m+1):
  w=(-1)**(k+1)*2*comb(2*m,m+k)/(k*k*comb(2*m,m)*.5**2)
  a+=w*((X[m+k:len(X)-m+k]-c)+(X[m-k:len(X)-m-k]-c))
 lap=((10+h)*(traces[m:-m,2]-c)+(10-h)*(traces[m:-m,0]-c))/(10*h*h)
 return c**2-1,4*(c**2-1)+16*(a-.95*lap)/c

def estimate(traces,h,cut=1e-5):
 X,Y=design(traces,h)
 coef,_,rank,_=np.linalg.lstsq(X,Y,rcond=cut)
 np.fill_diagonal(coef,-np.inf)
 order=np.argsort(coef,axis=0)[::-1]
 weights=np.take_along_axis(coef,order,axis=0)
 edges=np.zeros((125,125),dtype=bool)
 np.put_along_axis(edges,order[:4],True,axis=0)
 return edges,rank,float(np.min(weights[3]-weights[4]))

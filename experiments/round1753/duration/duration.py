import numpy as np
def longest(e,t):
 best=(0,0,0,0.)
 for sign in [-1,1]:
  u=sign*e-.0005*t
  z=np.minimum.accumulate(u)
  i=np.searchsorted(-z,-u,side='right')
  spans=np.arange(len(u))-i
  j=int(spans.argmax())
  if spans[j]>0:
   k=int(i[j])
   best=max(best,(j-k,k,j,float(1e6*(e[j]-e[k])/(t[j]-t[k]))))
  lag=max(1,int(spans[j])+1)
  if lag<len(u):assert np.all(u[lag:]<=z[:-lag])
 return best

import numpy as np
from math import comb
def continuous(trace,h):
 m=8
 x=trace[:len(trace),1,:]
 c=x[m:-m]
 acc=np.zeros_like(c)
 for k in range(1,m+1):
  w=(-1)**(k+1)*2*comb(2*m,m+k)/(k*k*comb(2*m,m)*.5**2)
  acc+=w*(x[m+k:len(x)-m+k]-c+x[m-k:len(x)-m-k]-c)
 lap=((10+h)*(trace[m:len(trace)-m,2]-c)+(10-h)*(trace[m:len(trace)-m,0]-c))/(10*h*h)
 rho=c.mean(axis=1,keepdims=True)
 y=c-rho
 w=(1-(np.arange(-6,7)/6)**2)**6
 w/=w.sum()
 def numerator(f):return c*f.mean(axis=1,keepdims=True)-y*f
 na,nz=map(numerator,(acc,lap))
 def relation(f,inv):return np.convolve((f*inv).mean(axis=1),w,'valid')
 lam=.5
 for step in range(6):
  inv=1/(rho+lam*y)
  a,z=relation(na,inv),relation(nz,inv)
  if z@z<1e-25:return None,None
  B=(a@z)/(z@z)
  if step==5:return float(lam),float(B)
  di=-y*inv**2
  da,dz=relation(na,di),relation(nz,di)
  db=(da@z+a@dz-2*B*(z@dz))/(z@z)
  res=a-B*z
  jac=da-B*dz-db*z
  if jac@jac<1e-25:return None,None
  lam=np.clip(lam-(jac@res)/(jac@jac),0.,1.)

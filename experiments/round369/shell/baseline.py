import numpy as np
from scipy.linalg import eigh_tridiagonal
def coeff(s,d,h):
 t=np.tanh(s);N=np.exp(t+h*t*t);C=np.tanh(4*(d-1)*t)/4
 derivative=N*(1+2*h*t)*(1-t*t)
 return N*np.exp(2*C),(derivative*np.exp(-C))**2
def solve(K,D,dx,L):
 r=np.arange(1,round(L/dx))*dx
 a=K/dx**2
 u=r*np.exp(-r/3)
 u/=np.linalg.norm(u)
 def potential(u):
  z=u*u
  return np.cumsum(z)/r+np.cumsum((z/r)[::-1])[::-1]-z/r
 for i in range(250):
  v=potential(u)
  e,y=eigh_tridiagonal(2*a-2*D*v,np.full(len(r)-1,-a),select='i',select_range=(0,0),tol=1e-13)
  y=y[:,0]*np.sign(y[0,0])
  if np.linalg.norm(y-u)<2e-11:break
  u=y
 else: raise RuntimeError('did not converge')
 T=a*np.sum(np.diff(np.r_[0,u,0])**2)
 P=D*(u*u)@v
 res=np.linalg.norm(-a*np.diff(np.r_[0,u,0],n=2)-2*D*v*u-(T-2*P)*u)
 return P-T,np.sqrt((u*u)@(r*r)),(2*T-P)/T,res
cases=[(1,0),(4/3,0),(2,0),(3,0),(2,.5)]
for dx,L,delta in [(.04,48,.0004),(.02,48,.0004),(.01,48,.0004),(.01,64,.0004),(.01,64,.0002)]:
 print('mesh radius increment',dx,L,delta,'baseline',*solve(1.,1.,dx,L),flush=True)
 for d,h in cases:
  lo,hi=np.array([solve(*coeff(s,d,h),dx,L) for s in (-delta,delta)])
  b,r=(np.log(hi[:2])-np.log(lo[:2]))/(2*delta)
  goal=9-6*d+8*h
  print('d h',d,h,'B slope,error',b,b-goal,'R slope',r,'virial,residual',*np.maximum(abs(hi[2:]),abs(lo[2:])),flush=True)
  if dx==.01:assert abs(b-goal)<.002

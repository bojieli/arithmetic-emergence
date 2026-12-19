import numpy as np
from scipy.linalg import eigh_tridiagonal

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
 return r,u/np.sqrt(dx),v,P-T,np.sqrt((u*u)@(r*r)),res

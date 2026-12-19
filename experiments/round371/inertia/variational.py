import numpy as np
from scipy.optimize import minimize
# Fourier density exp(-[a² kT²+b² kL²]/4), physical unit action
mu,w=np.polynomial.legendre.leggauss(128)
def solve(u,d):
 k=u/np.sqrt(1-u*u)
 def freq(k,s):
  return np.exp(np.tanh(s)+.5*np.tanh(s)**2)*np.sqrt(1+np.exp(.5*np.tanh(4*(d-1)*np.tanh(s)))*k*k)
 # Hessian of sqrt(1+k²)-uk, transverse and longitudinal
 Ht=1/np.sqrt(1+k*k);Hz=Ht**3
 g=(freq(k,1.e-6)-freq(k,-1.e-6))/2.e-6
 def energy(p):
  a,b=np.exp(p)
  kinetic=(2*Ht/a**2+Hz/b**2)/4
  pot=g*g*np.sum(w/((1-u*u*mu**2)*np.sqrt((1-mu**2)*a*a+mu**2*b*b)))/2
  return kinetic-pot
 ans=minimize(energy,[0.25,-.3],method='Nelder-Mead',options={'xatol':2.e-9,'fatol':1.e-14})
 assert ans.success
 return np.r_[-ans.fun,np.exp(ans.x)]
e0=solve(0,0)
for d in [-1,0,1,2,3]:
 for u in [.05,.15,.25,.35]:
  z=np.sqrt(1-u*u);b=1+(d-1)*u*u
  expected=np.array([z**(-7)*b**4,z**4/b**2,z**5/b**2])
  got=solve(u,d)/e0
  err=max(abs(got/expected-1))
  print(d,u,*got,err)
  assert err<5e-7

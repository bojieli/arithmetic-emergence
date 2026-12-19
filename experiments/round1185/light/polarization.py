"""Launch-only decomposition in the linear continuum massive branch."""
import numpy as np
from scipy.special import roots_hermite,roots_laguerre
m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
k=m/2;v=1/np.sqrt(5);g=np.sqrt(1.25)
for n in [32,64]:
 u,wu=roots_hermite(n)
 y,wy=roots_laguerre(n)
 w=wu[:,None]*wy[None,:]/np.sqrt(np.pi)
 for name,r,Wz,s in [('R1174',m,70,0),('R1182',g*m,70,0),('R1185',g*m,70/g,v)]:
  p=k+u[:,None]/Wz
  om=np.sqrt(m*m+p*p+y[None,:]/4900)
  C=r+s*(p-k)
  F=.25*(om+C)**2
  B=.25*(om-C)**2
  E=np.sum(w*(F+B))
  print(n,name,'opposite energy fraction',np.sum(w*B)/E,'axial momentum/energy',np.sum(w*p*C)/E,'energy in units of R1159 linear rest',Wz/70*E/(m*m+.75/4900))

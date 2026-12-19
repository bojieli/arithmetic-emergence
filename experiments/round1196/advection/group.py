"""Free forward intensity centroid velocity and asymptotic check."""
from project import *
def free(r,n):
 x,u=roots_hermitenorm(n);y,w=roots_laguerre(n)
 m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
 Z=W/g if r in (1194,1185) else W
 k=m/2+x[:,None]/(np.sqrt(2)*Z);pr=np.sqrt(y)[None,:]/W
 o=np.sqrt(m*m+k*k+pr*pr)
 d=g*m+(v*(k-m/2) if r in (1185,1195) else 0.)
 c=u[:,None]*w[None,:]/np.sqrt(2*np.pi)*(.5*(1+d/o))**2
 return (c*k/o).sum()/c.sum()
for r,ref in base.items():
 m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
 Z=W/g if r==1194 else W
 sigma=-1 if r==1194 else 1
 delta=free(r,64)-free(ref,64)
 first=sigma*v/(2*g**4*m*m*Z*Z)
 da=-sigma*v*v/(2*g*g*m*m*Z*Z)
 print(r,'free fitted centroid expectation',free(r,64),free(ref,64),delta,'asymptotic',first,'peak delta leading',da)
 assert abs(delta-(free(r,40)-free(ref,40)))<1e-12

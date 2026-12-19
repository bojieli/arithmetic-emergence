import numpy as np
from numpy.polynomial import Polynomial
from scipy.special import roots_hermitenorm
B=.95;c=np.sqrt(B);t=np.arange(1025)/4;offsets=np.array([0.,-12.,12.])
S=Polynomial([0.,0.,0.,10.,-15.,6.])
def mass(k):return np.sqrt((1-np.cos(2*np.pi*k/5))/4)
def null(u,r):
 a=(c*u-96)/64
 s=1+(r-1)*S
 def primitive(z,p):
  integ=(p*p-1).integ()
  return integ(np.clip(z,0,1))+(p(1)**2-1)*np.maximum(z-1,0)
 U=u+64/c*(primitive(a,s)+primitive(a-6,1-(r-1)*S))
 rho=1+(r-1)*(S(np.clip(a,0,1))-S(np.clip(a-6,0,1)))
 return U,rho
def coords(t,x,r):
 u=t-x/c;v=t+x/c
 U,rho=null(u,r)
 return (U+v)/2,c*(v-U)/2,rho
def paths(r):
 x=np.broadcast_to(offsets,(len(t),3)).copy()
 for it in range(7):
  T,X,rho=coords(t[:,None],x,r)
  x-=2*(X-offsets)/(1+rho*rho)
 T,X,rho=coords(t[:,None],x,r)
 assert max(abs(X-offsets).ravel())<1e-10
 return x,T,rho
def reference(T,X,k,W,n=384,deriv=False):
 m=mass(k);q,w=roots_hermitenorm(n);q=q/W;w=w/np.sqrt(2*np.pi)
 om=np.hypot(c*q,m);results=[]
 for lo in range(0,T.size,512):
  sl=slice(lo,lo+512);s=T.ravel()[sl,None];x=X.ravel()[sl,None]
  forward=.5*(1+m/om)*np.exp(1j*(q*x-om*s))
  reverse=.5*(1-m/om)*np.exp(1j*(q*x+om*s))
  modes=[(forward+reverse)@w]
  if deriv:modes.extend([1j*(reverse-forward)@(w*om),1j*(forward+reverse)@(w*q)])
  results.append(np.array(modes))
 result=np.hstack(results)
 return result.reshape(-1,*T.shape) if deriv else result[0].reshape(T.shape)
def initial(x,r,W,mapped):
 field=[];vel=[]
 for k in (1,2):
  z=np.exp(-.5*(x/W)**2).astype(complex);p=-1j*mass(k)*z
  if mapped:
   # The transformed field is exponentially small outside the active region.
   ix=(x< -96)&(x> -320)
   T,X,rho=coords(0,x[ix],r)
   f,ft,fx=reference(T,X,k,W,256,True)
   z[ix]=f;p[ix]=((1+rho*rho)*ft+c*(1-rho*rho)*fx)/2
  field.extend([z.real,z.imag]);vel.extend([p.real,p.imag])
 return np.array(field+vel)

"""Isolated scalar Coulomb exterior, same radial stencil and leapfrog sponge."""
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import eigs
from scipy.special import eval_genlaguerre
from score import mu,Q,L,T,shape
def levels(onset,gamma=.25,h=2,ell=4):
 dt=.2
 r=np.arange(h,onset+400+h,h)
 N=len(r)
 # Negative reduced-field fourth-order radial Laplacian on interior r>=h.
 diag=np.array([1,-16,30,-16,1])/(12*h*h)
 H=diags(diag,np.arange(-2,3),shape=(N,N),format='lil')
 H[0,0]+=(-1)**(ell+1)*diag[0]
 H[-1,-1]+=diag[3]
 H[-1,-2]+=diag[4]
 H[-2,-1]+=diag[4]
 H=H.tocsc()+diags(ell*(ell+1)/r**2+mu*(1-Q/r)**2)
 damp=gamma*np.maximum((r-onset)/400,0)**3
 for j in range(3):
  l=np.sqrt((ell+.5)**2+mu*Q**2)-.5
  n=l+1+j
  v=mu-(mu*Q/n)**2
  z=2*r*mu*Q/n
  exact=z**(l+1)*np.exp(-z/2)*eval_genlaguerre(j,2*l+1,z)
  exact=exact/np.linalg.norm(exact)
  analytic=2/dt*np.arcsin(dt*np.sqrt(v)/2)
  omega=analytic
  for step in range(12):
   B=H-diags(2j*damp*np.sin(dt*omega)/dt)
   vals,x=eigs(B,k=4,sigma=v,v0=exact,tol=1e-12)
   ix=np.argmax(abs(exact@x))
   u=x[:,ix];v=vals[ix]; new=2/dt*np.arcsin(dt*np.sqrt(v)/2)
   if abs(new-omega)<1e-13:
    omega=new;break
   omega=new
  resid=np.linalg.norm(H@u-2j*damp*np.sin(dt*omega)/dt*u-4*np.sin(dt*omega/2)**2/dt**2*u)
  assert resid<1e-10
  print('onset',onset,'degree',ell,'j',j,'analytic',analytic,'discrete',omega,
        'overlap',abs(exact@u),'retention at 120k',np.exp(120000*omega.imag),'residual',resid)
if __name__=='__main__':
 for l in [4,3]:
  for s in [800,400]:levels(s,ell=l)

import numpy as np,scipy.sparse as sp
from scipy.interpolate import CubicSpline
from pathlib import Path
s=np.arange(5)
L=(np.diag(4-2*np.cos(4*np.pi*s/5))-np.roll(np.eye(5),1,0)-np.roll(np.eye(5),-1,0))/8
m2=np.linalg.eigvalsh(L)[0]
def sol(w,h=.25,R=460):
 r=np.arange(h/2,R,h)
 T=sp.diags([-1.,2.,-1.],[-1,0,1],shape=(len(r),len(r)),format='csr')/h**2
 T[0,0]+=1/h**2
 Y=T.copy();Y[-1,-1]-=1/h**2
 d=np.load('../../round494/moving/rawm0.394591845_0.5_500.0_4_0.npz')
 q=d['A'];weights=np.array([1]+[2]*12)/25
 base=(q[:,0]*weights).sum(1)-1;u=(2*(q[:,1:3]**2*weights).sum((1,2)))**.5
 a=(m2-w*w)/(m2-.394591845**2);q0=d['r']
 def interp(x):return CubicSpline(np.r_[-q0[0],q0],np.r_[x[0],x])(r*np.sqrt(a))*a
 y=interp(base);u=interp(u)
 for k in range(20):
  g=np.r_[Y@(r*y)+r*m2*u**2*(1+y),T@(r*u)+r*(m2*(1+y)**2-w*w)*u]
  B=sp.diags(2*m2*u*(1+y))
  J=sp.bmat([[Y+sp.diags(m2*u**2),B],[B,T+sp.diags(m2*(1+y)**2-w*w)]],format='csc')
  if np.max(abs(g))<1e-11:break
  dy,du=np.split(sp.linalg.spsolve(J,-g),2);y+=dy/r;u+=du/r
 assert k<19 and np.max(abs(u))>.01
 dy,du=np.split(sp.linalg.spsolve(J,np.r_[0*y,2*w*r*u]),2)
 Q=w*h*np.sum((r*u)**2);dQ=Q/w+2*w*h*((r*u)@du)
 dG=2*h*dy@(Y@(r*y));alpha=dG/(3*w*dQ)
 print('w h m2 y0 u0 Q dQ dG alpha',w,h,m2,y[0],u[0],Q,dQ,dG,alpha,flush=True)
 return r,y,u,alpha
if __name__=='__main__':
 for w in [.394591845,.407]:
  for h in [.5,.25,.125]:
   r,y,u,alpha=sol(w,h)
  rfull=np.arange(0,440.005,.01)
  def interp(u):return CubicSpline(np.r_[-r[:4][::-1],r],np.r_[u[:4][::-1],u])(rfull)
  np.r_[w,m2,alpha,len(rfull),interp(y),interp(u)].astype(float).tofile(f'red{w}.bin')

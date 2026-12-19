import numpy as np
from pathlib import Path
exec(Path('baseline.py').read_text().split(' return P-T')[0]+' return r,u/np.sqrt(dx),v,P-T,np.sqrt((u*u)@(r*r)),res\n')
r,u,v,b,rms,res=solve(1.,1.,.01,64)
k=np.arange(5);U=np.roll(np.eye(5),1,axis=1)
e,y=np.linalg.eigh((np.diag(4-2*np.cos(4*np.pi*k/5))-U-U.T)/8.)
m=np.sqrt(e[0]);y=y[:,0]*np.sign(y[0,0])
print('ground',b,rms,res,'m',m,'cell',y)
for R in [16,20,24,28,32,36,40,48,56,64]:
 ell=R/4.63519;A=4*np.pi/(m**3*ell);tb=2*m*ell**2/.108513
 rr=np.arange(0,5*R+.01,.01)
 psi=np.interp(rr/ell,r,u/r)*np.sqrt(A/(4*np.pi*ell**3))
 t=np.clip((rr/R-3.5),0,1)
 psi*=np.cos(.5*np.pi*t)**2
 z=4*np.pi*rr**2*psi**2*.01;z*=A/z.sum();psi*=np.sqrt(A/(4*np.pi*np.sum(rr**2*psi**2)*.01))
 ir=np.zeros_like(rr);ir[1:]=1/rr[1:]
 s=-m/(4*np.pi)*(np.cumsum(z)*ir+np.cumsum(z*ir)[::-1][::-1] if False else np.cumsum(z)*ir+np.cumsum((z*ir)[::-1])[::-1]-z*ir)
 print(R,A,tb,psi[0],s[0],np.sqrt(2/m)*psi[0]*np.sqrt(5)*y[0], np.sqrt(z@(rr**2)/A))
 np.r_[m,A,tb,y,len(rr),psi,s].astype('d').tofile('profile%d.bin'%R)

import numpy as np
R=16
k=np.arange(5);U=np.roll(np.eye(5),1,axis=1)
e,y=np.linalg.eigh((np.diag(4-2*np.cos(2*np.pi*k/5))-U-U.T)/8.)
m=np.sqrt(e[0]);y=y[:,0]*np.sign(y[0,0])
ell=R/4.63519;A=4*np.pi/(m**3*ell);tb=2*m*ell**2/.108513
r=np.arange(0,5*R+.01,.01)
psi=np.where((r>R)&(r<4*R),np.sin(np.pi*(r-R)/(3*R))**4/np.maximum(r,1),0)
psi*=np.sqrt(A/(4*np.pi*np.sum(r**2*psi**2)*.01))
np.r_[m,A,tb,y,len(r),psi,r*0].astype('d').tofile('profile16.bin')

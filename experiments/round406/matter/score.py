import numpy as np,glob
from scipy.integrate import simpson
for path in sorted(glob.glob('r*.dat')):
 d=np.loadtxt(path).reshape(6401,4,11)
 z=np.fromfile(path[:-4]+'.bin').reshape(6401,4,5,5,3)
 e0=d[0,3,2]+d[0,3,4]**2/(8*np.pi*160)
 assert np.isfinite(z).all() and np.isfinite(d).all()
 F=np.fft.fft(z,axis=3)/5
 flux=-(F[...,1]*F[...,2].conj()).real.mean(axis=2)*(4*np.pi*d[:,:,1:2]**2)
 flux=flux[:,:,:3].copy();flux[:,:,1:]*=2
 assert np.max(abs(flux.sum(2)-d[:,:,9]))<1e-10
 for k in range(4):
  sl=slice(k*1600,(k+1)*1600+1)
  for j in range(4):
   t,r,E=d[sl,j,:3].T
   f=simpson(flux[sl,j],x=t,axis=0)/e0
   print(path,k,int(r[0]),*['%.9g'%x for x in [simpson(E,x=t)/800/e0,(E[0]-E[-1])/e0,*f,(E[0]-E[-1])/e0-f.sum()]])

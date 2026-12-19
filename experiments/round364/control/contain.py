import numpy as np
from pathlib import Path
for name in sorted(Path('.').glob('*_9.en')):
 D=np.fromfile(name).reshape(-1,7)
 Q=np.fromfile(name.with_suffix('.bin')).reshape(-1,7)
 assert np.array_equal(D[:,:4],Q[:,:4]) and abs(D[0,4]-1)<1e-10
 k=np.linalg.norm(D[:,:3],axis=1)*2*np.pi/600
 w=np.where(k==0,1,2)/600**3
 for r in [75,100,125]:
  x=k*r; f=np.sinc(x/np.pi)-np.cos(x)
  ball=4*np.pi*r**3*np.divide(f,x*x,out=np.full_like(x,1/3),where=x>0)*w
  g=-4*np.pi*r*f*w
  print(name.stem,r,*['%.9g'%a for a in (ball@D[:,4],ball@D[:,5],D[0,5],g@Q[:,4],g@(Q[:,4]-D[:,6]))])

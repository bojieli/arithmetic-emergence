from glob import glob
import numpy as np
from scipy.integrate import simpson
print('run R start stop E0 Q/E0 gradient/E0 retarded/E0 Eball/E0 dilation/E0 stress/E0 budgeterror stdQ')
for f in sorted(glob('r*.dat')):
 x=np.loadtxt(f).reshape(1281,3,9)
 assert np.all(np.isfinite(x))
 e0=x[0,2,2]+x[0,2,4]**2/(8*np.pi*160)
 for j in range(3):
  for t0,t1 in [(320,640),(320,480),(480,640)]:
   y=x[t0*2:t1*2+1,j,:]
   t,R,E,D,Q,F,H,S,P=simpson(y,dx=.5,axis=0)/(t1-t0)
   d=(y[-1,3]-y[0,3])/(t1-t0)
   print(f,R,t0,t1,*['%.9g'%z for z in [e0,Q/e0,F/e0,(F+H)/e0,E/e0,d/e0,P/e0,(E-d-S-P)/e0,y[:,4].std()/e0]])

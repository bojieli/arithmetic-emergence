import sys
sys.path.insert(0,'../../round649/formation')
import run
import numpy as np
rng=np.random.default_rng(658)
d=rng.normal(size=5)+1j*rng.normal(size=5)
v=run.coeff.copy();v/=np.linalg.norm(v)
d-=v*np.vdot(v,d);d/=np.linalg.norm(d)
for deg in (0,1,3,10,20,40,70,90):
 t=np.deg2rad(deg)
 run.coeff=v*np.cos(t)+d*np.sin(t)
 X=run.launch('selected',70,14,1,649,noise=1e-5)
 print(deg,abs(np.vdot(run.coeff,v))**2)
 with open(f'angle{deg}_1e-05.bin','wb') as f:
  run.idx.tofile(f);run.w.tofile(f);X.tofile(f)

from pathlib import Path
from scipy.optimize import brentq
import numpy as np
for dt in [.001,.025,.05,.1]:
 files=list(Path('.').glob('multi360_weak_1_'+str(dt)+'_*.npz'))+list(Path('.').glob('fine395_weak_1_'+str(dt)+'_*.npz'))
 roots=[]
 for f in sorted(files):
  a=np.load(f)
  if a['z'].real<0 or any(abs(z-a['z'])<1e-7 for z,*_ in roots):continue
  roots.append([complex(a['z']),a['power'].sum()*abs(a['coeff'][2])**2,f.name])
 def loss(t):return np.array([p*np.expm1(2*z.real*t)/(2*z.real*11.1054) for z,p,f in roots])
 t=brentq(lambda x:loss(x).sum()-.01,0,1e9)
 print(dt,'t1pct',round(t),'at 10M',loss(1e7).sum())
 for (z,p,f),v in zip(roots,loss(t)):print(f,z,'share',v*100)

from pathlib import Path
from scipy.optimize import brentq
import numpy as np
for dt in [.05,.025]:
 files=sum([list(Path('.').glob(prefix+'_weak_1_'+str(dt)+'_*.npz')) for prefix in ['fast360','odd360','multi360','fine395']],[])
 for e in [2,0,1]:
  roots=[]
  for f in sorted(files):
   a=np.load(f)
   if a['z'].real<0 or any(abs(z-a['z'])<1e-7 for z,*_ in roots):continue
   roots.append([complex(a['z']),a['power'].sum()*abs(a['coeff'][e])**2,f.name])
  def loss(t):return np.array([p*np.expm1(2*z.real*t)/(2*z.real*11.1054) for z,p,f in roots])
  ts=[brentq(lambda x:loss(x).sum()-q,0,1e9) for q in [1e-5,1e-4,1e-3,1e-2]]
  print(dt,['zero','1e-7','1e-5'][e],'0.001…1%',*np.round(ts).astype(int),'at 10M',loss(1e7).sum())
  for (z,p,f),v in zip(roots,loss(ts[-1])):
   if v>1e-8:print(f,z,'share',v*100)

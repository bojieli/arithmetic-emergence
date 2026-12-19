from pathlib import Path
import numpy as np,os
exec(Path('causal.py').read_text().split('def metrics')[0])
out=Path('query');out.mkdir(exist_ok=True)
for p in sorted(Path('compact').glob('*_motion_*npz')):
 f=out/p.name
 if f.exists():continue
 d=np.load(p)['data'];a=np.load(p.name)
 z=a['z'];W=a['W'];h=z[1]-z[0];t=np.arange(len(W))
 def phi(x):
  k=np.searchsorted(z,x)-1;y=(x-z[k])/h
  assert k.min()>=3 and k.max()+4<len(z)
  v=0
  for i in range(-3,5):
   b=np.prod([(y-j)/(i-j) for j in range(-3,5) if j!=i],axis=0)
   v+=W[t,:,k+i]*b[:,None]
  return np.r_[0,np.angle((v[1:]*v[:-1].conj()).sum(axis=1)).cumsum()]
 phase=[]
 for j in range(2):
  x=d[j,0]
  v=causal_speed(x,21)
  u=np.r_[0,np.cumsum(v)];u+=x[200]-u[200]
  assert np.max(abs(phi(x)-d[j,2]))<1.e-10
  phase.append(phi(u))
 np.savez_compressed(str(f)+'.tmp',phase=phase)
 os.replace(str(f)+'.tmp.npz',f)

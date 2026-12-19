from packet import sample
import sys,numpy as np
sys.path.insert(0,'../../round1136/convergence')
from orders import obs,stats,rc,W,C,F,calc
from pathlib import Path
k2=True; W=70.; C='../../round1128/width/compact/'
m=np.sqrt((2-2*np.cos((4 if k2 else 2)*np.pi/5))/8)
shift=np.array([.5,.05]) if k2 else np.array([1.,.025])
def free(h,dt,v):
 p=Path(f'packet-{h}-{dt}-{v}.npy')
 if not p.exists():
  x=sample(v,h,dt,n=int(1200/h),N=1500,width=W if k2 else 70,m=m)[1]
  np.save(p,x)
 return -np.unwrap(np.angle(np.load(p)))
def measured(new):
 if k2: return [calc(n,W) for n in (['compact/rest','compact/wide'] if new else [C+'rest',F+'wide'])]
 base=['../../round1135/confirm/compact/static','compact/axial5'] if new else ['../../round1123/timestep/compact/rest','../../round1126/axial/compact/axial5']
 for v,p in zip([0.,.5],base):
  a=rc.wave(Path(p));assert a['params'][3]==v and a['params'][2]==(.025 if new else .05)
  print(p,'total,E100 fraction,J hits,minimum amplitude,step range',a['total'],np.median(a['energies'][60:,1])/a['total'],sum(a['J'][6000::100]>.1),min(abs(a['q'][2000:]))/abs(a['q'][0]),min(np.diff(a['phase'])),max(np.diff(a['phase'])))
 return [rc.wave(Path(p))['phase'] for p in base]
old=np.array(measured(False))
d=np.array([free(*shift,v)-free(1.,.05,v) for v in [0.,.5]])
print('prior');a=obs(*old,.5)
print('forecast');b=obs(*(old+d),.5);stats(a,b,.5)
if '--forecast' not in sys.argv:
 print('measurement');z=np.array(measured(True));y=obs(*z,.5)
 print('change');stats(a,y,.5)
 print('prediction residual');stats(b,y,.5)
 print('conditional phase extrapolation');obs(*(z+(z-old)/(15 if k2 else 3)),.5)

import numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
c=.712768189823743
for pair in ['mm','pm','mp','pp']:
 orig=Path('../../round928/matrix')/f'{pair}pilot1.0_0.125.npz' if pair!='mm' else Path('../../round920/swap/wave1pilot1.0_0.125.npz')
 def read(f):
  a=np.load(f)['R'][:,0,:,:1073]
  return (a[1]-a[0])*1e6
 old=read(orig)
 for h in [1.,.5,.25]:
  f=Path(f'{pair}interp{h}_0.125.npz') if h==.25 else Path(f'{pair}pilot{h}_0.125.npz')
  if not f.exists():continue
  z=read(f)
  assert np.isfinite(z).all()
  if h==1:
   print('fold error microtime',pair,np.max(abs(z-old)))
   assert np.max(abs(z-old))<.001
  for key,t in [('post',480/c+np.arange(40,161)),('late',np.arange(900,1073))]:
   f=CubicSpline(np.arange(1073),np.vstack([z,z-old]).T)
   v=np.polyfit(t,f(t),1)[0]
   print(pair,h,key,'scalar full changes',np.round(v,6))

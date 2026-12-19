from pathlib import Path
import numpy as np,sys
sys.path.insert(0,'../../round943/center')
from demod import demod
for f in sorted(Path('.').glob('*.npz')):
 tag,h,dt,T=f.stem.split('_')
 z=np.load(f)
 for j,R in enumerate([28,36,42]):
  x,edge,a,b,d=z['x'][2*j]
  y=demod(x[:961],z['phase'][:961])[0]
  u=np.arange(800,961);w=np.arange(880,961)
  vel=np.polyfit(u,y[u],1)[0]
  for eps in [.004,.008]:
   age=(a+b+d)*1e6*eps**2
   print(tag,h,dt,R,eps,'x450 x960 slope age_mean fixed_mean age@800/840/880/920/960 and age slope ppm',*np.round([eps*y[450],eps*y[960],eps*vel,age[w].mean(),a[w].mean()*1e6*eps**2,*age[800:961:40],np.polyfit(w,age[w],1)[0]],9))

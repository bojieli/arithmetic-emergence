from pathlib import Path
import numpy as np,sys
sys.path.insert(0,'../../round943/center')
from demod import demod
def q(f):
 z=np.load(f)
 x,edge,a,b,d=z['x'][2]
 y=demod(x[:961],z['phase'][:961])[0]
 u=np.arange(800,961);w=np.arange(880,961)
 age=(a+b+d)*64
 return np.array([.008*y[450],.008*y[960],.008*np.polyfit(u,y[u],1)[0],age[w].mean(),np.polyfit(w,age[w],1)[0]])
print('tag, model, x450, x960, slope800, mean age, rate')
for tag in ['weak','mixed','pure']:
 f=f'{tag}_1.0_0.125_1000.npz'
 a,b,d=[q(Path(p)/f) for p in ['l1','.','l5']]
 for k,x in [('dipole',a),('dipole+3',b),('delta5',d-a)]:print(tag,k,*np.round(x,9))
 for h,dt in [(.5,.0625),(.5,.04)]:
  x=q(Path(f'{tag}_{h}_{dt}_1000.npz'))
  print(tag,h,dt,*np.round(x,9))

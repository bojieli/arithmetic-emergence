from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
c=.712768189823743
for f in sorted(Path('.').glob('forecast*.npz')):
 d=int(f.name.split('_')[1])
 data=np.load(f)
 t,x=data['t'],data['x']
 z=2*d/c
 y=np.asarray([x[0,0],x[1,0],x[0,0]-x[1,0],x[0,1]-x[1,1],x[0,4]-x[1,4]])*1e6
 g=CubicSpline(t,y.T)
 print(f.name,'return_W, return_M, predicted W−M, point W−M, field W−M')
 for a,b in [(660,720),(z-160,z-40),(z+40,z+160),(z+100,z+160)]:
  u=np.arange(round(b-a)+1)+a
  print('slopes' if a==660 else 'relative '+str(round(a-z)),np.round(np.polyfit(u,g(u),1)[0][:4],7),'mean field',round(g(u)[:,4].mean(),7))
 print('relative t, differential age, point age, differential rate')
 for o in [-160,-100,-40,0,40,100,160,220]:
  print(o,*np.round(g(z+o)[2:],5))

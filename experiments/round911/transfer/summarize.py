import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
for f in sorted(Path('.').glob('forecast*.npz')):
 d=int(f.name.split('_')[2]);a=np.load(f);t=a['t'];x=a['x'];z=2*d/.712768189823743
 y=1e6*(x[0,:2]-x[1,:2])
 g=CubicSpline(t,y.T)
 print(f.name,'finite clock, integrated field')
 for lo,hi in [(480,720),(600,720),(z+40,z+160)]:
  u=lo+np.arange(round(hi-lo)+1)
  print(round(lo),np.polyfit(u,g(u),1)[0])

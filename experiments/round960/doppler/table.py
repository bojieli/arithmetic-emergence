import numpy as np
from scipy.interpolate import CubicSpline
c=.712768189823743
print('D pair window original det d48 d80 dinf m48 m80 minf sourceAge80atRetardedTime1072 d80clean m80clean dinfclean minfclean')
for line in open('primary.txt').readlines()[1:]:
 d,p,w,r,a,b,e=line.split()
 u=2*int(d)/c+np.arange(40,161) if w=='post' else np.arange(900,1073)
 def read(pre,g):
  def f(k):
   return np.load(f'{pre}{k}{d}_{g}_1.0_0.125.npz')['x']
  try:return f(p)-f('w'+p[1])
  except FileNotFoundError:return np.full((2,1073),np.nan)
 def rate(pre,g):
  if not np.isfinite(read(pre,g)).all():return np.nan
  return np.polyfit(u,1e6*CubicSpline(np.arange(1073),read(pre,g)[0])(u),1)[0]
 print(d,p,w,r,b,*['%.4f'%y for y in [*[rate(prefix,g) for prefix in ['','mono'] for g in [48,80,2000]],read('mono',80)[1,int(1072-int(d)/c)],*[rate(prefix,g) for g in [80,2000] for prefix in ['cd','cm']]]])

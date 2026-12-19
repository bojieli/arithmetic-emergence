from pathlib import Path
import numpy as np
from init import c
Q=.8879636367810232
for law,h in [('tour','.08'),('tour','.04'),('uniform','.04')]:
 times=[]
 for D in (200,240):
  p=Path(f'{law}_pair{D}_{h}_440_2.txt')
  if not p.exists():continue
  a=np.loadtxt(p)
  assert a.shape==(441,6) and np.isfinite(a).all() and np.all(a[:,0]==np.arange(441))
  assert abs(a[0,2])+abs(a[0,4])<1.e-14
  x=-a[:,2]*D/(c*Q);late=x[390:].mean()
  hit=np.where(np.all(np.lib.stride_tricks.sliding_window_view(x,3)>.1,axis=1))[0]
  times.append(hit[0] if hit.size else np.nan)
  print(law,h,D,'arrival',times[-1],'late',late,'pass',abs(late-1)<.1,'max nonuniform',a[:,4].max())
  ref=Path('../../round759/zero' if law=='tour' else '../../round758/bare')/f'{law}_{D}_{h}.csv'
  if ref.exists():
   y=np.loadtxt(ref,delimiter=',')[:,2]
   print('late pair minus empty',np.mean(y[390:])-late,'RMS difference',np.sqrt(np.mean((y-x)**2)))
 if len(times)==2:print('delay',times[1]-times[0],'pass',abs(times[1]-times[0]-40/c)<7)

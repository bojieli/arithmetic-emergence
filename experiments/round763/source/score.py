from pathlib import Path
import numpy as np
from init import c
Q=.8879636367810232
for law,h,D in [('tour','.08',200),('tour','.08',240),('uniform','.04',200)]:
 vals={}
 for factor in ('1','.25','.5','1.25'):
  path=Path(('../../round762/emission/' if factor=='1' else factor+'_')+f'{law}_pair{D}_{h}_440_2.txt')
  if not path.exists():continue
  a=np.loadtxt(path)
  assert a.shape==(441,6) and np.isfinite(a).all() and np.all(a[:,0]==np.arange(441))
  u=-a[:,2]*D/(c*Q)
  late=u[390:].mean()
  vals[factor]=late/float(factor)**2
  hit=np.where(np.all(np.lib.stride_tricks.sliding_window_view(u,3)>.1*late,axis=1))[0]
  print(law,h,D,factor,'signal',late,'per squared factor',vals[factor],'arrival',hit[0] if len(hit) else None,'center std final/initial',a[-1,3]/a[0,3])
 if len(vals)==4:
  errors=np.array(list(vals.values()))/vals['1']-1
  print('fractional errors',errors,'pass',max(abs(errors))<.15)

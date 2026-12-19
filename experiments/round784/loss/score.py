from pathlib import Path
import numpy as np
for dt in ('.05','.025'):
 for f in (Path('../../round657/leak/weak_0_'+dt+'.txt'),Path('zero_'+dt+'.txt')):
  if not f.exists() or not f.stat().st_size:continue
  x=np.loadtxt(f,ndmin=2)
  assert x.shape[1]==11 and np.all(np.isfinite(x)) and np.all(x[:,0]==np.arange(len(x))*5000)
  if len(x)<25:print(f,x[-1,0],'awaiting reference');continue
  e=x[:,6]/np.median(x[6:25,6]);sm=np.convolve(e,np.ones(20)/20,'valid')
  print(f,x[-1,0],e[-20:].mean(),*[next(iter(x[19:,0][sm<th]),None) for th in (.99,.90)])

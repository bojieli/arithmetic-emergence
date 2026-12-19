import numpy as np
from pathlib import Path
def get(f,h):
 a=np.fromfile(f'{f}_{h}.bin').reshape(4001,24,40)
 assert np.isfinite(a).all()
 return a
for f in [0,1]:
 prev=None
 for h in ['.05','.025','.0125','.00625']:
  a=get(f,h);b=get(2,h)
  assert np.array_equal(a[0],b[0])
  scale=np.sqrt(np.mean(b[0]**2,axis=1))
  x=((a-b)**2).mean(2)
  r=np.sqrt(x.mean(0))/scale
  p=np.sqrt(x.max(0))/scale
  t=np.sqrt(x[:501].mean(0))/scale
  signal=np.sqrt(x.mean(0)/np.mean(b*b,axis=(0,2)))
  print(f,h,'max normalized early / whole / peak / relative signal',np.array([t,r,p,signal]).reshape(4,2,12).max(2).T)
  if prev is not None:print('nondecreasing',np.flatnonzero(r>=prev))
  prev=r
  if h=='.00625':print('case early whole peak rel',np.column_stack([np.arange(24),t,r,p,signal]))

import numpy as np
from pathlib import Path
for tag in ['mixed','pure']:
 for m in ['.40','.48']:
  f=Path(tag)/f'balanced_{m}_.02_0_240.txt'
  if not f.exists():continue
  print(tag)
  ref=Path('../../round845/speed')/f
  err=abs(np.loadtxt(f)-np.loadtxt(ref)).max()
  def data(k):
   return np.array([line.split()[1:] for line in open(f.with_suffix('.log')) if line.startswith(k)],float)
  a,b=data('energy'),data('moment')
  assert a.shape==(5,13) and b.shape==(5,5) and np.array_equal(a[:,0],np.arange(5)*60) and np.array_equal(b[:,0],a[:,0])
  E=a[:,1:].reshape(5,3,4).sum(2)
  assert np.isfinite(E).all() and np.all(E[:,0]>=E[:,2]) and np.all(E[:,2]>=E[:,1])
  drift=max(abs(E[:,0]/E[0,0]-1))
  print(m,'axis max',err,'drift',drift,'valid',err<1e-7 and drift<.005)
  print('t global R40 R65 ratios, projected global R40, outside R65 fraction')
  print(np.c_[a[:,0],E/E[0],b[:,2:4]/b[0,2:4],1-E[:,2]/E[:,0]])
  print('60 to 240 energy ratios',E[-1]/E[1])

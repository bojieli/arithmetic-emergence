import numpy as np,sys
sys.path.insert(0,'../../round928/matrix')
from score import rates,predict,age
import os
from pathlib import Path
cwd=Path.cwd()
os.chdir('../../round928/matrix')
for d in [240,300]:
 for s in ['m','p']:
  y=[]
  for q in 'mp':
   pair=q+s
   old=predict(pair,d,1)[1]
   z=np.load(cwd/f'{pair}pilot1.0_0.02.npz')['R'][:,[240,300].index(d),1]
   new=rates(1e6*(z[1]-z[0]),d)[1]
   meas=rates(1e6*(age(pair,d,1)-age('w'+s,d,1)),d)[1]
   y.append(np.array([old[1],new])-meas-old[2])
  print(d,s,'post PM after dipole, old new',y[1]-y[0])

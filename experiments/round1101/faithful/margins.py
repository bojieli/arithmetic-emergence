from pathlib import Path
import numpy as np
from itertools import product
ref=.009208151015845567**2*np.exp(-1/49)
for folder in ['.','half']:
 for i,j in product([1,-1],repeat=2):
  p=Path(folder)/f'{i}_{j}_2.txt'
  if p.read_bytes().count(b'\n')<401:continue
  z=np.loadtxt(p)[-101:]
  a,s,r=z[:,1]/ref,z[:,2]/ref,z[:,7]/ref
  parity=i*j*(abs(a)-s/2)
  d=np.minimum.reduce([s-.1,j*r-.1,parity/1.5])
  e=d/(np.sqrt(s+d)+np.sqrt(s))
  print(folder,i,j,'min parity signed, min order25 signed, min Q, min epsilon, absolute epsilon',min(parity),min(j*r),min(s),min(e),min(e)*np.sqrt(ref))

import sys,numpy as np
sys.path.insert(0,'../../round718/mixing')
from cell import *
import struct
header=open('../../round721/tour/0_0.bin','rb').read(3504)
for j in range(8):
 rng=np.random.default_rng(72200+j)
 path,_=seq(rng.choice(list(steps),20000))
 lookup=indices(G)
 with open(f'{j}.bin','wb') as f:
  f.write(header)
  b.tofile(f);lookup.astype('i').tofile(f)
  np.array([I[p] for p in path],dtype='i').tofile(f)
 for n in (2500,5000,10000,20000):
  w=np.bincount([I[p] for p in path[:n]],minlength=125)/n
  c=(w@(1/b[lookup]))**-.5
  print(j,n,np.std(c),np.max(abs(c-.712768189823743)))

import sys,numpy as np
sys.path.insert(0,'../../round718/mixing')
from cell import *
left=indices(steps.values())
with open('init.bin','wb') as f:
 f.write(open('../../round721/tour/0_0.bin','rb').read(3504)[4:])
 b[indices(G)].tofile(f)
for seed in (7300,7301):
 for n in (64,128,192):
  rng=np.random.default_rng(seed)
  p=np.zeros((3,n,n,n),dtype=np.uint8)
  for i in range(3):
   q=p[i].swapaxes(2,2-i)
   q[:,:,0]=rng.integers(125,size=(n,n))
   for t in range(1,n):
    q[:,:,t]=left[rng.integers(4,size=(n,n)),q[:,:,t-1]]
  p.tofile(f'{seed}_{n}.map')

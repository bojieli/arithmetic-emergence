import sys,numpy as np
sys.path.insert(0,'../../round718/mixing')
from cell import *
left=indices(steps.values())
for k in (1,2):
 with open(f"init{k}.bin","wb") as f:
  raw=open(f"../../round729/matched/0_{k}.bin","rb").read()
  f.write(raw[4:2504]);(np.frombuffer(raw[2504:3504])*1e-5).tofile(f);b[indices(G)].tofile(f)
for seed in (7330,7331,7332):
 for n in (64,128,192):
  rng=np.random.default_rng([seed,n])
  p=np.zeros((3,n,n,n),dtype=np.uint8)
  for i in range(3):
   q=p[i].swapaxes(2,2-i)
   q[:,:,0]=rng.integers(125,size=(n,n))
   for t in range(1,n):
    q[:,:,t]=left[rng.integers(4,size=(n,n)),q[:,:,t-1]]
  p.tofile(f'{seed}_{n}.map')

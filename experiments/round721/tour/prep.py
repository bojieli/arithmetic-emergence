import sys
sys.path.insert(0,'../../round718/mixing')
from cell import *
sys.path.insert(0,'../../round649/formation')
import run
assert np.allclose(M,run.M)
for seed in [0,1,2]:
 rng=np.random.default_rng(721+int(seed==1))
 Y=(run.coeff@run.A).real
 v=1+Y+rng.normal(size=N)
 v*= (.03 if seed==2 else .01)/np.sqrt(np.mean(v*v))
 stiff=b if seed!=1 else rng.permutation(b)
 for i,p in enumerate([H,indices(seq('XY'*5)[0]),np.zeros((1,125),int)]):
  d=stiff[p] if i!=2 else np.full((1,125),1/np.mean(1/stiff))
  with open(f'{seed}_{i}.bin','wb') as f:
   np.array([len(d)],np.int32).tofile(f);run.idx.tofile(f);v.tofile(f);d.tofile(f)

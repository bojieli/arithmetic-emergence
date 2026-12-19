from finish import setup
import numpy as np,mixed
import sys
h=float(sys.argv[1])
src=np.load(f'../r486/rawm0.394591845_{h}_500.0_4_0.npz')
r=src['r'];X=src['A']
for w in [.395,.3955,.396,.397]:
    X=mixed.solve(X,r,w,h,4)
    assert X is not None
    name=f'cross{w}_{h}.npz'
    np.savez_compressed(name,r=r,w=w,A=X)
    setup(name,-1)

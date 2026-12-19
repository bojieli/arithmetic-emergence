import numpy as np,sys
sys.path.insert(0,'../../round718/mixing')
from cell import M
U=np.linalg.eigh(M)[1]
ev=np.linalg.eigvalsh(M)
sel=U[:,np.isclose(ev,.172745751406263)]
assert sel.shape==(125,14)
r=np.random.default_rng(1090).normal(size=(2,125))
r=(r@sel)@sel.T
r/=np.linalg.norm(r,axis=1)[:,None];r[1]*=.41562694
r.tofile('p1090.bin')

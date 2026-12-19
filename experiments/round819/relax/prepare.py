import sys,numpy as np
sys.path.insert(0,'../../round718/mixing')
import cell as c
P=c.indices(c.G)
idx=c.indices(c.steps.values())
assert np.all(idx[:,0]==np.array([c.I[x] for x in c.steps.values()]))
def bridge(L,seed):
    rng=np.random.default_rng(seed)
    while True:
        q=0
        w=rng.integers(4,size=L,dtype=np.int32)
        for s in w:q=idx[s,q]
        if q==0:return np.r_[np.int32(rng.integers(125)),w]
with open('init.bin','wb') as f:
    P.astype('i').tofile(f);idx.astype('i').tofile(f)
    (1/c.b[P]).tofile(f)
    for L,n in [(125,128),(500,32)]:
        for i in range(n):bridge(L,81900000+100*L+i).astype('i').tofile(f)

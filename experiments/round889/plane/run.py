import sys,ctypes as ct
sys.path.insert(0,'../../round815/disorder')
from ensemble import *
lib=ct.CDLL('./solver.dylib')
buf=np.ctypeslib.ndpointer(dtype='float64',flags='C_CONTIGUOUS')
lib.solve.argtypes=[ct.c_int,buf,buf,ct.c_double]
def draw(n,seed,loop):
    rng=np.random.default_rng([889,n,seed])
    p=rng.integers(N,size=2*n)
    x=p;q=[np.eye(N)[:,p]]
    if loop:
        for j in range(n):q.append(P@q[-1])
    rows=[]
    for j in range(n):
        rows.append(x)
        y=idx[:,x]
        w=q[n-j-1][y,np.arange(2*n)] if loop else np.ones_like(y,float)
        t=w.cumsum(0)
        x=y[(t<t[-1]*rng.random(2*n)).sum(0),np.arange(2*n)]
    if loop:assert np.array_equal(x,p)
    a=np.stack([np.array(rows)[:,:n].T,np.array(rows)[:,n:]])
    for i,r in enumerate(a):
        test=(idx[:,r]==np.roll(r,-1,axis=1-i)).any(axis=0)
        assert np.all(test if loop else np.moveaxis(test,1-i,-1)[...,:-1])
    return a
def tensor(a):
    z=np.empty((N,14))
    for g in range(N):
        count=lib.solve(a.shape[1],np.ascontiguousarray(T[a,g]),z[g],1e-8)
        assert count<2000
    assert z[:,6:9].max()<1e-7 and z[:,9:11].max()<1e-8
    assert abs(z[:,11:14].sum(1)-z[:,[0,2]].mean(1)).max()<1e-11
    return z
if __name__=='__main__':
 for n,m in [(16,32),(32,24),(64,12),(128,6)]:
    for loop in [False,True] if n>=32 else [False]:
        l=[]
        for seed in range(m):
            l.append(tensor(draw(n,seed,loop)))
            print(n,loop,seed,l[-1][:,[0,2]].mean()**.5,flush=True)
        np.save(f'data{n}_{int(loop)}.npy',np.array(l))

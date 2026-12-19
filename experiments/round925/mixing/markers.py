from grow import *
from collections import Counter
import ctypes as ct
steps=(P>0).astype(np.int64)
Z=[np.eye(N,dtype=np.int64)]
for j in range(6):Z.append(steps@Z[-1])
# unique endpoint-equivariant bridge. resolve inverse orientation using min group index delta, for delta=1 need palindrome or extra bit.
invs=np.argmin(moves,axis=1)
def buildpaths(n):
    lut=[]
    reach=np.ones((n+1,N),bool)
    reach[:7]=np.stack([k[:,0]>0 for k in Z])
    for k in range(7,n+1):reach[k]=np.any(reach[k-1][idx],axis=0)
    for j in range(n+1):
        if j<6:lut.append(None);continue
        u=np.arange(N);path=[u]
        for t in reversed(range(j)):
            w=idx[:,u]
            u=w[np.argmax(reach[t][w],axis=0),np.arange(N)]
            path.append(u)
        assert max(u)==0
        lut.append(np.stack(path[::-1]).T)
    return lut
def place(n,seed):
    rng=np.random.default_rng([9255,n,seed]);L=buildpaths(n)
    z=np.empty((3,n,n,n),dtype=np.uint8)
    m=0;counts=Counter();miss=0
    for i in range(3):
        # Strict radius-five minima give reversible marker positions.
        y=z[i].swapaxes(2,2-i)
        r=rng.integers(256,size=(n,n,n))
        w=np.ones_like(r,dtype=bool)
        for k in range(1,6):w &= (r<np.roll(r,k,axis=-1))&(r<np.roll(r,-k,axis=-1))
        for ix,row in enumerate(w.reshape(-1,n)):
            p=np.flatnonzero(row)
            miss+=len(p)==0
            if len(p)==0:p=np.array([rng.integers(n)])
            a=rng.integers(N,size=len(p))
            for j,start in enumerate(p):
                length=(p[(j+1)%len(p)]-start)%n or n
                u=a[j];v=a[(j+1)%len(p)]
                delta=moves[v,invs[u]]
                flip=delta>invs[delta] or (not delta and rng.integers(2))
                path=moves[L[length][invs[delta] if flip else delta],v if flip else u]
                if flip:path=path[::-1]
                assert path[0]==u and path[-1]==v
                y[ix//n,ix%n,(np.arange(length)+start)%n]=path[:-1]
                m+=1;counts[length]+=1
        assert np.all((idx[:,y]==np.roll(y,-1,2)).any(0))
    return z,m,miss,counts
if __name__=='__main__':
 lib=ct.CDLL('./solver.dylib')
 buf=np.ctypeslib.ndpointer(dtype='float64',flags='C_CONTIGUOUS')
 lib.solve.argtypes=[ct.c_int,buf,buf,ct.c_double]
 print('n seed markers empty longest Kmean gap first second')
 for n,nseed in [(12,12),(24,12),(48,6)]:
    for seed in range(nseed):
        a,m,miss,counts=place(n,seed)
        v=[]
        for g in [0,34,84]:
            b=np.zeros(11)
            assert lib.solve(n,np.ascontiguousarray(T[a,g]),b,1e-8)>0
            v.append(b[:9].reshape(3,3))
        k=np.array(v)
        s=np.sqrt(np.mean(np.trace(k,axis1=1,axis2=2))/3)
        print(n,seed,m,miss,max(counts),s,np.mean(np.ptp(np.sqrt(np.linalg.eigvalsh(k)),axis=1)),np.trace(k[1])/3,np.trace(k[2])/3,flush=True)

import sys
sys.path.insert(0,'../../round815/disorder')
from ensemble import *
def grow(a,mode='positive'):
    n=a.shape[1]
    out=np.empty((3,3*n,3*n,3*n),dtype=np.uint8)
    for i,u in enumerate(a):
        # fine vertex coordinate 3j+d−1 for d∈{-1,0,1}; fine edge along i at 3j−1+s
        x=out[i].swapaxes(2,2-i);z=u.swapaxes(2,2-i)
        for dy in range(3):
            for dz in range(3):
                transverse=(dy!=1)+(dz!=1)
                s=[0,2,0][transverse] if mode=='positive' else 0
                v=x[dz::3,dy::3,:]
                v[:,:,0::3]=z
                v[:,:,1::3]=idx[s,z]
                v[:,:,2::3]=z
        # shift emitted index 3j+d+1 to 3j+d−1 transversely and 3j+s to 3j+s−1 longitudinally
        x[:]=np.roll(x,(-2,-2,-1),(0,1,2))
    return out
def build(k,mode='positive'):
    p=np.array([np.array([0,idx[0,0]],np.uint8)[x] for x in np.indices((2,2,2))[::-1]])
    for i in range(k):p=grow(p,mode)
    return p
def audit(p):
    n=p.shape[1]
    for i,a in enumerate(p):
        assert np.all(np.any(idx[:,a]==np.roll(a,-1,2-i),axis=0))
        for j in range(3):
            assert np.array_equal(a,np.take(a,((i!=j)-np.arange(n))%n,axis=2-j))
            assert np.array_equal(a,p[j].swapaxes(2-i,2-j))
if __name__=='__main__':
 for k in range(5):
    p=build(k);audit(p)
    print(k,p.shape,len(np.unique(p)),np.max(abs(np.bincount(p[0].ravel(),minlength=N)/p[0].size-1/N)))

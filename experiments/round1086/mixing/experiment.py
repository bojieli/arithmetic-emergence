import sys
sys.path.insert(0,'../../round889/plane')
from certify import *
import csv
def local():
    g=np.random.default_rng(1086)
    u=g.integers(0,2,size=(2,4,900),dtype='uint8')
    a=u.copy()
    for t in range(512):
        if t in (0,1,16,256,511):
            assert np.array_equal(a[:,:,:300],np.bitwise_xor.reduce([u[:,:,j:j+300]for j in range(t+1)if j&t==j]))
        a=a[:,:,:-1]^a[:,:,1:]
def geometry(n):
    s=np.arange(-128,2*n-1)[:,None]
    k=np.arange(n)[None,:]
    x=np.stack([s-k,np.broadcast_to(k+n,(len(s),n))])
    y=np.stack([np.broadcast_to(k,(len(s),n)),s-k-n])
    valid=(s-k<n)
    return x,y,valid
def cases(n,seed):
    K=1<<(128+2*n-1).bit_length()
    x,y,valid=geometry(n)
    assert np.unique(np.stack([x%K,y],axis=-1)[:,valid].reshape(-1,2),axis=0).shape[0]==2*valid.sum()
    rng=np.random.default_rng([1086,n,seed])
    p=(.02+.02*(y%2),.07+.04*(x%2))
    a=np.zeros_like(x,dtype='uint8')
    for j in range(512):
        for t in range(2):
            a^=(rng.random(x.shape)<p[t]).astype('uint8')<<(1-t)
        if j in [0,1,511]:yield {0:'initial',1:'dyadic',511:'mixed'}[j],a.copy()
    yield 'unbiased',rng.integers(4,size=x.shape)
    d=np.zeros((x.shape[1],),dtype='uint8')
    for t,p in enumerate([.02,.07]):
        d^=np.bitwise_xor.reduce((rng.random((512,len(d)))<p).astype('uint8'),axis=0)<<(1-t)
    yield 'diagonal',np.broadcast_to(d[None,:,None],x.shape)
def runarm(n,kind,a):
    x,y,mask=geometry(n)
    z=np.zeros((2,n,n),int); states=np.zeros((2,n),int)
    for t in range(a.shape[1]):
        r=x[0,t]
        k=np.where((r>=0)&(r<n))[0]
        z[0,k,r[k]]=states[0,k]
        z[1,r[k],k]=states[1,k]
        states=idx[a[:,t],states]
    for i,r in enumerate(z):
        assert np.all(np.moveaxis((idx[:,r]==np.roll(r,-1,axis=1-i)).any(axis=0),1-i,-1)[...,:-1])
    if kind=='diagonal':assert np.array_equal(z[0],z[1]) and np.array_equal(z[0][1:,:-1],z[0][:-1,1:])
    tv=np.abs(np.bincount(a[:,mask].ravel(),minlength=4)/(2*mask.sum())-.25).sum()/2
    agree=np.mean(a[:,:,:-1][:,mask[:,1:] & mask[:,:-1]]==a[:,:,1:][:,mask[:,1:] & mask[:,:-1]])
    t=tensor(z)
    s=score(t,n)
    r,lo,hi=enclosure(t,n)
    return [tv,agree,s[0],s[7],s[8],s[5],r,lo,hi,s[-1]]
if __name__=='__main__':
    local()
    with open('scores.csv','w')as f:
        w=csv.writer(f)
        w.writerow('n seed arm stepTV agreement speed neutralGap medianLabel worstBranch Kerror lower upper residual'.split())
        for n,m in [(16,8),(32,6),(64,4)]:
            for seed in range(m):
                for kind,a in cases(n,seed):
                    s=runarm(n,kind,a)
                    w.writerow([n,seed,kind,*s])
                f.flush()
                print(n,seed,flush=True)

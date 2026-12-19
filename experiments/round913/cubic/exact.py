from fractions import Fraction as F
from math import lcm
from polynomial import calc
import numpy as np
A=sum(F(i*i,400) for i in [9,13,18,22,29])/5
H=5/sum(F(400,i*i) for i in [9,13,18,22,29])
scale=10**11
def difference(a,j):
    u=np.moveaxis(a,j,0)
    b=np.zeros_like(u)
    for k in range(len(u)-2,-1,-1):
        b[k]=2*(2*k+1)*u[k+1]
        if k+3<len(u):b[k]+=((2*k+1)*b[k+2])//(2*k+5)
    assert all(type(t) is int for t in b.ravel())
    for r in [0,1]:
        cum=np.cumsum(u[-1-r::-2],axis=0)
        for i,k in enumerate(range(len(u)-2-r,-1,-2)):
            assert np.all(b[k]==2*(2*k+1)*cum[i])
    return np.moveaxis(b,0,j)
def integral(a,j,L):
    # for shifted Legendre P_k, primitive with zero constant coefficient
    u=np.moveaxis(a,j,0)
    assert not np.any(u[-1])
    b=np.zeros_like(u)
    for k in range(len(u)-1):
        q=u[k]*(L//(2*k+1))
        b[k+1]+=q
        if k>1:b[k-1]-=q
        if k==1 and j>0:b[k-1]-=q
    return np.moveaxis(b,0,j)
def work(n,dual):
    # convert normalized Legendre results to ordinary basis. Use exact integral and derivatives after rounding.
    a=calc(n,dual,return_fields=True)
    size=n+2
    idx=2*np.arange(size)+1
    W=np.einsum('i,j,k->ijk',idx,idx,idx)
    L=lcm(*list(map(int,idx)))
    def quant(x):
        y=np.zeros_like(W,float)
        y[tuple(map(slice,x.shape))]=x
        return np.rint(y*np.sqrt(W)*scale).astype(np.int64).astype(object)
    if dual:
        p=difference(quant(a[1]),1);q=difference(quant(a[2]),2)
        p[:,0,:]=0;q[:,:,0]=0
        J=[integral(-p-q,0,L),integral(p,1,L),integral(q,2,L)]
        J[0][0]+=quant(a[0])[0]*(2*L)
        assert not np.any(sum(difference(v,j)for j,v in enumerate(J)))
        for j in [1,2]:
            for s in [0,1]:assert not np.any(np.moveaxis(J[j],j,0)[s::2].sum(axis=0))
    else:
        p=quant(a[0]);p[0]=0
        u=integral(p,0,L)
        # constant coefficient to make potential vanish at x=0,1
        u[0]=-u[2::2].sum(0)
        assert not np.any(u[1::2].sum(0))
        J=[difference(u,j)for j in range(3)]
        J[0][0,0,0]+=2*L*scale
    a,b=(1/A,1/H) if dual else (A,H)
    def norm2(v):
        return F(sum(int(x)**2*(L**3//int(w)) for x,w in zip(v.ravel(),W.ravel())),L**3*(2*L*scale)**2)
    val=a*sum(norm2(v)for v in J)+(b-a)/3*norm2(sum(J))
    return F(J[0][0,0,0],L*scale)-val if dual else val
for n in [3,8,16,32,48,64]:
    lo=work(n,True);hi=work(n,False)
    assert lo<hi and lo**3>H*A*A
    print(n,float(lo),float(hi),np.sqrt(float(lo)),np.sqrt(float(hi)),flush=True)
print(lo,hi)
assert F(8784655059,10**10)**2<lo and hi<F(8784655286,10**10)**2

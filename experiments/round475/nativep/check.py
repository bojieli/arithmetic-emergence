import sys
from balance import *
rng=np.random.default_rng(475)
for N in [2,3,4,6]:
    X=rng.normal(size=(3,p,2*N))
    t=2*np.pi*np.arange(64)/64
    th=t[:,None]+4*np.pi*np.arange(p)/p
    U=coeff(N)
    Z=sum((X@U[j])[:,:,None,None]*np.exp(1j*j*th) for j in range(-N,N+1))
    assert abs(Z.imag).max()<1e-10
    Y=Z.real**2
    Mx=4*Y-np.roll(Y,1,axis=1)-np.roll(Y,-1,axis=1)
    for i in range(p):Mx[:,i]-=np.roll(Y[:,i],i,axis=-1)+np.roll(Y[:,i],-i,axis=-1)
    force=Z.real*Mx/(16*m*m)
    f,F,H=kernel(X,N,True)
    err=max(abs((force*np.exp(-1j*i*th)).mean(axis=(-1,-2))-F[i]).max() for i in range(3*N+1))
    v=rng.normal(size=X.shape)
    flat=lambda y:y.swapaxes(1,2).reshape(len(y),-1)
    eps=1e-5
    D=flat(kernel(X+eps*v,N)[0]-kernel(X-eps*v,N)[0])/(2*eps)
    jac=np.max(abs(D-np.einsum('rij,rj->ri',H,flat(v))))/np.max(abs(D))
    print(p,N,err,jac)
    assert err<1e-9 and jac<1e-8

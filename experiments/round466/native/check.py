from balance import *
def grad(X):
    x=np.arange(5)
    G=X*X
    D=4*G-np.roll(G,1,1)-np.roll(G,-1,1)-np.stack([np.roll(G[:,j],j,axis=1)+np.roll(G[:,j],-j,axis=1) for j in x],axis=1)
    return X*D/16
rng=np.random.default_rng(5)
for N in range(2,6):
    X=rng.normal(size=(1,5,2*N))
    v=rng.normal(size=X.shape)
    f,F,H=kernel(X,N,True)
    U=coeff(N); A=X@U.T
    theta=np.arange(48)[:,None]*2*np.pi/48
    z=4*np.pi*np.arange(5)/5
    phi=theta+z
    x=A[:,:,0,None].real+sum(2*(A[:,:,j,None]*np.exp(1j*j*phi[:,None,:])).real for j in range(1,N+1))
    D=grad(x)
    err=max(np.max(abs((D*np.exp(-1j*j*phi[:,None,:])).mean(axis=(0,2))-F[j])) for j in F)
    df=kernel(X+1e-5*v,N)[0]-kernel(X-1e-5*v,N)[0]
    jac=abs(flatten(df)/2e-5-H[0]@flatten(v)).max()
    print(N,err,jac)
    assert err<1e-11 and jac<1e-7

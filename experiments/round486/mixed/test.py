from mixed import *
def realforce(A):
    R=np.zeros_like(A)
    for d in [-1,1]:
        R+=np.roll(A*A,d,1)
        for i in range(5):R[:,i]+=np.roll(A[:,i]**2,(d,d*i),axis=(1,2))
    return A*(4*A*A-R)/16
rng=np.random.default_rng(72)
for N in (2,3,4):
    X=rng.normal(size=(1,2*N+1,n))
    DX=rng.normal(size=X.shape)
    v=unpack(X)
    f,F,H=kernel(X,True)
    q=2*np.pi*(2*np.arange(5)/5-np.arange(48)[:,None]/48)
    A=sum(v[j][:,lookup].reshape(1,5,5,1)*np.exp(1j*j*q[:,None,None,:]) for j in v).real
    D=realforce(A)
    err=max(abs((D*np.exp(-1j*j*q[:,None,None,:])).mean((0,3)).ravel()-F[j][0,lookup]).max() for j in F)
    J=kernel(X+1e-5*DX)[0]-kernel(X-1e-5*DX)[0]
    e=abs(J.ravel()/2e-5-H[0]@DX.ravel()).max()
    print(N,err,e)
    assert err<1e-11 and e<1e-7

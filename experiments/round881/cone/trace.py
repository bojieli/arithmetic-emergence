from finite import *
def scalar(b,t):
    L=len(b)
    def D(x):return np.roll(x,-1,0)-x
    def DT(x):return np.roll(x,1,0)-x
    def apply(x):
        x=x.reshape(b.shape)
        return (DT(b*D(x))+t*(x@M)).ravel()
    l=4*np.sin(np.pi*np.arange(1+L//2)/L)**2
    l[0]=np.inf
    def pre(x):
        y=x.reshape(b.shape)
        return irfft(rfft(y,axis=0)/l[:,None],n=L,axis=0).ravel()
    f=lambda fn:LinearOperator((b.size,b.size),matvec=fn,dtype=float)
    y,err=cg(f(apply),-DT(b).ravel(),M=f(pre),rtol=1e-11,maxiter=300)
    assert not err
    y=y.reshape(b.shape)
    E=np.mean(y*(y@M))
    K=np.mean(b*(1+D(y))**2)+t*E
    return K,E
def check(b,h):
    t=h*h
    assert 4*b.min()*np.sin(np.pi/len(b))**2/t>max(mass)
    k0,E=scalar(b,t)
    A=scalar(b,0)[0]
    alpha=t*E/k0
    delta=1e-4
    fd=(scalar(b,t*(1+delta))[0]-scalar(b,t*(1-delta))[0])/(2*delta*k0)
    print('h neutral A alpha FD err',h,np.sqrt(k0),A,alpha,abs(alpha-fd))
    assert abs(alpha-fd)<1e-9
    print('mu dim min predicted lag alpha, scalar, actual RMS lag, min speed lag, max speed lag')
    for v in Vblocks:
        m=v[:,0]@M@v[:,0]
        H=operator(b,h,m,v)
        z=np.linalg.eigvalsh(H)
        c=scalar(b,(1-2*m)*t)[0]
        assert z.mean()<=c+1e-9 and c<=k0-2*m*t*E+1e-9
        print('%.9f %2i'%(m,len(z)),*['%.10f'%i for i in [1-np.sqrt(1-2*m*alpha),1-np.sqrt(c/k0),1-np.sqrt(z.mean()/k0),1-np.sqrt(z.min()/k0),1-np.sqrt(z.max()/k0)]],flush=True)
for h in [.01,.02]:check(tour,h)

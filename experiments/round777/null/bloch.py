"""Acoustic Bloch branch via scalar Schur complement on mean-zero space."""
from cell import *
from scipy.fft import fft,ifft
w,U=np.linalg.eigh(M)
def bloch(h,k,rho):
    # scaled operator h² H, zero-mean Schur complement
    j=np.arange(L)
    plane=np.exp(1j*k*h)
    def apply(x):
        q=b*(plane*np.roll(x,-1,axis=0)-x)
        return np.conj(plane)*np.roll(q,1,axis=0)-q+(rho*h)**2*graph(x)
    def center(x):return x-x.mean()
    d=4*np.sin(np.pi*j/L+k*h/2)**2
    def pre(z):
        x=fft(z.reshape(L,N),axis=0)
        x[0]=U[:,1:]@((U[:,1:].T@x[0])/(d[0]+(rho*h)**2*w[1:]))
        x[1:]/=d[1:,None]
        return ifft(x,axis=0).ravel()
    op=lambda f:LinearOperator((L*N,L*N),dtype=complex,matvec=f)
    lam=(c*k*h)**2
    source=-center(apply(np.ones_like(b))).ravel()
    for _ in range(4):
        def fun(z):
            x=center(z.reshape(L,N))
            return center(apply(x)-lam*x).ravel()
        dx,err=cg(op(fun),source,M=op(pre),rtol=2e-11,maxiter=400)
        assert not err
        x=1+center(dx.reshape(L,N))
        lam=apply(x).mean().real
    return np.sqrt(lam)/(h*k),np.linalg.norm(apply(x)-lam*x)/np.linalg.norm(lam*x)
print('h k slope cell dispersion ppm alphaFD alphaCell relativeResidual')
for h in [.04,.08]:
    speed,alpha,*_=cell(h)
    for k in [.06,.03,.015,.0075]:
        v,err=bloch(h,k,1)
        e=.001
        fd=(np.log(bloch(h,k,1+e)[0])-np.log(bloch(h,k,1-e)[0]))/(2*e)
        print(h,k,v,speed,1e6*(v/speed-1),fd,alpha,err,flush=True)

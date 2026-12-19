import sys
sys.path.insert(0,'../../round777/null')
from cell import *
from scipy.fft import fft,ifft
w,U=np.linalg.eigh(M)
def wave(h,k,rho):
    plane=np.exp(1j*k*h)
    def apply(x):
        q=b*(plane*np.roll(x,-1,axis=0)-x)
        return np.conj(plane)*np.roll(q,1,axis=0)-q+(rho*h)**2*graph(x)
    def center(x):return x-x.mean()
    d=4*np.sin(np.pi*np.arange(L)/L+k*h/2)**2
    def pre(z):
        x=fft(z.reshape(L,N),axis=0)
        x[0]=U[:,1:]@((U[:,1:].T@x[0])/(d[0]+(rho*h)**2*w[1:]))
        x[1:]/=d[1:,None]
        return ifft(x,axis=0).ravel()
    op=lambda f:LinearOperator((L*N,L*N),dtype=complex,matvec=f)
    lam=(c*k*h)**2
    source=-center(apply(np.ones_like(b))).ravel()
    for _ in range(12):
        def fun(z):
            x=center(z.reshape(L,N))
            return center(apply(x)-lam*x).ravel()
        dx,err=cg(op(fun),source,M=op(pre),rtol=1e-11,maxiter=450)
        assert not err
        x=1+center(dx.reshape(L,N))
        prev=lam
        lam=apply(x).mean().real
        if abs(lam-prev)<1e-11*lam:break
    r=np.linalg.norm(apply(x)-lam*x)/np.linalg.norm(lam*x)
    assert r<1e-6
    y=plane*np.roll(x,-1,axis=0)
    vg=np.vdot(b*(y-x),1j*y).real/np.vdot(x,x).real/np.sqrt(lam)
    return np.sqrt(lam)/h,vg,r
print('h k v_phase v_group alpha_phase alpha_group_at_k alpha_group_at_omega residual fd_check')
for h in [.04,.08]:
 for k in [.015,.06,.12,.2,.26]:
    e=.001;dk=.0001
    w0,g0,r=wave(h,k,1.)
    wp,gp,_=wave(h,k,1+e);wm,gm,_=wave(h,k,1-e)
    a=(wp-wm)/(2*e*w0);b1=(gp-gm)/(2*e*g0)
    wp,gp,_=wave(h,k+dk,1.);wm,gm,_=wave(h,k-dk,1.)
    fd=(wp-wm)/(2*dk)
    assert abs(fd-g0)<1e-6
    print(h,k,w0/k,g0,a,b1,b1-(gp-gm)/(2*dk)*a*w0/g0**2,r,fd-g0,flush=True)

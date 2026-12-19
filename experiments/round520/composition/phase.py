import numpy as np
x,y,z=np.indices((5,5,5)).reshape(3,-1)
def code(i,j,k):return 25*(i%5)+5*(j%5)+(k%5)
t=2*np.pi/5
phase=2*np.pi*np.arange(40)/40
def test(q,kind,dt):
    nbr=np.stack([code(x+1,y,z),code(x-1,y,z),code(x,y+1,z+q*x),code(x,y-1,z-q*x)])
    weight=(1+.7*np.cos(t*x)) if kind=='broken' else 1.
    def g(X):
        u=.5*(X*X-1)
        if kind in ['orig','f4','fstar','broken']:
            F,D=(u,X) if kind in ('orig','broken') else (((X**4-1)/4,X**3) if kind=='f4' else (u+u**3/8,X*(1+3*u*u/8)))
            return D*(4*F-F[...,nbr[0]]-F[...,nbr[1]]-weight*(F[...,nbr[2]]+F[...,nbr[3]])+2*(weight-1)*F)/8
        out=0
        for n in nbr:
            v=u[...,n]
            if kind=='six':out+=X*(u-v)*(3*X**2+X[...,n]**2)/32
            if kind=='eight':out+=X*(u-v)*(1+2*(u-v)**2)/8
        return out
    a=np.arange(1,5)[:,None,None,None];b=np.arange(5)[None,:,None,None]
    X=1+.06*np.cos(t*a*x+phase[:,None])+.2*np.cos(t*(z+b*y))
    P=-dt*g(X)/2
    for _ in range(round(3.2/dt)):
        X+=dt*P
        P-=dt*g(X)
    C=np.fft.fft(X.mean(axis=-1),axis=-1)[:,:,1]/40
    signal=np.min(abs(C))
    errors=np.angle(C[:,1:]/C[:,0,None]*np.exp(1j*t*np.arange(1,5)[:,None]*np.arange(1,5)*pow(q,-1,5)))
    return signal,np.max(abs(errors)),np.sum((abs(errors)<np.pi/5)&(abs(C[:,1:])>1e-12)&(abs(C[:,0,None])>1e-12))
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    def job(z):return (*z,*test(*z))
    with ThreadPoolExecutor(4) as p:
        for row in p.map(job,[(q,kind,dt) for q in [1,2] for kind in ['orig','f4','fstar','six','eight','broken'] for dt in [.04,.02]]):
            print(*row,flush=True)

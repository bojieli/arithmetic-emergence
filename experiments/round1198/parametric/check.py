import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eig
B=.95
mu=(5+np.sqrt(5))/8
r=.5
A=.45
def test(N,mode,rtol):
    h=2*np.pi/N
    v=2*np.sqrt(B)*np.sin(h/2)/h
    a=A*np.cos(np.arange(N)*h)
    s=np.sqrt(mu)*(np.roll(a,-1)-a)/h
    y= np.sqrt((v*v-mu*A*A/4)/B) if mode=='res' else 2*np.sin(.75)/h
    # Transverse strain is zero. Its decoupled edge oscillator is omitted.
    def rhs(t,z):
        u,w,p,m=z.reshape(4,N,-1)
        d=(np.roll(u,-1,axis=0)-u)
        cos=np.cos(v*t)
        b=cos*s[:,None]
        Z=r*w+b*d
        F=B*d+b*Z
        acc=(F-np.roll(F,1,axis=0))/h**2-(B*y*y+mu*(a[:,None]*cos)**2)*u
        return np.stack([p,m,acc,-r*Z/h**2]).ravel()
    T=2*np.pi/v
    X=solve_ivp(rhs,[0,T],np.eye(4*N).ravel(),t_eval=[T],method="DOP853",rtol=rtol,atol=rtol*1e-3)
    assert X.success
    M=X.y[:,-1].reshape(4*N,4*N)
    ev,U=eig(M)
    j=np.argmax(abs(ev))
    u=U[:N,j]
    w,p,m=U[N:,j].reshape(3,N)
    edge=(np.linalg.norm(m)**2+(r/h)**2*np.linalg.norm(w)**2)
    field=(np.linalg.norm(p)**2+B*y*y*np.linalg.norm(u)**2+ B*np.linalg.norm(np.roll(u,-1)-u)**2/h**2)
    print(N,mode,rtol,'kh',2*np.arcsin(y*h/2),'rate',np.log(abs(ev[j]))/T,'mu',ev[j],'u_mean_frac',abs(np.mean(u))**2/np.mean(abs(u)**2),'bare_edge_frac',edge/(edge+field),'recip_error',min(abs(ev*ev[j]-1)),flush=True)
if __name__=="__main__":
    for N in [8,16,32,64]:
        for mode in ['res','gap']:
            for tol in [2e-9,1e-11]:
                test(N,mode,tol)

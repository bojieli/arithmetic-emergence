from moving import *
from scipy.special import eval_legendre

def force(r,t,D,ell,double,order=10,step=2):
    assert double==2 and ell%2==0
    Q=B+A/4
    times=np.arange(0,1101,1)
    sol=solve_ivp(lambda t,y:(y[1],-Q/y[0]**2),(0,1100),[D,0.],rtol=1e-12,atol=1e-13,dense_output=True)
    orbit=CubicSpline(times,sol.sol(times).T)
    grid=times[::step]
    R=r[None,1:]
    T=grid[:,None]
    lo,hi=abs(R-D),R+D
    for _ in range(10):
        lo=abs(R-orbit((T-lo).clip(min=0))[:,:,0])
        hi=R+orbit((T-hi).clip(min=0))[:,:,0]
    mid=np.clip(T,lo,hi)
    out=np.zeros((len(grid),len(r)))
    x,w=np.polynomial.legendre.leggauss(order)
    for left,right in [(lo,mid),(mid,hi)]:
        for xi,wi in zip(x,w):
            s=.5*(left+right+(right-left)*xi)
            d,v=orbit((T-s).clip(min=0)).transpose(2,0,1)
            z=(R**2+d**2-s**2)/(2*R*d)
            out[:,1:]+=wi*.5*(right-left)*eval_legendre(ell,z)*np.sqrt(1-v*v)/d
    out[:,1:]*=-double*A*(2*ell+1)/(2*R)
    err=np.max(np.abs(out[0]-run_static(r,[0],D,ell,double)[0]))
    print('static max field error',err,flush=True)
    assert err<1e-11
    return CubicSpline(grid,out)(t)
if __name__=='__main__':
    for D,ell in [(220,2),(260,2),(220,4),(260,4),(220,6),(260,6)]:
        test(D,2,.05,1200,force,ell,True,2,True,'ret_')
    test(220,2,.05,1200,lambda *args:force(*args,order=14,step=1),2,True,2,True,'retfine_')

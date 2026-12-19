import sys
sys.path.insert(0,'../../round511/tide')
from incident import *
from scipy.special import eval_legendre
from scipy.integrate import cumulative_trapezoid
tw=np.arange(900,1101)
d=(tw-tw.mean())/np.sum((tw-tw.mean())**2)
w=cumulative_trapezoid(np.eye(len(tw)),tw,axis=0,initial=0).T@d
radii=np.array([80,88,96])
def scalar(t,r,D,Q):
    u=np.arange(-1200,2301,.1)
    sol=solve_ivp(lambda t,y:(y[1],-(B+Q)/y[0]**2),(0,1500),[D,0.],rtol=1e-12,atol=1e-13,dense_output=True)
    orbit=CubicSpline(np.arange(1501),sol.sol(np.arange(1501)).T)
    R0=Q/(B+Q)*(D-orbit(u.clip(0,1500))[:,0])
    R=D
    for _ in range(12):
        dd,v=orbit((u-R).clip(0,1500)).T
        R=D+B/(B+Q)*(dd-D)-R0
        v*=B/(B+Q)
    delta=-Q/R*np.sqrt((1-v)/(1+v))+Q/D
    f=CubicSpline(u,cum(delta,u,initial=0))
    val=(f(t[:,None]+r)-f(t[:,None]-r))*.5/np.maximum(r,1)
    return val,orbit(t)[:,0,None],1e6*d@f(tw)
@lru_cache(None)
def case(D,Q,M,h=2,dt=.05,uniform=False,odd=False,dip=False):
    r=h*np.arange(round(1160/h)+2);t=dt*np.arange(round(1100/dt)+1)
    scale=1-Q/D
    g=r*scale
    U=X(g.clip(max=X.x[-1]))*scale
    V=P(g.clip(max=X.x[-1]))*scale**2
    m=g>X.x[-1]
    U[m]=-B/r[m,None,None];V[m]=0
    if odd:
        ell=np.array([0]+list(range(1 if dip else 2,M+(0 if dip else 1))))
        x,wg=np.polynomial.legendre.leggauss(2*ell[-1]+1)
        mat=eval_legendre(ell[None,:],x[:,None])
        mat2=mat*wg[:,None]*(2*ell[None,:]+1)/2
    else:
        ell=np.arange(M)*2
        x,wg=np.polynomial.legendre.leggauss(4*(M-1)+1)
        mat=eval_legendre(ell[None,:],x[:,None])[len(x)//2:]
        wg=wg[len(x)//2:].copy();wg[0]/=2
        mat2=mat*wg[:,None]*(2*ell[None,:]+1)
    assert np.allclose(mat.T@mat2,np.eye(M))
    init=mat.tobytes()+mat2.tobytes()+(np.array([U,V])*r[None,:,None,None]).tobytes()
    wave=np.empty((len(t),len(r),M))
    if uniform:wave.fill(0);pred=0.
    else:
        wave[:,:,0],R,pred=scalar(t,r,D,Q)
        for i in range(1,M):
            wave[:,:,i]=(-Q*(np.minimum(r,R)/np.maximum(r,R))**ell[i]/np.maximum(r,R)) if ell[i]>1 else 0.
    cmd=['./odd' if odd else './gal',str(h),str(dt),str(scale),str(M)]
    buf=init+(ell.astype('i').tobytes() if odd else b'')+wave.tobytes()
    y=np.frombuffer(subprocess.check_output(cmd,input=buf)).reshape(1101,-1)
    z=y[:,13:18]@np.exp(4j*np.pi*np.arange(5)/5)
    if M>1 or uniform:
        zs=y[:,18:].reshape(1101,3,M,5)@np.exp(4j*np.pi*np.arange(5)/5)
        np.savez_compressed(f"pred_{D}_{Q:.6f}_{M}_{h}_{dt}.npz",z=zs,ell=ell,center=z)
    def delta(l):return (y[tw[:,None]-radii+l,(radii+l-76)//2]-y[tw[:,None]-radii-l,(radii-l-76)//2])/(2*l)
    shell=1e6*w@((4*delta(2)-delta(4))/3)
    return shell,np.unwrap(np.angle(z))[tw]@d,pred
def charge(tag):
    name={'b':'0.407','a':'0.394591845','c':'0.38798','d':'0.3894'}[tag]
    f=np.load('../../round488/array/native_'+name+'_4.npz')
    m=slice(480,721)
    return -np.mean(f['r'][m]*(f['X'][m]-1).mean((1,2)))
def predict(D,tag,M=4,h=2,dt=.05,odd=False,dip=False):
    Q=charge(tag)
    rate=case(220,0,1,h,dt,True)[1]
    s0,p0,_=case(D,Q,1,h,dt,True)
    s1,p1,_=case(D,Q,1,h,dt)
    s2,p2,pred=case(D,Q,M,h,dt,False,odd,dip)
    net=1e6*(p2-p0)/rate-pred
    print('tag D h dt M odd dip',tag,D,h,dt,M,odd,dip,'Q',Q,'input',pred,'spherical',1e6*(p1-p0)/rate-pred,'angular',1e6*(p2-p1)/rate,'uncorrected',net,'corrected',net-(s2-s0),flush=True)
if __name__=='__main__':
    for D in [220,260,300]:
        for tag in 'dac':predict(D,tag)

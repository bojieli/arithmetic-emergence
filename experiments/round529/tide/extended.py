from single import *
from scipy.signal import savgol_filter
from scipy.ndimage import map_coordinates,spline_filter1d
from pathlib import Path
def orbit(D,Q):
    sol=solve_ivp(lambda t,y:(y[1],-(B+Q)/y[0]**2),(0,1100),[D,0.],rtol=1e-12,atol=1e-13,dense_output=True)
    x=sol.sol(np.arange(1101)).T
    x[:,0]-=D;x*=B/(B+Q);x[:,0]+=D
    return CubicSpline(np.arange(1101),x)
def force(r,D,Q,M):
    path=orbit(D,Q)
    R=r[None,1:]
    T=np.arange(1101)[:,None]
    lo,hi=abs(R-D),R+D
    for _ in range(10):
        lo=abs(R-path((T-lo).clip(min=0))[:,:,0])
        hi=R+path((T-hi).clip(min=0))[:,:,0]
    mid=np.clip(T,lo,hi)
    out=np.zeros((1101,len(r),M))
    x,wg=np.polynomial.legendre.leggauss(M+2)
    for left,right in [(lo,mid),(mid,hi)]:
        for xi,wi in zip(x,wg):
            s=.5*(left+right+(right-left)*xi)
            d,v=path((T-s).clip(min=0)).transpose(2,0,1)
            z=(R**2+d**2-s**2)/(2*R*d)
            fac=-Q/(2*R)*wi*.5*(right-left)*np.sqrt(1-v*v)/d
            p,y=0,1
            for l in range(M):
                out[:,1:,l]+=fac*(2*l+1)*y
                p,y=y,((2*l+1)*z*y-l*p)/(l+1)
    out[:,:,0]+=Q/D
    return out
def sim(D,Q,M,h=2,dt=.05):
    r=h*np.arange(round(1500/h)+2)
    scale=1-Q/D
    g=r*scale
    U=X(g.clip(max=X.x[-1]))*scale
    V=P(g.clip(max=X.x[-1]))*scale**2
    m=g>X.x[-1]
    U[m]=-B/r[m,None,None];V[m]=0
    ell=np.arange(M)
    x,wg=np.polynomial.legendre.leggauss(2*M-1)
    mat=eval_legendre(ell[None,:],x[:,None])
    mat2=mat*wg[:,None]*(2*ell[None,:]+1)/2
    init=mat.tobytes()+mat2.tobytes()+(np.array([U,V])*r[None,:,None,None]).tobytes()
    wave=force(r,D,Q,M)
    cmd=['./source',str(h),str(dt),str(scale),str(M)]
    buf=init+ell.astype('i').tobytes()+wave.tobytes()
    y=np.frombuffer(subprocess.check_output(cmd,input=buf)).reshape(1101,-1,M,11)[:,:round(160/h)+1]
    return y
def run(D,tag,M=7,h=2,dt=.05,prefix="long"):
    Q=charge(tag)
    y=sim(D,Q,M,h,dt)
    W=y[:,:,:,:5]+1j*y[:,:,:,5:10]
    z=h*np.arange(1-W.shape[1],W.shape[1])
    a=np.concatenate([(W[:,1:]*((-1)**np.arange(M))[:,None]).sum(2)[:,::-1],W.sum(2)],axis=1)
    power=np.sum(abs(a)**2,axis=2)
    def integ(y):return CubicSpline(z,cumulative_trapezoid(y,z,axis=1,initial=0),axis=1)
    def sample(f,x):
        k=np.clip(np.searchsorted(z,x)-1,0,len(z)-2)
        c=f.c[:,k,np.arange(1101)]
        d=x-z[k]
        return c[3]+d*(c[2]+d*(c[1]+d*c[0]))
    xa=integ(power);xb=integ(power*z)
    x=np.zeros(1101)
    def diff(f):return sample(f,x+40)-sample(f,x-40)
    for _ in range(6):x=diff(xb)/diff(xa)
    v=savgol_filter(x,41,3,deriv=1)
    x=savgol_filter(x,41,3)
    val=sample(CubicSpline(z,a[:,:,0],axis=1),x)
    phi=np.unwrap(np.angle(val))
    path=orbit(D,Q)
    R=D
    for _ in range(12):
        R,u=path((tw-R).clip(min=0)).T
        R-=x[tw]
    incoming=-Q/R*np.sqrt((1-u)/(1+u))
    S=spline_filter1d(y[:,:,:,10],axis=1,order=3)
    mu,wg=np.polynomial.legendre.leggauss(48)
    def shell(l):
        a=(radii+l)[None,:,None]
        b=x[tw,None,None]
        rr=np.sqrt(a*a+2*a*b*mu+b*b)
        cc=(b+a*mu)/rr
        tt=tw[:,None,None]-radii[None,:,None]+l
        coord=np.array(np.broadcast_arrays(tt,rr/h))
        ans=0
        for m in range(M):ans+=map_coordinates(S[:,:,m],coord,order=3,prefilter=False)*eval_legendre(m,cc)
        return (ans@(wg*.5))*(radii+l)
    corr=(4*(shell(1)-shell(-1))/2-(shell(2)-shell(-2))/4)/3
    s0,p0,_=case(D,Q,1,h,dt,True)
    rate=case(220,0,1,h,dt,True)[1]
    kin=np.sqrt(1-v[tw]**2)-1
    ext=1e6*w@(incoming+Q/D)
    motion=1e6*w@(kin*(1+incoming))
    raw=1e6*(phi[tw]@d-p0)/rate-ext-motion
    net=raw-1e6*w@(corr*(1+kin[:,None]))+s0
    print('tag D M h dt xT vT',tag,D,M,h,dt,x[-1],v[-1],'ext kin raw',ext,motion,raw,'net',net,flush=True)
    np.savez_compressed(f'{prefix}_{tag}_{D}_{M}_{h}_{dt}.npz',x=x,v=v,phi=phi,net=net,corr=corr,incoming=incoming)
if __name__=='__main__':
    for M in [7,9]:
        for D,tag in [(220,'d'),(300,'d'),(220,'c'),(220,'a')]:
            run(D,tag,M)

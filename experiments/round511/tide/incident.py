import numpy as np
from scipy.integrate import solve_ivp,cumulative_trapezoid as cum
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
import subprocess
from functools import lru_cache
d=np.load('../../round466/native/native_0.407_4.npz')
A,B=1.452589931435234,.9085925719296531
X=CubicSpline(d['r'],d['X']-1)
P=CubicSpline(d['r'],d['P'])
def inc(D,r,t,smooth):
    if D==0:return np.ones((len(t),len(r)))*0,np.zeros_like(t)
    u=np.linspace(-1200,2350,71001)
    sol=solve_ivp(lambda t,y:(y[1],-(B+A/4)/y[0]**2),(0,2300),[D,0.],rtol=1e-12,atol=1e-13,dense_output=True)
    assert sol.success
    R=D
    for _ in range(15):R,v=sol.sol(np.maximum(u-R,0))
    delta=-2*A/R*np.sqrt((1-v)/(1+v))+2*A/D
    if smooth:delta=gaussian_filter1d(delta,20*smooth)
    f=CubicSpline(u,cum(delta,u,initial=0))
    y=(f(t[:,None]+r[None,:])-f(t[:,None]-r[None,:]))*.5/np.where(r>0,r,1)
    return y,f(t,1)
def run(h,dt,D,smooth=0):
    r=h*np.arange(round(1160/h)+2);t=dt*np.arange(round(1100/dt)+1)
    scale=1-2*A/D if D else 1.
    g=r*scale
    U=X(g.clip(max=X.x[-1]))*scale
    V=P(g.clip(max=X.x[-1]))*scale**2
    cut=g>X.x[-1];U[cut]=-B/r[cut,None,None];V[cut]=0
    init=np.array([U,V])*r[None,:,None,None]
    y,delta=inc(D,r,t,smooth)
    def calc(s):
        incoming=y*s+(scale-1)
        out=subprocess.check_output(['./core',str(h),str(dt)],input=init.tobytes()+incoming.tobytes())
        return np.unwrap(np.angle(np.frombuffer(out).reshape(-1,5)@np.exp(4j*np.pi*np.arange(5)/5)))
    T=np.arange(1101)
    slope=lambda x:np.polyfit(T[900:],x[900:],1)[0]
    if D==0:return slope(calc(0))
    s0=rest(h,dt)
    iso=calc(0)
    pred=slope(cum(delta,t,initial=0)[::round(1/dt)])
    ans=[(slope(calc(f)-iso)/s0-pred*f)*1e6 for f in [1,-1]]
    print(h,dt,D,smooth,'input ppm, uniform error, positive, negative, odd, even',pred*1e6,(slope(iso)/s0-scale)*1e6,*ans,(ans[0]-ans[1])/2,sum(ans)/2,flush=True)
@lru_cache(None)
def rest(h,dt):
    return run(h,dt,0)
if __name__=='__main__':
    for h,dt,D,smooth in [(2,.1,220,0),(2,.1,260,0),(2,.05,220,0),(2,.1,220,15),(1,.1,220,0)]:
        run(h,dt,D,smooth)

import numpy as np
from scipy.interpolate import CubicSpline
import ctypes as ct
lib=ct.CDLL('./extend.so')
lib.residual.restype=None
lib.residual.argtypes=[ct.c_int]*3+[ct.c_double]+[ct.c_void_p]*9+[ct.c_int]
S=np.load('../../round537/async/setup.npz')
D=np.ascontiguousarray(S['D'],np.int32);b=S['b'];g=S['g']
def trajectory(kind,dt,factor):
    x,p=S[kind]
    def acc(x):
        y=x[D]
        return -.5*x*(.75*x*x-y[:,:42]**2@b)-factor*(x[:,None]-y[:,42:])@g
    prev=x-dt*p+.5*dt**2*acc(x)
    out=[x]
    for n in range(round(5/dt)):
        prev,x=x,2*x-prev+dt**2*acc(x)
        out.append(x)
    return CubicSpline(np.arange(len(out))*dt,np.array(out).reshape(-1,20,625),axis=0)
def observe(seq,index,step,noise,drift=0):
    rng=np.random.default_rng(5371+index)
    t=np.arange(round(4/step)+1)*step
    offset=rng.uniform(-.25,.25,20)
    skew=rng.normal(0,drift,20)
    times=.5+t[:,None]*(1+skew)+offset
    x=interpolate(seq,times)[0].reshape(len(t),20,625)
    Y=x+rng.normal(size=x.shape)*noise
    return CubicSpline(t,Y),offset-offset[0],skew
def interpolate(s,times):
    dt=s.x[1]
    j=np.clip((times/dt).astype(int),0,len(s.x)-2)
    c3,c2,c1,c0=s.c[:,j,np.arange(20)]
    u=(times-s.x[j])[:,:,None]
    x=((c3*u+c2)*u+c1)*u+c0
    v=(3*c3*u+2*c2)*u+c1
    return np.ascontiguousarray(x),np.ascontiguousarray(v)

def gen(seq,i,sigma,drift):
    rng=np.random.default_rng(5411+i)
    local=np.arange(81)*.05
    off=rng.uniform(-.25,.25,20)
    skew=rng.normal(0,drift,20)
    
    times=.5+local[:,None]*(1+skew)+off
    x=interpolate(seq,times)[0]
    y=x+rng.normal(size=x.shape)*sigma
    target=np.stack([(off-off[0]+2*skew-2*skew[0])/(1+skew),skew/(1+skew)])
    return CubicSpline(local,y),target
def eq(s,o,factor,n=48,delta=0):
    nodes,ww=np.polynomial.legendre.leggauss(n)
    ticks=(np.array([1.25,2,2.75])[:,None]+nodes*h).ravel()
    weights=np.tile(ww*(1-nodes**2)**4,3)
    d2=np.tile(ww*(-8*(1-nodes**2)**3+48*nodes**2*(1-nodes**2)**2)/h**2,3)
    times=ticks[:,None]-o[0]-(ticks[:,None]-2)*o[1]
    if times.min()<0 or times.max()>4:raise ValueError('range')
    x,v=interpolate(s,times)
    def ev(u,gain):
        R=np.zeros(7500);J=np.zeros((7500,20))
        lib.residual(len(ticks),delta,5,gain,*[a.ctypes.data for a in (D,b,g,x,u,weights,d2,R,J)],n)
        return R,J
    R,J=ev(v,factor)
    slope=ev(np.ascontiguousarray((ticks[:,None,None]-2)*v),factor)[1]
    linear=ev(v,factor+1.)[0]-R
    return R,np.column_stack([J[:,1:],slope,linear])
h=.65

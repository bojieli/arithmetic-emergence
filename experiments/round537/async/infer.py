import numpy as np
from scipy.interpolate import CubicSpline
import ctypes as ct
lib=ct.CDLL('./kernel.so')
lib.residual.restype=None
lib.residual.argtypes=[ct.c_int]*3+[ct.c_double]+[ct.c_void_p]*9
S=np.load('setup.npz')
D=np.ascontiguousarray(S['D'],np.int32);b=S['b'];g=S['g']
def trajectory(kind,dt):
    x,p=S[kind]
    def acc(x):
        y=x[D]
        return -.5*x*(.75*x*x-y[:,:42]**2@b)-(x[:,None]-y[:,42:])@g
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
nodes,weight=np.polynomial.legendre.leggauss(16)
h=.65
t=(np.array([1.25,2.,2.75])[:,None]+nodes*h).ravel()
wt=np.tile(weight*(1-nodes**2)**4,3)
dd=np.tile(weight*(-8*(1-nodes**2)**3+48*nodes**2*(1-nodes**2)**2)/h**2,3)
def residual(s,o,delta=0,factor=1.):
    times=t[:,None]-o
    if times.min()<0 or times.max()>4:raise ValueError('range')
    x,v=interpolate(s,times)
    R=np.zeros(7500);J=np.zeros((7500,20))
    lib.residual(len(t),delta,5,factor,*[a.ctypes.data for a in (D,b,g,x,v,wt,dd,R,J)])
    return R,J[:,1:]
def rms(r):return np.mean(r*r)**.5
def fit(s,factor=1.):
    o=np.zeros(20)
    r0=rms(residual(s,o,3,factor)[0])
    for k in range(6):
        R,J=residual(s,o,0,factor)
        step,_,rank,q=np.linalg.lstsq(J,-R,rcond=1e-10)
        o[1:]+=step
        if max(abs(step))<1e-9:break
    return o,r0,rms(residual(s,o,3,factor)[0]),q[0],q[-1],rank

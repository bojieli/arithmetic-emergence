from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.interpolate import CubicSpline
folders={969:'walk',985:'finewalk',990:'offset',997:'weakwalk',998:'arithreturn',1000:'time',1004:'body',1006:'screenreturn',1014:'location',1018:'transfer',1021:'phase',1041:'return'}
long=[998,1006,1018,1041]
def data(n,q,law):
    if law=='rest':
        if n in long:n=998
        if n==997:n=969
    T=960 if n in long else 720
    h='.02' if n in [985,1014] else '.04'
    base=f'../../round{n}/{folders[n]}/{law}_{q}200_{h}_{T}_2'
    f=np.load(base+'.npy')
    Z=f.reshape(T+1,2,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
    d=np.loadtxt(base+'.txt').reshape(T+1,2,3,10)[:,0,:,6]
    return Z,d
def unit(z):return z/np.linalg.norm(z,axis=-1,keepdims=True)
def ray(z):
    u=unit(z)
    ref=u@u[0].conj()
    step=np.sum(u[:-1].conj()*u[1:],axis=1)
    b=np.angle(ref[:-1]*step*ref[1:].conj())
    return b,abs(ref).min(),abs(step).min()
def components(z):
    u=unit(z)
    p=np.unwrap(np.angle(u@u[0].conj()))
    h=np.r_[0,np.cumsum(np.angle((u[:-1].conj()*u[1:]).sum(1)))]
    A,r,s=ray(u)
    test=ray(u*np.exp(1j*np.random.default_rng(1045).uniform(-np.pi,np.pi,(len(u),1))))[0]
    assert abs(A-test).max()<1e-14
    B=np.r_[0,np.cumsum(A)]
    assert abs(h-p-B).max()<1e-9
    assert min(np.diff(p))>0 and min(np.diff(h))>0
    return np.column_stack([h,p,B]),np.r_[r,s,abs(A).max(),abs(h-p-B).max()]
def inv(y,a,t):
    v=CubicSpline(a,t,extrapolate=False)(y)
    if np.isnan(v[-1]):
        v[-1]=t[-1]+(y[-1]-a[-1])*(t[-1]-t[-2])/(a[-1]-a[-2])
    assert np.isfinite(v).all()
    return v
def age(z,ref,t):
    h,p,B=z.T;h0,p0,B0=ref.T
    a=inv(h,h0,t);b=inv(p,p0,t)
    # gauge-invariant triangles summed to each endpoint, subtract reference at matching projected age
    s=CubicSpline(t,B0)
    L=B-s(b)
    rate=CubicSpline(t,h0)(b,1)
    assert np.min(rate)>0
    return np.c_[a-t,b-t,a-b,L/rate,(B-B0)/rate,(B-B0),L]
def stat(X,t,ret,omit=False):
    if ret:return X[(t>=880)&(t<=960-int(omit))].mean(0)*1e6
    sel=(t>=480)&(t<=680)
    return np.polyfit(t[sel],X[sel],1)[0]*1e6
def pair(x):return np.stack([.5*(x[0]-x[1]),.5*(x[0]+x[1])])
def records(n,q):
    return map(np.array,zip(*[data(n,q,s)for s in ['rest','plus','minus']]))
def evaluate(n,q):
    X,d=records(n,q)
    t=np.arange(X.shape[1])
    ret=n in long
    obs=lambda v:stat(v,t,ret)
    print('case',n,q)
    for site in [1,0]:
        C,R=map(np.array,zip(*[components(z) for z in X[:,:,site]]))
        if site:assert abs(C[:,:,0]-d[:,:,1]).max()<1e-8
        out=np.array([age(z,C[0],t) for z in C[1:]])
        print('site',site,'odd/even overlap,launch,difference,matched holonomy/rate,lab holonomy/rate,lab and matched microrad',pair(np.array(list(map(obs,out)))))
        print('min ref,step, max radians triangle,identity error',*R[:,:2].min(0),*R[:,2:].max(0))
        if site:
            print('plus/minus',np.array(list(map(obs,out)))[:,:3])
            if ret:print('without last',pair(np.array([stat(v,t,ret,True)for v in out]))[:,:3])
    print('R28,36,42 overlap',pair(np.array([obs(np.column_stack([inv(y[:,i],d[0,:,i],t)-t for i in range(3)]))for y in d[1:]])))
if __name__=='__main__':
    np.set_printoptions(precision=6,linewidth=190,suppress=True)
    for n in [998,985,990,1021,969,1000,1004,997,1006,1018,1041,1014]:
        for q in ('lmp' if n in [969,985,998,1014] else ('lp' if n in [1006,1018] else 'p')):
            try:evaluate(n,q)
            except FileNotFoundError:print(n,q,'pending')

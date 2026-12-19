from pathlib import Path
import numpy as np
import ast
# reuse R446 basis functions without its top-level experiment
src=Path('../../round446/geometry/experiment.py').read_text().split('np.set_printoptions')[0]
exec(compile(src,'r446','exec'))
eta=np.diag([-1.,1.,1.,1.])
rng=np.random.default_rng(474)
V=family(rng.normal(size=(24,4)))
c=coeff(V,1.)
def ttamp(a,b):
    return 2*np.sum((eta@a@eta)*b)-np.trace(eta@a)*np.trace(eta@b)
def direct(u,a,b,reg=0):
    p=np.array([-u,0,0,1.])
    G=gauge(p)
    K=kernel(p,c)+reg*(G@G.T)
    return -2*(vec(a)@np.linalg.pinv(K,rcond=1e-13)@vec(b))
def stress(u,z):
    a,x,y,t,d,f=z
    return np.array([[a,x,y,u*a],[x,(t+d)/2,f/2,u*x],[y,f/2,(t-d)/2,u*y],[u*a,u*x,u*y,u*u*a]])
def reduced(u,z,w):
    s=1-u*u
    return s*z[0]*w[0]+z[0]*w[3]+w[0]*z[3]-4*z[1:3]@w[1:3]+z[4:]@w[4:]/s
def source(v,m=1.):
    p=m*np.r_[1,v,0]/np.sqrt(1-v@v)
    return np.outer(p,p)
def features(v,w):
    a,b,d=v@v,w@w,v@w
    return np.array([1,a+b,d,a*a+b*b,(a+b)*d,a*b,2*d*d-a*b])
def vel(n):
    theta=rng.uniform(0,2*np.pi,n)
    return np.sqrt(rng.uniform(0,.99,n))[:,None]*np.stack([np.cos(theta),np.sin(theta)],axis=1)
def residual(v,w):
    z=features(v,w)
    return np.array([z@[1,1,0,0,0,1,0],z@[1,1,-4,0,0,1,0],z@[1,1,-4,0,0,1,1],z@[1,1,-4,0,0,0,1]])
x=vel(80);y=vel(80)
F=np.array([features(v,w) for v,w in zip(x,y)])
t=np.array([ttamp(source(v),source(w))/(source(v)[0,0]*source(w)[0,0]) for v,w in zip(x,y)])
fit=np.linalg.lstsq(F,t,rcond=None)
print('basis rank & fit',fit[2],fit[0])
err=[]
for v,w in zip(vel(300),vel(300)):
    a,b=source(v,rng.uniform(.1,3)),source(w,rng.uniform(.1,3))
    err.append(abs(features(v,w)@fit[0]-direct(0,a,b)/(a[0,0]*b[0,0])))
print('heldout max abs normalized error',max(err))
assert max(err)<1e-9
a=vel(32)
for name,Z in [('single speed',.5*a/np.linalg.norm(a,axis=1)[:,None]),('varied',a)]:
    for order in range(4):
        M=np.array([[residual(v,w)[order] for w in Z] for v in Z])
        e=np.linalg.eigvalsh(M)
        print(name,order,'nonzero eigenvalues',e[abs(e)>1e-9])
print('angle, scalar, +current, +quadrupole, full')
for th in [0,45,90,135,180]:
    print(th,residual(np.array([.5,0]),.5*np.array([np.cos(np.deg2rad(th)),np.sin(np.deg2rad(th))])))
print('v, max error over angles')
for v in [.5,.25,.125,.0625]:
    r=np.array([residual(np.array([v,0]),v*np.array([np.cos(th),np.sin(th)])) for th in np.arange(32)*np.pi/16])
    print(v,np.max(abs(r[:,:3]-r[:,3,None]),axis=0))
print('ω/k; relative max errors reduced vs covariant, pinv, gauge-fixed; max conservation error; eigs normalized by pole')
for u in [0,.31,.82,.95,.99,.999,.99999,1.01,1.4]:
    e=[]
    for z,w in zip(rng.normal(size=(60,6)),rng.normal(size=(60,6))):
        a,b=stress(u,z),stress(u,w)
        ref=ttamp(a,b)/(1-u*u)
        e.append([*(abs(val-ref)/max(abs(ref),1.) for val in (reduced(u,z,w),direct(u,a,b),direct(u,a,b,3.))),np.linalg.norm(a@np.r_[-u,0,0,1])])
    M=np.array([[reduced(u,z,w) for w in eye[:6,:6]] for z in eye[:6,:6]])
    E=np.max(e,axis=0)
    print(u,*['%.2g'%v for v in E],np.linalg.eigvalsh((1-u*u)*M))
    if abs(1-u*u)>.05:assert max(E)<1e-9

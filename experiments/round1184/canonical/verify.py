import numpy as np
from scipy.integrate import solve_ivp
import csv

n,m,h,B,T,a=4,5,.4,.95,3,.15
G=np.diff(np.eye(n+2),axis=0)[:,1:-1]/h
bc=np.zeros((n+1,1))
bc[0]=-.5/h
bc[-1]=1.5/h
R=np.roll(np.eye(m),-1,axis=0)
M=(2*np.eye(m)-R-R.T)/8
P=np.eye(m)-np.ones((m,m))/m
rng=np.random.default_rng(1179)
x0=1+np.arange(-1.5,2)[:,None]*h*.5+.015*rng.normal(size=(n,m))
v0=.03*rng.normal(size=(n,m))
theta=np.random.default_rng(1184).uniform(0,2*np.pi,(n+1,m))
def run(case,om=0,tol=2e-10):
    # Scaled Cartesian pairs (u,w)=factor*(q,p).
    factor=1 if case=='plain' else np.sqrt(om)
    radius=1 if case in ('phase','smooth') else a
    def read(u,w):
        if case in ('phase','smooth'):
            offset=2/om if case=='smooth' else 0
            r=np.sqrt(u*u+w*w+offset)
            return a*u/r,a*(w*w+offset)/r**3,-a*u*w/r**3
        return u,1,0
    def rhs(t,y):
        x,v=y[:2*n*m].reshape(2,n,m)
        g=G@x+bc
        C=(.5*g*g)@P
        more=[]
        if om:
            u,w=y[2*n*m:].reshape(2,n+1,m)
            z,zu,zw=read(u,w)
            k=B+z@P
            more=[om*w+factor**2*C*zw,-om*u-factor**2*C*zu]
        else:
            k=B-(case=='soft')*C
        return np.vstack([v,-.5*x*((x*x)@M)-G.T@(k*g),*more]).ravel()
    state=[x0,v0]
    if om:
        state.extend([radius*np.cos(theta),-radius*np.sin(theta)])
    r=solve_ivp(rhs,(0,T),np.vstack(state).ravel(),method='DOP853',rtol=tol,
                atol=tol*.02,t_eval=np.linspace(0,T,4097))
    assert r.success
    x,v=r.y[:2*n*m].reshape(2,n,m,-1).transpose(0,3,1,2)
    if not om:
        return x,v
    u,w=r.y[2*n*m:].reshape(2,n+1,m,-1).transpose(0,3,1,2)
    e=.5*om/factor**2*(u*u+w*w)
    k=B+read(u,w)[0]@P
    H=(.5*v*v+.125*((x*x)@M)*(x*x)).sum((1,2))+(e+.5*k*(G@x+bc)**2).sum((1,2))
    assert k.min()>.1 and (case not in ('phase','smooth') or e.min()>.25)
    return [case,om,tol,e[0].mean(),e.min(),sup(e-e[0]),k.min(),sup(H-H[0]),
            sup(x-xb),sup(v-vb),sup(x-xs),sup(v-vs)]
def sup(z):
    return np.max(np.abs(z))
xb,vb=run('base',tol=1e-13)
xs,vs=run('soft',tol=1e-13)
print('limit separation',sup(xb-xs),sup(vb-vs))
with open('results.csv','w') as f:
    writer=csv.writer(f)
    writer.writerow('case omega tol E0 Emin max_E_change min_k energy_drift X_base V_base X_soft V_soft'.split())
    for case in ['plain','scaled','phase','smooth']:
        controls=[]
        for om in [32,64,128,256,512,512]:
            row=run(case,om,1e-12 if len(controls)==5 else 2e-10)
            writer.writerow(row)
            print(*row[:2],*['%.7g'%z for z in row[2:]],flush=True)
            controls.append(row[-4:])
        errs=np.array(controls)
        powers=-np.polyfit(np.arange(5),np.log2(errs[:5]),1)[0]
        print('powers',powers,'solver change',sup(errs[-2]/errs[-1]-1),flush=True)
        assert min(powers[2:] if case=='scaled' else powers[:2])>.7

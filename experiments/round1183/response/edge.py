import numpy as np
from scipy.integrate import solve_ivp
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round1179/limit'))
from nonlinear import M,G,bc,x0,v0,n,l,B,T,join
D=(np.roll(np.eye(l),-1,axis=0)-np.eye(l))/np.sqrt(8)
assert np.allclose(M,D.T@D)
rng=np.random.default_rng(1183)
def edge():
 a=rng.normal(size=(n+1,l))
 return .18*a/np.linalg.norm(a,axis=1,keepdims=True)
z0,p0=edge(),edge()
def pieces(y):
 yield from y[:2*n*l].reshape(2,n,l)
 yield from y[2*n*l:].reshape(-1,n+1,l)
def rhs(t,y,om,k):
 x,v,*fast=pieces(y)
 g=G@x+bc
 r=.5*(g*g)@D.T
 if om:
    z,p=fast
    f=[om*p,-om*(z+r)]
 else:
    z=-r;f=[]
 stress=g*(B+(z+k*r)@D)
 return join(v,-.5*x*(x*x@M)-G.T@stress,*f)
def solve(t,om,k,tol):
 s=join(x0,v0,z0,p0) if om else join(x0,v0)
 sol=solve_ivp(rhs,[0,T],s,t_eval=t,method='DOP853',args=(om,k),rtol=tol,atol=tol*.01)
 assert sol.success
 return [np.array(z) for z in zip(*(pieces(y) for y in sol.y.T))]
sup=lambda x:abs(x).max()
t=np.linspace(0,T,4097)
xb,vb=solve(t,0,1,1e-13)
for k in [1,0]:
 xr,vr=solve(t,0,k,1e-13)
 print('k Ω min_apparent_B dE x v x_to_B v_to_B')
 errors=[]
 for om in [32,64,128,256,512,512]:
    x,v,z,p=solve(t,om,k,1e-12 if len(errors)==5 else 1e-9)
    g=G@x+bc;r=.5*(g*g)@D.T
    E=(.5*v*v+.125*x*x@(M)*(x*x)).sum((1,2))+.5*(B*g*g+(z+r)**2+p*p+(k-1)*r*r).sum((1,2))
    vals=[sup(x-xr),sup(v-vr),sup(x-xb),sup(v-vb)]
    print(k,om,*[f'{u:.8g}' for u in [(B+z@D).min(),sup(E-E[0]),*vals]],flush=True)
    errors.append(vals)
 slopes=-np.polyfit(np.arange(5),np.log2(errors[:5]),1)[0]
 print('powers',slopes,'max relative solver change',np.max(abs(np.array(errors[4])/errors[5]-1)))
 assert min(slopes[:2])>.7
 if not k:assert errors[-1][3]>10*errors[-1][1]

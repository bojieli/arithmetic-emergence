import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round1188/front'))
from bands import B,c,mus
import numpy as np
from scipy.optimize import differential_evolution
def simplex(v):
 a,b=v
 return np.array([a,(1-a)*b,(1-a)*(1-b)])
def grad(x,u,t,sgn):
 a=u@t
 L=np.hypot(c*x+1,x*np.sqrt(a));R=np.hypot(c*x-1,x*np.sqrt(a))
 return .5*((B*x+c+t*x)/L+sgn*(B*x-c+t*x)/R)
def target(x,u,t,sgn,r=None):
 h=grad(x,u,t,sgn)
 v=u*h*h
 if r is None:
    return 2/x*np.sqrt(max(0,(v.sum()-B)/(u@v)))
 return np.sqrt(max(0,v@(1-u*(r*x/2)**2))) if max(u)*(r*x/2)**2<=1 else 0.
def peak(alpha,t,sgn,r=None,seed=1191):
 box=[(.01,10 if r is None else min(15,3.46/r))]+[(1e-9,1-1e-9)]*(2 if t is not None else 4)
 def score(v):
    u=simplex(v[1:3])
    z=t if t is not None else simplex(v[3:])
    return -target(v[0],u,alpha*z,sgn,r)
 res=differential_evolution(score,box,seed=seed,tol=1e-9)
 v=res.x
 return -res.fun,v[0],simplex(v[1:3]),t if t is not None else simplex(v[3:])
if __name__=='__main__':
 np.set_printoptions(precision=6,suppress=True)
 a=mus[-1]*.25
 for r in [None,.1,.25,.375,.4]:
    for t in [np.array([1,0,0]),np.ones(3)/3,np.array([.6,.3,.1]),None]:
        for s in (1,-1):
            print(r,s,*peak(a,t,s,r),flush=True)

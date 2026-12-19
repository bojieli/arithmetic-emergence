from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid
c=.712768189823743
screen=np.load('chi.npy',mmap_mode='r')
n=len(screen)
q=np.load('../../round998/arithreturn/walk.npz')
M=(4*np.eye(125)-sum(np.eye(125)[i] for i in q['ids'][:,1:].T))/8
T=960;h=.04
a=q['T'][q['v'][67500-n//2:67500+1+n//2]]
raw=np.zeros_like(a)
raw[1:]=np.cumsum(c*c/a[:-1]-1,axis=0)
raw-=raw.mean(0)
z=(np.arange(n)-n//2)*h+100
def graph_density(x):
    return h*h*np.mean(x*(x@M),axis=1)
for C in [c,.7186501259134437]:
    # contrast model: quasistatic corrector on traveling signal. No free oscillation in this trial.
    t=np.arange(T+1)
    g=graph_density(screen)
    f=graph_density(raw)
    free=graph_density(screen-raw)
    for stride in [8,4]:
        y=np.zeros((3,T+1))
        for k in range(0,n,256*stride):
            sl=slice(k,k+256*stride,stride)
            x=z[sl,None]/C
            s=t[None,:]-abs(x)
            # estimated retarded time on the incoming light ray
            grad=0.
            for tau,w in [(240,1),(450,-2),(660,1)]:
                for sign in [-1,1]:
                    u=np.clip(.5+(s+sign*x-tau)/120,0,1)
                    grad+=-.004*w*30/120*u*u*(1-u)**2/c
            active=(s>=0)
            y[:2]-=np.stack([g[sl],f[sl]])@(grad*grad*active)
            grad=0.
            for tau,w in [(240,1),(450,-2),(660,1)]:
                for sign in [-1,1]:
                    u=np.clip(.5+(sign*x-tau)/120,0,1)
                    grad+=-.004*w*30/120*u*u*(1-u)**2/c
            y[2]-=(.5*free[sl]*grad.ravel()**2)@active
        y*=h*stride/(2*C)
        m=cumulative_trapezoid(y,axis=1,initial=0)
        age=cumulative_trapezoid(m,axis=1,initial=0)
        print(C,stride,'moving-screened moving-static stationary-osc',g.mean(),f.mean(),free.mean())
        print('late rate ppm',1e6*m[:,880:].mean(1),'integrated age microtime',1e6*age[:,880:].mean(1))

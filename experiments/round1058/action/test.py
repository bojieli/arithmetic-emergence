import sys,numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid as integ
from scipy.signal import savgol_filter
from pathlib import Path
sys.path.insert(0,'../../round943/center')
from demod import demod,c
from functools import lru_cache
tags=dict(l='weak',m='mixed',p='pure')
@lru_cache(None)
def profile(T):
    t=np.arange(T+1)
    G=np.zeros(T+1);F=np.zeros(T+1);X=np.zeros(T+1)
    pulses=[(240,1,120),(450,-2,120),(660,1,120)] if T==960 else [(300,1,150)]
    for tau,w,d in pulses:
        s=np.clip(.5+(t-tau)/d,0,1)
        G+=w*30*s*s*(1-s)**2/d
        F+=w*s**3*(10+s*(-15+6*s))
        X+=w*(d*s**4*(2.5-3*s+s*s)+np.maximum(t-tau-d/2,0))
    A=.5*integ(F*F,initial=0)-X*F
    return G,F,X,A
def window(T):
    return {720:slice(480,681),960:slice(880,961),1080:slice(900,1073)}[T]
def trend(x,p):
    return demod(np.pad(x,(450,0)),np.pad(p,(450,0)))[0][450:]
@lru_cache(None)
def raw(q,T,e,j):
    n={720:'945/impulse',960:'947/reunion',1080:'970/coast'}[T]
    law='high' if e==.008 else 'low'
    b='863/third' if q=='p' else '860/memory'
    ref=np.loadtxt(f'../../round{b}/isolated_{q}200_.04_1080_2.txt').reshape(-1,2,3,10)[:,0,j]
    d=np.loadtxt(f'../../round{n}/{law}_{q}200_.04_{T}_2.txt').reshape(-1,2,3,10)[:,0,j]
    x=trend(d[:,3]/c,d[:,6])/e
    A=(CubicSpline(ref[:,6],np.arange(len(ref)))(d[:,6])-d[:,0])/e**2
    return x,A
@lru_cache(None)
def finite(q,T,j,dt):
    f='951/reunion' if T==960 else '946/impulse/high'
    end={720:720,960:1000,1080:1520}[T]
    a=np.load(f'../../round{f}/{tags[q]}_0.5_{dt}_{end}.npz')
    x,edge,age,g,k=a['x'][2*j,:,:T+1]
    return trend(x,a['phase'][:T+1]),age+g+k
def extract(q,T,e=.008,j=1,dt=.0625,width=45):
    x,A=raw(q,T,e,j)
    G,F,X,A0=profile(T)
    if dt:
        xf,af=finite(q,T,j,dt)
        x=x-xf+X;A=A-af+A0
    w=window(T);t=np.arange(T+1)[w]
    p=x[w]@X[w]/(X[w]@X[w]) if T!=960 else x[450]/X[450]
    v=savgol_filter(x,width,4,deriv=1)
    B=-integ(x*G,initial=0)
    K=-.5*integ(v*v,initial=0)
    end=x*v
    Z=np.array([A,B,K,end,A0])
    obs=Z[:,w].mean(1)
    vfit=np.polyfit(t,x[w],1)[0]
    return p,vfit,*obs
def test(q,e=.008,j=1,dt=.0625,width=45):
    S,R=np.array([extract(q,T,e,j,dt,width)for T in [720,960]])
    p=S[0];pr=R[0];v=S[1]
    D=np.array([S[3:5],R[3:5]])
    a,k=np.linalg.solve(D,[S[2],R[2]])
    def check(z):
        _,_,M,B,K,end,A0=z
        E=.5*(p*B-end)
        return np.array([M,B,K,end,E,E-M,p*B+K-M,p*p*A0-M])*1e6*e*e
    return np.r_[p,v,pr,a,k,a/k,a/k-p,np.linalg.cond(D)],check(S),check(R)
if __name__=='__main__':
    np.set_printoptions(precision=7,suppress=True,linewidth=200)
    print('p x single, speed single, x450 return, q,k,q/k,gap,cond; S,R: mean μtime,B,K,end,on-shell, error on-shell,direct same p,point p²')
    for j in [1,0,2]:
        for e in [.008,.004]:
            for dt in [None,.0625,.04]:
                for q in 'lmp':
                    z,s,r=test(q,e,j,dt)
                    print(q,j,e,dt,z)
                    print('S',s,'R',r)

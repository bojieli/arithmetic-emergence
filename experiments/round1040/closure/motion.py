import numpy as np,sys
from scipy.integrate import cumulative_trapezoid as cum
from pathlib import Path
from functools import lru_cache
sys.path.insert(0,'../../round957/volume')
from score import demod,c,center
C=.7186501259134437
folders={947:'reunion',945:'impulse',990:'offset',969:'walk',998:'arithreturn',1006:'screenreturn',1018:'transfer',1004:'body'}
@lru_cache(None)
def record(n,tag,j=1,vol=False):
    if tag=='rest' and n in [1006,1018]:n=998
    N=720 if n in [945,969,990,1004] else 960
    if tag=='rest' and n in [945,947]:return np.zeros(N+1)
    f=f'../../round{n}/{folders[n]}/{tag}_p200_.04_{N}_2'
    a=np.loadtxt(f+'.txt').reshape(-1,2,3,10)[:,0,j]
    x=center(np.load(f+'.vol.npy',mmap_mode='r'),[28,36,42][j],2) if vol else a[:,3]
    # R943 nominal displacements for times before 450 too
    return demod(np.pad(x/c,(450,0)),np.pad(a[:,6],(450,0)))[0][450:]
def vals(q):return np.array([q[450],q[960],1e6*np.polyfit(np.arange(800,961),q[800:],1)[0]])
def parity(n,*args):
    a,b=[record(n,t,*args) for t in ['plus','minus']]
    return .5*(a-b),.5*(a+b)-record(n,'rest',*args)
def S(t,tau,width=120):
    s=np.clip(.5+(t-tau)/width,0,1)
    return .008*(width*s**4*(2.5-3*s+s*s)+np.maximum(t-tau-width/2,0))
def F(u,n,width,adj):
    t=np.arange(len(u))
    phases=[(300,1)] if n==945 else [(240,1),(450,-2),(660,1)]
    return u+sum(w*(S(t,tau*adj,width*adj)-S(t,tau,width))for tau,w in phases)
def J(u):return cum(cum(u,initial=0),initial=0)
def train(n=990,lo=400,hi=680,adj=c/C,j=1):
    q=F(record(945,'high',j),945,150,adj)
    obs=parity(n,j)[0]
    idx=slice(lo,hi+1)
    A=np.c_[q,-J(q)]
    gain,k=np.linalg.lstsq(A[idx],obs[idx],rcond=None)[0]
    fit=A@[gain,k]
    return gain,k/gain,np.std((obs-fit)[idx]),np.std(obs[hi+1:]-fit[hi+1:]) if hi<720 else 0.
def predict(y,gain,k):return gain*sum((-k)**i*v for i,v in enumerate([y,J(y),J(J(y)),J(J(J(y)))]))
def qstep(tau):return S(np.arange(961),tau*c/C,120*c/C)
if __name__=='__main__':
    np.set_printoptions(precision=8,suppress=True)
    for j,v in [(1,False),(1,True),(0,False),(2,False)]:
        for n in [947,998,1006,1018]:
            if n==947:
                if not v:print(n,j,v,'high',vals(record(n,'high',j,v)))
                continue
            for tag in ['plus','minus']:
                try:q=record(n,tag,j,v)-record(n,'rest',j,v)
                except FileNotFoundError:continue
                print(n,j,v,tag,vals(q))
            try:
                a,b=parity(n,j,v)
                print(n,j,v,'odd',vals(a),'even',vals(b))
            except FileNotFoundError:pass
    for n in [990,969,1004]:
        for m in [c/C,1]:
            for l,h in [(400,680),(450,680),(480,680),(400,580),(400,720)]:
                g,k,f,u=train(n,l,h,m)
                z=F(record(947,'high'),947,120,m)
                print('model',n,m,l,h,'gain k fit extra',g,k,f,u,'closure',vals(predict(z,g,k)))
    for j in [1,0,2]:
        g,k,*_=train(j=j)
        z=F(record(947,'high',j),947,120,c/C)
        change=.026*qstep(450)-.009*qstep(660)
        o,e=parity(1006,j)
        print(j,'original predicted',vals(predict(z,g,k)),'increment predicted',vals(predict(change,g,k)))
        y=predict(change,g,k)+o
        print('motion transfer',vals(y+e),vals(-y+e))
        # algebraic closure from restoring force estimate alone
        print('model weights change',np.linalg.solve(np.stack([vals(predict(qstep(t),g,k))[1:]for t in [450,660]],axis=1),-vals(predict(z,g,k))[1:]))

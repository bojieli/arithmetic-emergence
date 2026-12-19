import sys
sys.path.insert(0,'../../round1003/screen')
from screen import *
from scipy.integrate import cumulative_trapezoid as cum
c=.712768189823743
def estimate(r,j,h):
    a=np.load('../../round1014/location/walk.npz')
    n=50625 if h==.02 else 28125
    T=(((n-1)//2-4.5)*h-178)/1.45
    x=solve(a,h,T,origin=j)
    y=a['T'][a['v'][j-n//2:j+n//2+1]]
    idx=a['ids']
    half=int(np.ceil((1.45*720+178)/h))+4
    o=j+int(100/h)
    rawchi=np.zeros((2*half+1,125))
    rawchi[1:]=np.cumsum(c*c/a['T'][a['v'][o-half:o+half]]-1,axis=0)
    start=half-int(100/h)-n//2
    chi0=rawchi[start:start+n]-rawchi.mean(0)
    del rawchi
    M=(4*np.eye(125)-sum(np.eye(125)[k]for k in idx[:,1:].T))/8
    def density(q):return h*h*np.mean(q*(q@M),axis=1)
    t=np.arange(721)
    g=density(x);f=density(chi0-x)
    z=(np.arange(n)-n//2)*h
    C=.715413873 if h==.02 else .718663485
    signal=np.zeros((2,len(t)))
    stride=4 if h==.04 else 8
    for k in range(0,n,stride*256):
        sl=slice(k,k+stride*256,stride)
        d=z[sl,None]/C
        ret=t[None,:]-abs(d)
        m=ret>=0
        def grad(u):
            s=np.clip(.5+(u-300)/150,0,1)
            return -.004*30/150/c*s**2*(1-s)**2
        signal[0]-=g[sl]@((grad(ret+d)+grad(ret-d))**2*m)
        signal[1]-=.5*f[sl]@((grad(d)+grad(-d))**2*m)
    mean=cum(signal*h*stride/(2*C),axis=1,initial=0)*1e6
    age=cum(mean,axis=1,initial=0)
    slope=np.polyfit(t[480:681],age[:,480:681].T,1)[0]
    print(r,slope,slope.sum(),age[:,680],age[:,680].sum(),flush=True)
for a in [(1014,224500,.02),(985,65000,.02),(969,32500,.04),(990,65000,.04)]:
    estimate(*a)

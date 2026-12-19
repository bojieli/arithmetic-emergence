import sys,numpy as np
sys.path.insert(0,'../../round1030/moving')
from apply import record
from functools import lru_cache

class Wave:
    def __init__(self,n,e):
        self.e=e
        self.d={945:150,970:150,947:120,1062:200,1066:60}[n]
        self.steps=[(300,1)] if n in [945,970] else [(240,1),(450,-2),(660,1)]
        self.T={945:720,970:1080}.get(n,960)
        self.times=np.arange(self.T+1,dtype=float)
        self.knots=[(t-self.d/2,t+self.d/2,w) for t,w in self.steps]
        self.G=[]
        # integrate exp(±e F)−1 via Chebyshev interpolation to degree 40.
        from numpy.polynomial.chebyshev import Chebyshev
        b=0.
        for l,r,w in self.knots:
            def f(s):return b+w*s**3*(10+s*(-15+6*s))
            H=[Chebyshev.interpolate(lambda s:np.expm1(q*e*f(s)),40,domain=[0,1]).integ(lbnd=0) for q in [-1,1]]
            self.G.append((l,r,w,H,b))
            b+=w
    def F(self,x):
        z=0.
        for l,r,w in self.knots:
            s=np.clip((x-l)/self.d,0,1)
            z=z+w*s**3*(10+s*(-15+6*s))
        return z
    def null(self,x,q):
        y=x
        for j,(l,r,w,H,b) in enumerate(self.G):
            s=np.clip((x-l)/self.d,0,1)
            y=y+H[int(q==1)](s)*self.d
            t=self.G[j+1][0] if j+1<len(self.G) else np.inf
            y=y+np.maximum(0.,np.minimum(x,t)-r)*np.expm1(q*self.e*(b+w))
        return y
    def W(self,t,x=0):
        return self.null(t+x,-1), self.null(t-x,1)
    def best(self,t,t0=0.,x0=0.):
        a,b=self.W(t0,x0)
        d=t-t0
        l=x0-d;r=x0+d
        for _ in range(42):
            x=.5*(l+r)
            u,w=self.W(t,x)
            inc=(w-b)*np.exp(-self.e*self.F(t+x))>(u-a)*np.exp(self.e*self.F(t-x))
            l=np.where(inc,x,l);r=np.where(inc,r,x)
        u,w=self.W(t,x)
        return x,np.sqrt(np.maximum(0,(u-a)*(w-b)))
@lru_cache(None)
def read(n,e,q):
    T={945:720,970:1080}.get(n,960)
    base={945:'945/impulse',947:'947/reunion',970:'970/coast',1062:'1062/bound',1066:'1066/sharp'}[n]
    b='863/third' if q=='p' else '860/memory'
    law='high' if e==.008 else 'low'
    a=np.load(f'../../round{b}/isolated_{q}200_.04_1080_2.npy')[:,1]
    z=np.load(f'../../round{base}/{law}_{q}200_.04_{T}_2.npy')[:,1]
    t=np.arange(T+1)
    y,H,_=record(a,z,np.zeros(len(z)),t)
    out=np.c_[y,y+.046*H[:,2]]
    assert np.isfinite(out).all()
    assert np.min(np.diff(out,axis=0))>0
    return out
def runs(mask):
    idx=np.flatnonzero(np.diff(np.r_[False,mask,False])).reshape(-1,2)
    return ','.join(f'{i}–{j-1}' for i,j in idx)
if __name__=='__main__':
    for n in [945,947,970,1062,1066]:
        for e in [.008,.004]:
            w=Wave(n,e);t=w.times
            v=w.best(t)
            for q in 'lmp':
                try:y=read(n,e,q)
                except FileNotFoundError:continue
                for mode,A in zip('RC',y.T):
                    h=(A-v[1])*1e6
                    i=h.argmax()
                    print(n,e,q,mode,'peak,t,age,bound,x*',np.round([h[i],i,(A[i]-i)*1e6,(v[1][i]-i)*1e6,v[0][i]],4),'n over 1',sum(h>1),runs(h>1))

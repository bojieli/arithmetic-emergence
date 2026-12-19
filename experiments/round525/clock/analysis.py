from assess import *
from pathlib import Path
from scipy.optimize import minimize_scalar
def fit(t,r):
    def lin(f,t):
        p=t*2*np.pi*f
        return np.array([t/10000,np.ones_like(t),np.cos(p),np.sin(p)]).T
    def solve(f):
        x=lin(f,t)
        a=np.linalg.lstsq(x,r,rcond=None)[0]
        return np.sum((x@a-r)**2),a
    def loss(f):return solve(f)[0]
    freq=np.linspace(1/2500,1/300,401)
    f=freq[np.argmin([loss(u) for u in freq])]
    df=freq[1]-freq[0]
    f=minimize_scalar(loss,bounds=(max(f-df,freq[0]),min(f+df,freq[-1])),method='bounded',options={'xatol':1.e-12}).x
    a=solve(f)[1]
    return 1/f,lambda t:lin(f,t)@a
def breath(t,r,b,L,T):
    def get(start,stop):
        m=(t>=start)&(t<stop)
        return [(u[m]).reshape(-1,10).mean(1) for u in (t-b,r)]
    a,x=get(b-L,b)
    z,y=get(b,b+T)
    p,g=fit(a,x)
    q,h=fit(z,y)
    def quality(x,w):return 1-np.mean((x-w)**2)/np.var(x)
    c,d,f=quality(x,g(a)),quality(y,g(z)),quality(y,h(z))
    return [p,q,c,d,f,int(c>.5 and d>.5 and abs(q/p-1)<.02 and L/p>=4 and T/q>=4)]
def evaluate(file):
    y=np.load(file)['y']
    t,s,u,v,w,e,E,r,D=y.T[:9]
    tag=file.stem
    for j,q in enumerate([s,u,v,w,*y.T[9:]]):
        R=scores(t,q,t,e)
        for i,z in enumerate(R):
            print(tag,j,i,*['%.9g'%a for a in z],file=raw)
        print(tag,j,*R[3:,-3:].sum(0).astype(int),*['%.4g'%a for a in [*R[:3,2],R[3:,2].max(),R[3:,3].max(),R[3:,5].min(),R[3:,6].max()]])
    print(tag,'formation',t[np.argmax(e>18.24275*.25)] if e.max()>18.24275*.25 else -1,*['%.6g'%a for a in [e[0]/18.24275,e[t>=1e4].min()/18.24275,r[0],r[t>=1e4].mean(),D.max()]])
    for j,win in enumerate(windows):
        print(tag,'width',j,*['%.5g'%a for a in breath(t,r,*win)])
with open('raw.txt','w') as raw:
    for file in sorted(Path('data').glob('*.npz')): evaluate(file)

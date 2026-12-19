"""Independent one-step action and translated-action balance check."""
from math import tau,fsum,log,sqrt
from cmath import exp
from random import Random
from pathlib import Path
import json
m=20;K=.20890894205034952;g=.001
rng=Random(13104)
def at(x,y,w):return x%m+m*(y%m+m*(w%m))
grid=[(x,y,w) for w in range(m) for y in range(m) for x in range(m)]
def edges(x,y,w):
    for h in (1,-1,4,-4,5,-5):
        yield abs(h),at(x+h,y,w),1
        yield abs(h),at(x,y+h,w),exp(1j*tau*(h*x%5)/5)
        yield abs(h),at(x,y,w+h),1
graph=[list(edges(*q)) for q in grid]
def clock(u):return u/sqrt(1+u*u)
def act(a,b,indices):
    return sum(a[i].conjugate()*b[j]-b[i].conjugate()*a[j] for i,j in enumerate(indices))/(2j)
def force(u,b):
    out=[]
    for i,row in enumerate(graph):
        out.append(sum(K*(.8 if r==1 else .2)*(b[i]+b[j])*(u[i]-c*u[j]) for r,j,c in row if r!=5))
    return out
def translate(v,d):return [v[j] for j in d]
def check():
    records=[]
    for r in range(5):
        u=[complex(rng.uniform(-.4,.4),rng.uniform(-.4,.4)) for _ in grid]
        p=[complex(rng.uniform(-.4,.4),rng.uniform(-.4,.4)) for _ in grid]
        b=[clock(rng.uniform(-.3,.3)) for _ in grid]
        B=force(u,b)
        a=[2*x-y+.04*((.2*log(84.79318771573914)-.8)*x-sum((K if h==1 else 1)*(x-v*u[j]) for h,j,v in graph[i] if h!=4)+g*B[i]) for i,(x,y) in enumerate(zip(u,p))]
        for dx,dy,dw in [(0,0,0),(5,0,0),(0,5,0),(0,0,5)]:
            d=[at(x+dx,y+dy,w+dw) for x,y,w in grid]
            pred=.04*g*sum(x.conjugate()*(p-q) for x,p,q in zip(u,force(translate(u,d),b),translate(B,d)))/(2j)
            change=act(a,u,d)-act(u,p,d)
            records.append((abs(pred),abs(change-pred)))
    report=dict(max_error=max(x[1] for x in records),max_change=max(x[0] for x in records))
    assert report['max_error']<1e-12
    return report
if __name__=='__main__':
    x=check();print(x);Path('identity.json').write_text(json.dumps(x,indent=1)+'\n')

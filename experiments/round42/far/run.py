"""Distance-shell averages of nonlinear hidden response on unwrapped graph."""
import math as m,json
from pathlib import Path
from functools import lru_cache
P=.25
eps=.05
S=(-1,0,-1,1,1)
@lru_cache(None)
def paths(x,y):
    if x==y==0:return (1,0,0,0,0)
    a=paths(x-1,y) if x else [0]*5
    b=paths(x,y-1) if y else [0]*5
    return tuple(a[z]+b[(z-x)%5] for z in range(5))
def response(h,derivative):
    # Mean excess over uniform launch. Series removes cancellations near zero.
    # -log(1+t)+t=sum_{k>=2} (-t)^k/k.
    out=[]
    for sign in (1,-1):
        out.append(m.fsum(m.fsum((-sign*t)**k/(k if derivative else k*(k-1)) for k in range(2,26)) for t in h)/5)
    return out
@lru_cache(None)
def detector(x,y,derivative=False):
    c=paths(x,y)
    n=sum(c)
    h=[eps/P*sum(c[j]*S[(i-j)%5] for j in range(5))/n for i in range(5)]
    return response(h,derivative)
def shell(d,derivative=False):
    rows=[]
    for x in range(d+1):
        for y in range(d+1-x):
            w=d-x-y
            n=m.comb(d,w)*sum(paths(x,y))
            mult=2**sum(t>0 for t in (x,y,w))
            a,b=detector(x,y,derivative)
            rows.append((mult,n,a,b,x,y,w))
    res=dict(d=d,sites=sum(t[0] for t in rows))
    for key,power in [('equal',0),('signal',1)]:
        z=sum(k*n**power for k,n,*_ in rows)
        def avg(fun):
            return m.fsum(k*n**power/z*fun(a,b) for k,n,a,b,*_ in rows)
        mean=avg(lambda a,b:(a+b)/2)
        gap=avg(lambda a,b:a-b)
        absgap=avg(lambda a,b:abs(a-b))
        res[key]=dict(mean=mean,gap=gap,abs_gap=absgap,signed=gap/mean,absolute=absgap/mean)
    return res
def direct(sign,amp,flat=False):
    # Full nonlinear graph, no shortest path input.
    import itertools
    sites=list(itertools.product(range(-5,5),range(-5,5),range(-4,5),range(5)))
    def ix(x,y,w,z):
        return (((x+5)%10*10+(y+5)%10)*9+(w+4)%9)*5+z%5
    def links(x,y,w,z):
        j=0 if flat else x
        return [ix(x+1,y,w,z),ix(x-1,y,w,z),ix(x,y+1,w,z+j),ix(x,y-1,w,z-j),ix(x,y,w+1,z),ix(x,y,w-1,z)]
    G=[links(*q) for q in sites]
    prev=[0.]*len(G);u=prev[:]
    for z in range(5):u[ix(0,0,0,z)]=amp+sign*eps*S[z]
    def mean(u,i):
        j=i//5*5
        return m.fsum(u[j:j+5])/5
    out={}
    for d in range(5):
        nxt=[1.72*a-b+.04*sum(u[j] for j in row)+(.008*a*m.log(abs(a)) if a else 0.) for a,b,row in zip(u,prev,G)]
        for i in range(0,len(u),5):
            x,y,w,_=sites[i]
            if abs(x)+abs(y)+abs(w)!=d:continue
            a=mean(u,i)
            tmp=mean(nxt,i)-1.72*a+mean(prev,i)-.04*sum(mean(u,j) for j in G[i])
            out[x,y,w]=tmp/.008/a-m.log(a)
        prev,u=u,nxt
    return out

def validate(flat):
    delta=P*1.e-4
    err=derr=gap=0
    for t,sign in enumerate((1,-1)):
        c,l,r=(direct(sign,b,flat) for b in (P,P-delta,P+delta))
        for (x,y,w),val in c.items():
            u,v=(0,0) if flat else (abs(x),abs(y))
            err=max(err,abs(val-detector(u,v)[t]))
            # derivative of P*J = mean log(1+t)
            der=((P-delta)*l[x,y,w]-(P+delta)*r[x,y,w])/(2*delta)
            derr=max(derr,abs(der-detector(u,v,True)[t]))
        if sign==1:base=c
        else:gap=max(abs(base[k]-c[k]) for k in c)
    assert err<1e-11 and derr<1e-7
    if flat:assert gap<1e-11
    return dict(flat=flat,detectors=len(c),response_error=err,derivative_error=derr,max_contrast=gap)
if __name__=='__main__':
    checks=[validate(q) for q in [False,True]]
    print(checks)
    out={}
    for k,der in [('force',False),('differential',True)]:
        series=[shell(d,der) for d in (2,3,4,5,6,8,10,16,20,32,40,64,80,128,160,240)]
        direct_values=detector(1,1,der)
        print(k,direct_values,series[-1])
        out[k]=dict(directional=direct_values,series=series)
        assert all(row['sites']==4*row['d']**2+2 for row in series)
        assert all(.08 < row['equal']['absolute']*row['d'] < .09 for row in series[-3:]) if der else all(.04 < row['equal']['absolute']*row['d'] < .05 for row in series[-3:])
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(small=checks,measurements=out),indent=2)+'\n')

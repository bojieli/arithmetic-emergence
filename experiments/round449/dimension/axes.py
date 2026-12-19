from itertools import product
from math import comb
import numpy as np
from scipy.special import ive
from scipy.interpolate import CubicSpline
def multiplet():
    out=[]
    for p,q,w in product(range(5),repeat=3):
        a=np.arange(5)
        M=np.diag(6-2*np.cos(2*np.pi*(p*a+q)/5)-2*np.cos(2*np.pi*w/5))-np.roll(np.eye(5),1,0)-np.roll(np.eye(5),-1,0)
        out.extend(np.linalg.eigvalsh(M/8))
    m,n=np.unique(np.round(out,12),return_counts=True)
    assert abs(m**2@n-13125/32)<1e-8
    return m,n/625.
def composition(n,k):
    if k==1:yield (n,);return
    for x in range(n+1):
        for rest in composition(n-x,k-1):yield (x,)+rest
def spectrum(n):
    q,counts=np.unique(np.round(4*np.sin(np.pi*np.arange(n)/n)**2,12),return_counts=True)
    return q,counts/n
def face(n,d,vals,reg):
    q,v=spectrum(n)
    counts=np.array(list(composition(d,len(q))))
    l=counts@q/d
    var=counts@q**2/d-l*l
    p=np.prod(v**counts,axis=1)
    for row in range(len(p)):
        a=d
        for b in counts[row]:
            p[row]*=comb(a,b)
            a-=b
    assert abs(p.sum()-1)<1e-10
    f,split,extra=0.,0.,0.
    for m,w in zip(*vals):
        a=reg+m+l
        f+=w*(np.log(a)@p)
        # loss of curvature along (1,-1)/sqrt(2), and linear gain required for adding new conductance
        if d>1:split+=w*(var/a**2@p)*d/(d-1)
        extra+=w*((2-l)/a@p)*d
    return f,split,extra
def table(n,D,vals,reg):
    data=[face(n,k,vals,reg) for k in range(1,D+1)]
    print('k F, minimum penalty for no splitting, maximum for inactive, global lower and upper penalty among equal faces')
    for k,(f,a,b) in enumerate(data,1):
        diff={i:2*(x[0]-f)/(1/k-1/i) for i,x in enumerate(data,1) if i!=k}
        lo=max([0.]+[v for i,v in diff.items() if i<k])
        hi=min([np.inf]+[v for i,v in diff.items() if i>k])
        if k==D:b=np.inf
        print(k,*[round(float(r),8) for r in (f,a,b,lo,hi)])
        if k==3:three=(max(lo,a),min(hi,b))
    return three
def project(x):
    u=np.sort(x)[::-1]
    c=(np.cumsum(u)-1)/np.arange(1,len(u)+1)
    return np.maximum(0,x-c[u>c][-1])
def flow(n,D,reg,pen):
    q,v=spectrum(n)
    ind=np.array(list(product(range(len(q)),repeat=D)))
    basis=q[ind]
    p=v[ind].prod(axis=1)
    m,w=multiplet()
    t=np.linspace(0,1,8193)**2*4.1
    g=CubicSpline(t,(1/(reg+t[:,None]+m))@w)
    rng=np.random.default_rng(449)
    counts=np.zeros(D+1,int)
    worst=0
    for x in rng.dirichlet(np.ones(D),size=32):
        for k in range(3000):
            grad=(p*g(basis@x))@basis+pen*x
            y=project(x-.2*grad)
            if np.max(abs(x-y))<1.e-10:break
            x=y
        if k==2999: counts[0]+=1
        else: counts[(x>1.e-8).sum()]+=1
        worst=max(worst,k)
    print('flow',D,round(pen,6),counts,'max iterations',worst)
if __name__=='__main__':
    full=multiplet()
    for name,vals,n,reg in [('full',full,5,.01),('full',full,9,.01),('full',full,13,.01),('full',full,5,.0001),('scalar',([0],[1]),5,.01),('scalar',([1],[1]),5,.01)]:
        print(name,n,reg,vals[0][0])
        interval=table(n,8,vals,reg)
        print('3 interval',interval)
        if name=='full' and n==5 and reg==.01:
            for D in [4,6,8]:
                for pen in [0,sum(interval)/2,2.]:
                    flow(n,D,reg,pen)
    for k in [1,3,6]:
        print('spectral dimension at t=1,10,100,1000',k)
        for n in [5,501]:
            q,v=spectrum(n)
            print(n,[float(2*t*(q*np.exp(-q*t/k)@v)/(np.exp(-q*t/k)@v)) for t in [1,10,100,1000]])

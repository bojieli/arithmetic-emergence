"""Real-space relation checks and an independent plane-wave response calculation."""
from math import sin,pi,sqrt,exp
from cmath import exp as cexp
from itertools import product
from random import Random
from pathlib import Path
import json
def graph(p):
    P=list(product(range(p),range(p),range(p),range(3)))
    J={g:i for i,g in enumerate(P)}
    X,Y,Z,W=[[J[v] for x,y,z,w in P for v in [step(x,y,z,w)]] for step in
             (lambda x,y,z,w:((x+1)%p,y,z,w),
              lambda x,y,z,w:(x,(y+1)%p,(z+x)%p,w),
              lambda x,y,z,w:(x,y,(z+1)%p,w),
              lambda x,y,z,w:(x,y,z,(w+1)%3))]
    N=len(P);r=Random(739*p)
    def diff(a,S):return [a[i]-b for i,b in zip(S,a)]
    def minus(a,b):return [x-y for x,y in zip(a,b)]
    def field():return [r.randint(-100,100) for i in P]
    def curl(A):
        x,y,w=A
        h=[x[i]+y[X[i]]-x[Y[Z[i]]]-y[Z[i]] for i in range(N)]
        assert all(Y[X[i]]==X[Y[Z[i]]] for i in range(N))
        l=[0]*N;z=h
        for _ in range(p):
            l=[a+b for a,b in zip(l,z)];z=[z[i] for i in Z]
        return [minus(diff(w,X),diff(x,W)),minus(diff(w,Y),diff(y,W)),l]+[minus(diff(h,D),diff(a,Z)) for a,D in zip(A,[X,Y,W])]
    f=field();A=[field() for _ in range(3)];df=[diff(f,S) for S in (X,Y,W)]
    gauge=[[a+b for a,b in zip(u,d)] for u,d in zip(A,df)]
    assert curl(A)==curl(gauge)
    assert not any(any(row) for row in curl(df))
    bad=minus(diff(df[1],X),diff(df[0],Y))
    return dict(p=p,sites=N,relations=6*N,naive_changed=sum(x!=0 for x in bad))
def norm(a):return sqrt(sum(abs(x)**2 for x in a))
def mode(N,dir):
    # Reduce neutral action at a specified ordinary plane wave.
    x,y,w=[cexp(2j*pi*j/N)-1 for j in dir]
    P=abs(x)**2+abs(y)**2;K=P+abs(w)**2
    a=[-y.conjugate(),x.conjugate(),0.]
    b=[x*w.conjugate(),y*w.conjugate(),-P]
    out={}
    for alpha in (0,1,25):
        rows=[[ -w,0,x],[0,-w,y],[-y*sqrt(alpha),x*sqrt(alpha),0]]
        rows.extend([[-d*y,d*x,0] for d in (x,y,w)])
        def apply(q):
            z=[sum(u*v for u,v in zip(row,q)) for row in rows]
            return [sum(row[j].conjugate()*t for row,t in zip(rows,z)) for j in range(3)]
        assert norm(apply([x,y,w]))<1e-10
        speeds=[]
        for v,l in ((a,abs(w)**2+(K+alpha)*P),(b,K)):
            u=apply(v)
            assert norm([s-l*t for s,t in zip(u,v)])<1e-10*norm(v)
            speeds.append(sqrt(norm(u)/norm(v)/K))
        out[alpha]=speeds
    return dict(N=N,direction=dir,speed_ratios=out)
def gap(p):
    # Trial field only along W, independent of W and y, localized in x.
    F=2*pi/p
    g=[exp(-F*min(j,p-j)**2/2) for j in range(p)]
    l=sum((g[j]-g[j-1])**2+abs(cexp(1j*F*j)-1)**2*g[j]**2 for j in range(p))
    lo=2*sin(pi/p)
    return dict(p=p,lower=lo,upper=sqrt(lo**2+l/sum(a*a for a in g)))
from advanced import upper
data=dict(circular=[upper(2**j) for j in range(5,15)],graph=[graph(p) for p in [2,3,4,5,7,9,11]],
    waves=[mode(N,d) for d in [(1,0,0),(1,2,3)] for N in [16,32,64,128,256,512,1024]],
    gap=[gap(2**j) for j in range(2,15)])
print(data['graph'],data['waves'][6],data['waves'][-1],data['gap'][-1])
Path('results.json').write_text(json.dumps(data,indent=2)+'\n')

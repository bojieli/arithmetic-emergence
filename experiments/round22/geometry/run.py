"""Geodesic radar from timing, standard library only."""
from pathlib import Path
from statistics import mean,median
from math import sqrt,hypot,acos,acosh,asin,asinh,sin,cos,sinh,cosh
from itertools import combinations
import random,json
A=8
N=1+A+20
training=[(i,j) for i,j in combinations(range(N),2) if i<=A]
validate=list(combinations(range(A+1,A+11),2))
test=list(combinations(range(A+11,N),2))
assert len(training)==216 and len(test)==len(validate)==45
def eig(B):
    n=len(B);M=[row[:] for row in B]
    U=[[float(i==j) for i in range(n)] for j in range(n)]
    for _ in range(35):
        peak=0
        for i in range(n):
            for j in range(i+1,n):
                z=M[i][j];peak=max(peak,abs(z))
                if abs(z)<1e-14:continue
                t=(M[j][j]-M[i][i])/(2*z)
                t=(1 if t>=0 else -1)/(abs(t)+hypot(1,t))
                c=1/hypot(1,t);s=t*c
                for k in range(n):
                    if k!=i and k!=j:
                        x,y=M[k][i],M[k][j]
                        M[i][k]=M[k][i]=c*x-s*y
                        M[j][k]=M[k][j]=s*x+c*y
                    x,y=U[i][k],U[j][k]
                    U[i][k],U[j][k]=c*x-s*y,s*x+c*y
                M[i][i]-=t*z;M[j][j]+=t*z
                M[i][j]=M[j][i]=0.
        if peak<1e-13:break
    assert peak<1e-13
    return sorted([(M[j][j],U[j]) for j in range(n)],reverse=True)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def geodesic(K,a,b):
    x,u=a;y,v=b;t=dot(u,v)
    if K==0:return sqrt(x*x+y*y-2*x*y*t)
    c=sqrt(abs(K))
    if K>0:return acos(min(1,cos(c*x)*cos(c*y)+sin(c*x)*sin(c*y)*t))/c
    return acosh(max(1,cosh(c*x)*cosh(c*y)-sinh(c*x)*sinh(c*y)*t))/c
def fit(K,T):
    c=sqrt(abs(K))
    def chord(t):
        if not K:return t*t
        return (2*(sin if K>0 else sinh)(.5*c*t)/c)**2
    d=[0]+[chord(T[0,j]/2) for j in range(1,N)]
    def prod(i,j):
        x=0 if i==j else chord(T[min(i,j),max(i,j)]/2)
        return (d[i]+d[j]-x)*.5-K*d[i]*d[j]*.25
    G=[[prod(i,j) for i in range(1,A+1)] for j in range(1,N)]
    eigs=eig(G[:A])
    points=[[] for _ in range(N)]
    for lam,u in eigs:
        if lam<1e-11*eigs[0][0] or (K and len(points[1])==3):break
        for i,row in enumerate(G,1):
            points[i].append(dot(u,row)/sqrt(lam))
    return points,eigs[-1][0]/eigs[0][0]
def score(P,k,K,links,dt):
    U={i:P[i][:k] for i in set(sum(links,()))}
    d={}
    for i,p in U.items():
        q=dot(p,p)
        if K*q>=1:return 1e4
        d[i]=2*q/(1+sqrt(1-K*q))
    err=base=0
    for i,j in links:
        q=d[i]+d[j]-.5*K*d[i]*d[j]-2*dot(U[i],U[j])
        t=sqrt(max(0,q))
        if K:
            c=sqrt(abs(K))
            t=2*(asin if K>0 else asinh)(min(1,.5*c*t) if K>0 else .5*c*t)/c
        err+=(t-dt[i,j])**2;base+=dt[i,j]**2
    return sqrt(err/base)
grid=[0]+[sg*4.**-j for j in range(4) for sg in (-1,1)]
def trial(K,sigma,dim,seed):
    rng=random.Random(seed)
    obs=[]
    for i in range(N):
        u=[rng.gauss(0,1) for _ in range(dim)]
        obs.append((rng.random()**(1/dim) if i else 0,[a/hypot(*u) for a in u]))
    times={e:2*geodesic(K,obs[e[0]],obs[e[1]])*(1+sigma*rng.gauss(0,1)) for e in training}
    noisy={e:geodesic(K,obs[e[0]],obs[e[1]])*(1+sigma*rng.gauss(0,1)) for e in validate}
    exact={e:geodesic(K,obs[e[0]],obs[e[1]]) for e in test}
    P,minval=fit(0,times)
    flat=min((score(P,k,0,validate,noisy),k) for k in range(1,len(P[1])+1))
    bad=score(P,flat[1],0,test,exact)
    opts=[(flat[0],0,flat[1],P)]
    for q in grid[1:]:
        U,_=fit(q,times)
        opts.append((score(U,3,q,validate,noisy),q,3,U))
    best,q,k,U=min(opts,key=lambda x:x[0])
    good=score(U,k,q,test,exact)
    conservative=q if best<.9*flat[0] else 0
    return dict(conservative=conservative,conservative_test=good if conservative else bad,chosen=q,rank=k,flat_rank=flat[1],flat_test=bad,test=good,minimum=minval)
def sign(q):return (q>0)-(q<0)
rows=[]
seeds=range(4356,4386)
for K,dim in [(k,3) for k in grid]+[(0,4),(.6,3),(-.6,3)]:
    for sigma in (0,.001,.01):
        tests=[trial(K,sigma,dim,s) for s in seeds]
        summary=dict(K=K,dim=dim,noise=sigma,sign=sum(sign(x['chosen'])==sign(K) for x in tests),
          safe_sign=sum(sign(x["conservative"])==sign(K) for x in tests),safe_median=median(x["conservative_test"] for x in tests),exact=sum(x['chosen']==K for x in tests),flat4plus=sum(x['flat_rank']>3 for x in tests),
          non_euclidean=sum(x['minimum']<-1e-9 for x in tests),
          median_flat=median(x['flat_test'] for x in tests),median=median(x['test'] for x in tests),
          max_error=max(x['test'] for x in tests))
        if not sigma and K in grid:
            assert summary['max_error']<1e-9 and summary['exact']==len(tests)
        print(K,dim,sigma,summary['sign'],summary['safe_sign'],summary['flat4plus'],summary['non_euclidean'],round(summary['median_flat'],6),round(summary['median'],6),round(summary['max_error'],6),flush=True)
        rows.append(dict(summary=summary,runs=tests))
Path('results.json').write_text(json.dumps(dict(grid=grid,seeds=list(seeds),rows=rows),indent=1)+'\n')

"""Geodesic radar from timing, standard library only."""
from pathlib import Path
from statistics import mean,median
from math import pi,sqrt,hypot,acos,acosh,asin,asinh,sin,cos,sinh,cosh
from itertools import combinations
import random,json
A=12
N=1+A+32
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
training=[(i,j) for i,j in combinations(range(N),2) if i<=A]
select=list(combinations(range(A+1,A+21),2))
test=list(combinations(range(A+21,N),2))
def norm(a):return sqrt(dot(a,a))
def solve(G,b):
    out=[0.]*len(b)
    for lam,u in eig(G):
        if lam>1e-12:
            k=dot(u,b)/lam
            out=[x+k*v for x,v in zip(out,u)]
    return out
def trial(kind,d,sigma,seed):
    rng=random.Random(seed)
    L=rng.uniform(3,9)
    width=.23 if kind=='local' else .36
    points=[[0.]*d]
    for i in range(1,N):
        w=(.12 if i<=A else width)*L
        points.append([rng.uniform(-w,w) for j in range(d)])
    def truth(i,j):
        x,*u=[a-b for a,b in zip(points[i],points[j])]
        if kind=='chord':x=L*sin(x*pi/L)/pi
        if kind in ('local','global'):x=min(abs(x),L-abs(x))
        return hypot(x,*u)
    T={e:2*truth(*e)*(1+sigma*rng.gauss(0,1)) for e in training}
    obs={e:truth(*e)*(1+sigma*rng.gauss(0,1)) for e in select}
    xyz,_=fit(0,T)
    opts=[]
    def score(R,v):
        return sqrt(sum((hypot(*(a-round(dot(u,v)/dot(v,v))*b for a,b in zip(u,v)))-t)**2 if v else (norm(u)-t)**2 for u,t in R)/sum(t*t for u,t in R))
    def links(edges,k,truth_known=False):
        return [([a-b for a,b in zip(xyz[i][:k],xyz[j][:k])],truth(i,j) if truth_known else obs[i,j]) for i,j in edges]
    for k in range(1,min(5,len(xyz[1]))+1):
        R=links(select,k)
        flat=score(R,[])
        opts.append((flat,k,[]))
        if flat<max(1e-8,sigma):continue
        cuts=sorted(((dot(u,u)-t*t,u,t) for u,t in R),reverse=True)
        cuts=[item for item in cuts if item[0]>max(1e-8,cuts[0][0]*.1)]
        if len(cuts)<k+1:continue
        ref=cuts[0][1]
        B=[[1]+[a*(1 if dot(ref,u)>=0 else -1) for a in u] for _,u,_ in cuts]
        U=list(zip(*B))
        params=solve([[dot(x,y) for y in U] for x in U],[dot(x,[r[0] for r in cuts]) for x in U])
        v=[a/2 for a in params[1:]]
        if norm(v)<1e-5:continue
        for iteration in range(6):
            H=[];res=[]
            for u,t in R:
                proj=dot(u,v)/dot(v,v)
                if abs(proj)<.5:continue
                y=[a*(1 if proj>0 else -1)-b for a,b in zip(u,v)]
                H.append(y)
                res.append((dot(y,y)-t*t)/2)
            if len(H)<k+1:break
            U=list(zip(*H))
            step=solve([[dot(x,y) for y in U] for x in U],[dot(x,res) for x in U])
            v=[a+b for a,b in zip(v,step)]
            if norm(v)<1e-5 or norm(step)<1e-10:break
        if norm(v)>1e-5 and all(abs(dot([a-b for a,b in zip(xyz[i][:k],xyz[j][:k])],v))<=.5*dot(v,v) for i,j in training) and score(R,v)<.75*flat:opts.append((score(R,v),k,v))
    baseline=min(o for o in opts if not o[2])
    best=min(opts)
    if best[0]>.75*baseline[0]:best=baseline
    # prefer lower rank if within 5% of best score
    candidates=[o for o in opts if o[0]<=best[0]*1.05+1e-10 and bool(o[2])==bool(best[2])]
    err,k,v=min(candidates,key=lambda o:o[1])
    return dict(k=k,cylinder=bool(v),L=L,est=norm(v),fit=err,flat_k=baseline[1],flat_test=score(links(test,baseline[1],True),[]),test=score(links(test,k,True),v))
rows=[]
for kind in ['global','local','flat','chord']:
    for d in [2,3]:
        for sigma in [0,.001,.01]:
            vals=[trial(kind,d,sigma,seed) for seed in range(1080,1110)]
            positive=[r for r in vals if r['cylinder']]
            summary=dict(kind=kind,d=d,sigma=sigma,wrap=len(positive),rank=sum(r['k']==d+(kind=='chord') for r in vals),joint=sum((r['k']==d and r['cylinder'] and abs(r['est']/r['L']-1)<.02) for r in vals),error=median(r['test'] for r in vals),flat_error=median(r['flat_test'] for r in vals),L_error=median(abs(r['est']/r['L']-1) for r in positive) if positive else None)
            print(list(summary.values()),flush=True)
            rows.append(dict(summary=summary,trials=vals))
# Same intrinsic metric on round and polygonal generalized cylinders.
def embedding(seed):
    r=random.Random(seed)
    L=r.uniform(3,9)
    a=L*.35;b=L*.15
    def edge(s):
        if s<a:return (s,0)
        if s<a+b:return (a,s-a)
        if s<2*a+b:return (2*a+b-s,b)
        return (0,L-s)
    def arc(pos):
        x,y=pos
        if y==0:return x
        if x==a:return a+y
        if y==b:return 2*a+b-x
        return L-y
    def circle(s):return (L*cos(2*pi*s/L)/(2*pi),L*sin(2*pi*s/L)/(2*pi))
    def distance(u,v):
        x=abs(u[0]-v[0]);return hypot(min(x,L-x),u[1]-v[1])
    def chord(u,v,f):
        x,y=f(u[0]);z,w=f(v[0]);return hypot(x-z,y-w,u[1]-v[1])
    P=[(L*r.random(),L*r.random()) for _ in range(N)]
    Q=[(arc(edge(s)),w) for s,w in P]
    pairs=list(combinations(range(N),2))
    diff=max(abs(distance(P[i],P[j])-distance(Q[i],Q[j])) for i,j in pairs)
    rel=sqrt(sum((chord(P[i],P[j],circle)-chord(P[i],P[j],edge))**2 for i,j in pairs)/sum(chord(P[i],P[j],circle)**2 for i,j in pairs))
    return dict(max_intrinsic=diff,extrinsic_change=rel)
controls=[embedding(seed) for seed in range(2076,2106)]
print(max(x['max_intrinsic'] for x in controls),median(x['extrinsic_change'] for x in controls))
assert max(x['max_intrinsic'] for x in controls)<1e-13
assert all(x['summary']['wrap']==0 for x in rows if x['summary']['kind']!='global')
Path(__file__).with_name('results.json').write_text(json.dumps(dict(rows=rows,embedding=controls),indent=2)+'\n')

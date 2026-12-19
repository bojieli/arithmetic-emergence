from pathlib import Path
from math import log,log2,fsum
import random,json
from itertools import product
from collections import Counter
m,p,q=10,5,9
def make(kind):
    n=1 if kind=='quotient' else p
    pts=list(product(range(m),range(m),range(q),range(n)))
    idx={v:i for i,v in enumerate(pts)}
    def f(x,y):
        if kind=='area':return x
        if kind=='quadratic':return x*x
        if kind=='carry':return int(y==m-1)
        return 0
    graph=[]
    for x,y,w,z in pts:
        graph.append([idx[(x+t)%m,y,w,z] for t in (-1,1)]+
          [idx[x,(y-1)%m,w,(z-f(x,(y-1)%m))%n],idx[x,(y+1)%m,w,(z+f(x,y))%n]]+
          [idx[x,y,(w+t)%q,z] for t in (-1,1)])
    return idx,graph
graphs={k:make(k) for k in ['area','carry','quadratic','quotient']}
def bfs(g):
    visited={0:0};front=[0];S=[1]
    for t in range(len(g)):
        nxt={j for i in front for j in g[i] if j not in visited}
        if not nxt:break
        visited.update({j:t+1 for j in nxt});front=nxt;S.append(len(visited))
    assert len(visited)==len(g)
    return visited,S
distances={k:bfs(g) for k,(_,g) in graphs.items()}
def compare(kind):
    d,s=distances[kind]
    qd=distances['quotient'][0]
    deviations=Counter(d[i]-qd[i//p] for i in d)
    assert all(min(d[p*i+z] for z in range(p))==v for i,v in qd.items())
    _,g=graphs[kind]
    zchange=Counter()
    match=0
    for a,b in product(range(p),repeat=2):
        j=0
        for direction,l in [(1,a),(3,b),(0,a),(2,b)]:
            for _ in range(l):j=g[j][direction]
        assert j<p
        zchange[j]+=1
        match+=j==a*b%p
    return dict(volume=s,offset=deviations,diameter=len(s)-1,matching=match,residues=zchange)
geo={k:compare(k) for k in ['area','carry','quadratic']}
geo['quotient']=distances['quotient'][1]
print(geo)
def evolve(kind,amp,mode,nonlinear=True):
    idx,g=graphs[kind];n=len(g)//900
    u=[0.]*len(g);prev=u.copy()
    rng=random.Random(9431)
    if mode=='tag':u[0]=amp
    if mode=='uniform':u[:n]=[amp]*n
    if mode=='random':
        for i in range(0,len(g),n):
            u[i:i+n]=[amp*rng.uniform(-1,1)]*n
            prev[i:i+n]=[amp*rng.uniform(-1,1)]*n
    traces=[];hit={}
    for t in range(33):
        mean=[fsum(u[i:i+n])/n for i in range(0,len(g),n)]
        traces.append(mean)
        for j,v in enumerate(mean):
            if v and j not in hit:hit[j]=t
        nxt=[1.72*x-prev[i]+.04*sum(u[j] for j in g[i])+(.004*x*log(x*x) if nonlinear and x else 0.) for i,x in enumerate(u)]
        prev,u=u,nxt
    if mode!='random':assert hit==distances['quotient'][0]
    return traces
records=[]
for a in (.1,1.,3.):
    for mode,nl in [('uniform',True),('random',True),('tag',True),('tag',False)]:
        h=evolve('area',a,mode,nl);c=evolve('carry',a,mode,nl);sq=evolve('quadratic',a,mode,nl)
        sqdif=max(abs(x-y) for u,v in zip(h,sq) for x,y in zip(u,v))
        dif=[max(abs(x-y) for x,y in zip(v,w)) for v,w in zip(h,c)]
        if mode!='tag':
            b=evolve('quotient',a,mode,nl)
            err=max(abs(x-y) for v,w in zip(h,b) for x,y in zip(v,w))
            assert max(dif)==sqdif==0 and err<1.e-12
        else:err=None
        j=graphs['quotient'][0][1,1,0,0]
        delta=c[3][j]-h[3][j]
        if mode=='tag':
            assert abs(delta-(.016*.04**2*a*log(2)/p if nl else 0))<1e-14
            if not nl: assert max(dif)<1.e-12
        records.append(dict(amplitude=a,mode=mode,nonlinear=nl,error=err,quadratic_diff=sqdif,max_diff=max(dif),delta=delta,trace=dif))
        print(a,mode,nl,max(dif),delta)
def B(R,period):
    # Projected Manhattan ball or lifted signed-area intervals.
    if period==1:return [1+2*t*(t+1) for t in range(R+1)]
    V=[0]*(R+1)
    for n in range(R+1):
        for x in range(n//2+1):
            y=n-x
            mult=(1 if x==y else 2)*(1 if x==0 else 2)*(1 if y==0 else 2)
            for r in range(n,R+1):
                s=n+(r-n)//2
                i=min(s-y,max(x,s//2))
                V[r]+=mult*min(period,2*i*(s-i)-x*y+1)
    return V
scaling=[]
M=655360;R=256
for period in [1,5,M]:
    v=B(R,period)
    for side in [9,M]:
        def vol(r):
            return v[r]+sum(v[r-abs(i)] for i in range(-min(r,side//2),1+min(r,side//2)) if i)
        row=dict(p=period,m=M,q=side,volumes=[vol(r) for r in [8,16,32,64,128,256]],slopes=[log2(vol(2*r)/vol(r)) for r in [8,16,32,64,128]])
        print(row)
        scaling.append(row)
Path(__file__).with_name('results.json').write_text(json.dumps(dict(geometry=geo,wave=records,scaling=scaling),indent=2)+'\n')

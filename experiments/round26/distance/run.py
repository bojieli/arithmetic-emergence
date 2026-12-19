"""Exact scalar propagation on finite Heisenberg quotients. Standard library."""
from collections import deque,defaultdict
from itertools import product
from pathlib import Path
import json,random

Q=16
M=8
def bfs():
    origin=(0,0,0)
    todo=deque([origin])
    d={origin:0}
    count={origin:1}
    signed={origin:1}
    while todo:
        p=todo.popleft()
        x,y,z=p
        for a,b in ((1,0),(-1,0),(0,1),(0,-1)):
            winding,c=divmod(z+x*b,M)
            v=((x+a)%Q,(y+b)%Q,c)
            if v not in d:
                d[v]=d[p]+1
                count[v]=signed[v]=0
                todo.append(v)
            if d[v]==d[p]+1:
                count[v]+=count[p]
                signed[v]+=signed[p]*(-1 if winding%2 else 1)
    return d,count,signed

def evolve(T):
    # Evolve periodically on the double cover. No signed edges in the solver.
    P=2*M
    def index(x,y,z):return ((x%Q)*Q+y%Q)*P+z%P
    sites=list(product(range(Q),range(Q),range(P)))
    n=len(sites)
    neighbors=[(index(x+1,y,z),index(x-1,y,z),index(x,y+1,z+x),index(x,y-1,z-x)) for x,y,z in sites]
    # Quotient by the stable color partition to accelerate exact Lanczos.
    colors=[1]+[0]*(n-1)
    while True:
        classes={}
        new=[]
        for i,ns in enumerate(neighbors):
            key=colors[i],tuple(sorted(colors[j] for j in ns))
            new.append(classes.setdefault(key,len(classes)))
        if new==colors:break
        colors=new
    from math import gcd
    adj=[None]*len(classes)
    sizes=[0]*len(classes)
    for j,c in enumerate(colors):
        adj[c]=[colors[k] for k in neighbors[j]]
        sizes[c]+=1
    def dot(v,w):
        return sum(a*b*n for a,b,n in zip(v,w,sizes))
    v=[int(j==colors[0]) for j in range(len(classes))]
    w=[0]*len(v)
    silent={p for p in sites if p[2]<M}
    rank=0
    while any(v):
        rank+=1
        silent={p for p in silent if v[colors[index(*p)]]==v[colors[index(*p)+M]]}
        av=[v[a]+v[b]+v[c]+v[d] for a,b,c,d in adj]
        assert dot(av,v)==0 # bipartite
        if rank>1:
            num,den=dot(av,w),dot(w,w)
            av=[a*den-b*num for a,b in zip(av,w)]
        divisor=gcd(*av) or 1
        w,v=v,[a//divisor for a in av]
        assert rank<=len(classes)
    prev=[0]*n
    u=[1]+[0]*(n-1)
    traces={p:([],[]) for p in sites if p[2]<M}
    for t in range(T+1):
        for p,(even,odd) in traces.items():
            j=index(*p)
            even.append(u[j]+u[j+M])
            odd.append(u[j]-u[j+M])
        prev,u=u,[4*u[i]+u[a]+u[b]+u[c]+u[d]-16*prev[i] for i,(a,b,c,d) in enumerate(neighbors)]
    return traces,silent,rank

def orbit(p):
    # quarter turns (X,Y)->(Y,-X) and y reflection
    x,y,z=p
    out=[]
    for _ in range(4):
        out.extend([(x%Q,y%Q,z%M),(x%Q,-y%Q,-z%M)])
        x,y,z=-y,x,z-x*y
    return min(out)

def predict(rows,field,key):
    train=defaultdict(list)
    for row in rows:
        if not row['test']:train[key(row)].append(row[field])
    errors=[]
    for row in rows:
        k=key(row)
        if row['test'] and k in train:
            vals=sorted(train[k])
            errors.append(abs(row[field]-vals[len(vals)//2]))
    return dict(n=len(errors),mae=sum(errors)/len(errors),hits=errors.count(0))

def main():
    d,count,signed=bfs()
    T=64
    traces,silent,rank=evolve(T)
    assert len(traces)==len(d)==Q*Q*M
    rng=random.Random(828)
    groups=defaultdict(set)
    for p in d:
        if d[p]:groups[d[p]].add(orbit(p))
    test=set()
    for shell in groups.values():
        keys=sorted(shell)
        rng.shuffle(keys)
        test.update(keys[:round(.35*len(keys))])
    out=dict(krylov_rank=rank,proven_silent=len(silent),T=T,diameter=max(d.values()),orbits=sum(map(len,groups.values())),heldout_orbits=len(test))
    for mode,book,title in [(0,count,'periodic'),(1,signed,'antiperiodic')]:
        rows=[]
        for p,v in traces.items():
            if not d[p]:continue
            a=v[mode]
            h=d[p]
            assert all(u==0 for u in a[:h]) and a[h]==book[p]
            def first(k):return next((t for t,u in enumerate(a) if k*abs(u)>=4**t),T+1)
            def peak(t):return abs(a[t])*4**(T-t)
            t=max(range(T+1),key=peak)
            front=next((i for i,u in enumerate(a) if u),T+1)
            row=dict(site=p,d=h,paths=count[p],signed=signed[p],front=front,
                     low=first(1000),high=first(200),peak=t if peak(t) else T+1,
                     test=orbit(p) in test)
            if mode and p in silent:assert front>T
            rows.append(row)
        examples=[]
        for i in range(1,out['diameter']+1):
            shell=[r for r in rows if r['d']==i and r['test'] and r['high']<=T]
            if shell:
                a=min(shell,key=lambda r:r['high'])
                b=max(shell,key=lambda r:r['high'])
                examples.append((b['high']-a['high'],a,b))
        def score(field):
            return dict(censored=sum(r[field]>T for r in rows),
                by_distance=predict(rows,field,lambda r:r['d']),
                by_distance_and_null=predict(rows,field,lambda r:(r['d'],mode and r['signed']==0)))
        out[title]=dict(n=len(rows),test_n=sum(r['test'] for r in rows),
            at_distance=sum(r['front']==r['d'] for r in rows),
            delayed=sum(r['d']<r['front']<=T for r in rows),
            scores={f:score(f) for f in ('front','low','high','peak')},
            largest_heldout_spread=max(examples,key=lambda q:q[0]),
            central=next(r for r in rows if r['site']==(0,0,M//2)),
            delayed_example=next((r for r in rows if r['d']<r['front']<=T),None))
    assert out['periodic']['at_distance']==Q*Q*M-1 and out['antiperiodic']['central']['front']==T+1
    assert len(silent)==out['antiperiodic']['scores']['front']['censored']
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()

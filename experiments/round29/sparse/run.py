"""Sparse timing on finite Heisenberg quotients. Standard library."""
from collections import deque, Counter
from itertools import product
from pathlib import Path
import random,json
Q,M=16,8
sites=list(product(range(Q),range(Q),range(M)))
N=len(sites)
def idx(x,y,z):return (x%Q*Q+y%Q)*M+z%M
def graph(k,c,b):
    def link(x,y,z):
        return idx(x,y,z+c*(x//Q)+b*(y//Q))
    return [[link(x+1,y,z),link(x-1,y,z),link(x,y+1,z+k*x),link(x,y-1,z-k*x)] for x,y,z in sites]
def bfs(adj,s):
    d=[-1]*len(adj)
    d[s]=0
    todo=deque([s])
    while todo:
        i=todo.popleft()
        for j in adj[i]:
            if d[j]==-1:
                d[j]=d[i]+1
                todo.append(j)
    return d
MODELS=[(1,0,0),(1,0,1),(1,1,1),(2,0,1),(2,1,1),(2,1,2),(2,1,3),(4,0,1),(4,1,1),(4,1,2),(4,1,3),(4,1,4),(0,0,1),(0,1,1),(0,1,2),(0,1,3),(0,1,4)]
def switch():
    A=graph(1,0,0)
    B=[v[:] for v in A]
    x,y=idx(0,0,0),idx(3,0,0)
    u,v=A[x][2],A[y][2]
    for i,j,k in [(x,u,y),(u,x,v),(y,v,x),(v,y,u)]:
        B[i].remove(j)
        B[i].append(k)
    def check(G):
        assert all(len(set(ns))==4 and all(i in G[j] and (sum(sites[i][:2])-sum(sites[j][:2]))%2==1 for j in ns) for i,ns in enumerate(G))
        assert min(bfs(G,0))==0
        return sum(1 for i,ns in enumerate(G) for j in ns for k in G[j] if k!=i for w in G[k] if w!=j and w in ns)//8
    d=bfs(A,0)
    def orig(s,t):
        a,b,c=sites[s]
        i,j,k=sites[t]
        return d[idx(i-a,j-b,k-c-a*(j-b))]
    valid=[]
    for s in range(N):
        if s in (x,y,u,v):continue
        # Only changed endpoints may violate the distance-gradient/predecessor test.
        if all(all(abs(orig(s,t)-orig(s,j))==1 for j in B[t]) and any(orig(s,t)>orig(s,j) for j in B[t]) for t in (x,y,u,v)):
            valid.append(s)
    assert all(bfs(A,s)==bfs(B,s) for s in valid[:16])
    return dict(removed=[[x,u],[y,v]],added=[[x,y],[u,v]],cycles=[check(A),check(B)],valid=len(valid),ports=valid[:16])
def study(P,layouts=24):
    rows={}
    H=len(MODELS)
    for seed in range(layouts):
        rng=random.Random(seed+678)
        ports=rng.sample(range(N),P)
        unseen=[i for i in range(N) if i not in ports]
        held=[rng.sample(unseen,2) for _ in range(512)]
        def distance(m,i,j):
            a,b,c=sites[i]
            x,y,z=sites[j]
            k,r,s=MODELS[m]
            return BOOK[m][idx(x-a,y-b,z-c-k*a*(y-b)+r*((x-a)//Q)+s*((y-b)//Q))]
        expected=[[[distance(m,i,j) for j in ports] for i in ports] for m in range(H)]
        validation=[tuple(distance(m,i,j) for i,j in held) for m in range(H)]
        if seed==0:
            for m in range(H):
                A=graph(*MODELS[m])
                for p,row in zip(ports,expected[m]):
                    ds=bfs(A,p)
                    assert row==[ds[j] for j in ports]
        error={(m,n):sum(i!=j for i,j in zip(validation[m],validation[n])) for m in range(H) for n in range(H)}
        cache={}
        def choose(models,remaining):
            key=models,remaining
            if key not in cache:
                def collision(i):
                    blocks=Counter(tuple(expected[m][i]) for m in models)
                    return sum(x*x for x in blocks.values())
                cache[key]=min(remaining,key=collision)
            return cache[key]
        for truth in range(H):
            for label,erase,noise in [('exact',0,0),('missing',.25,0),('jitter',.25,1)]:
                obs=[[None if rng.random()<erase else a+rng.gauss(0,noise) for a in row] for row in expected[truth]]
                order=rng.sample(range(H),H)
                random_order=rng.sample(range(P),P)
                for adaptive in (False,True):
                    left=tuple(range(P))
                    losses=[0]*H
                    active=tuple(range(H))
                    for tick in range(1,min(P,8)+1):
                        i=choose(active,left) if adaptive else random_order[tick-1]
                        left=tuple(j for j in left if j!=i)
                        for m in range(H):
                            losses[m]+=sum((a-b)**2 for j,(a,b) in enumerate(zip(obs[i],expected[m][i])) if a is not None and i!=j)
                        best=min(order,key=losses.__getitem__)
                        active=tuple(m for m,v in enumerate(losses) if v<=losses[best]+4*noise**2)
                        if tick in [1,2,4,8]:
                            key=label,adaptive,tick
                            r=rows.setdefault(key,dict(setting=label,adaptive=adaptive,launches=tick,trials=0,correct=0,unique_exact=0 if not noise else None,held_errors=0,held_pairs=0))
                            r['trials']+=1
                            r['correct']+=truth==best
                            if not noise:r['unique_exact']+=len(active)==1
                            r['held_errors']+=error[truth,best]
                            r['held_pairs']+=len(held)
    return list(rows.values())

def anonymous(size):
    # Uniform detectors without replacement, anonymous one-source data.
    from math import comb
    hist=[Counter(row[1:]) for row in BOOK]
    rng=random.Random(995+size)
    hits=unique=trials=0
    for truth,row in enumerate(BOOK):
        for _ in range(80):
            sample=Counter(rng.sample(row[1:],size-1))
            def likelihood(h):
                p=1
                for k,n in sample.items():p*=comb(h[k],n)
                return p
            weights=[likelihood(h) for h in hist]
            assert weights[truth]>0
            winners=[i for i,w in enumerate(weights) if w==max(weights)]
            hits+=rng.choice(winners)==truth
            unique+=sum(w>0 for w in weights)==1
            trials+=1
    return dict(ports=size,trials=trials,hits=hits,unique=unique)

if __name__=='__main__':
    BOOK=[bfs(graph(*m),0) for m in MODELS]
    assert all(min(d)==0 for d in BOOK)
    histograms=[sorted(Counter(d).items()) for d in BOOK]
    assert len({tuple(h) for h in histograms})==len(MODELS)
    result=dict(anonymous=[anonymous(p) for p in [4,8,16,64,256,1024,2048]],models=MODELS,histograms=histograms,hidden_switch=switch(),
                trials={P:study(P) for P in [4,8,16]})
    Path(__file__).with_name('results.json').write_text(json.dumps(result,indent=2)+'\n')

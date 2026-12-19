"""Infer oriented generators from one-tick impulse responses only."""
from itertools import product
from random import Random
from collections import Counter,deque
from pathlib import Path
import json
class Reject(Exception):pass
def check(a):
    if not a:raise Reject
def generate(q,m,seed,broken=False):
    points=list(product(range(q),range(q),range(m)))
    rng=Random(seed)
    rng.shuffle(points)
    J={p:i for i,p in enumerate(points)}
    T=[(J[((x+1)%q,y,z)],J[(x,(y+1)%q,(z+x)%m)],J[((x-1)%q,y,z)],J[(x,(y-1)%q,(z-x)%m)]) for x,y,z in points]
    impulses=[{j:.25 for j in row} for row in T]
    if broken:
        a=0;b,c=T[a][0],J[(points[a][0],points[a][1],(points[a][2]+1)%m)]
        d=T[c][0]
        for i,j,k in [(a,b,d),(b,a,c),(c,d,b),(d,c,a)]:
            del impulses[i][j];impulses[i][k]=.25
    return [tuple(sorted(r)) for r in impulses],T
def decode(G):
    check(all(len(r)==4 and all(i in G[j] for j in r) for i,r in enumerate(G)))
    def signatures(root):
        # Record all paths of length four without immediate reversal by midpoint.
        mids={}
        for a in G[root]:
            for b in G[a]:
                if b==root:continue
                for c in G[b]:
                    if c==a:continue
                    for d in G[c]:
                        if d==b:continue
                        check(d!=root)
                        mids.setdefault(d,[]).append((a,b,c))
        count=Counter()
        for paths in mids.values():
            for u in paths:
                for v in paths:
                    if u==v:continue
                    check(len(set(u+v))==6)
                    count[(u[0],v[0])]+=1
                    count[(u[1],u[0],v[0])]+=1
        return count
    T=[None]*len(G)
    def orient(x,first,prior):
        counts=signatures(x)
        check(sorted(counts[a,b] for a in G[x] for b in G[x] if a!=b)==[2]*4+[7]*8)
        def opp(a):
            b=[b for b in G[x] if counts[a,b]==2]
            check(len(b)==1)
            return b[0]
        if first:
            i=G[x][0];k=opp(i);j=next(y for y in G[x] if y not in (i,k))
            return i,j,k,opp(j)
        parent,d=prior
        # parent -> x direction d. Forward is opposite the reverse.
        ans=[None]*4
        ans[d]=opp(parent);ans[(d+2)%4]=parent
        for t in [(d+1)%4,(d+3)%4]:
            other=T[parent][t]
            choices=[b for b in G[x] if b!=parent and counts[other,parent,b]==5]
            check(len(choices)==1)
            ans[t]=choices[0]
        check(set(ans)==set(G[x]))
        return tuple(ans)
    T[0]=orient(0,True,None);Q=deque([0])
    while Q:
        i=Q.popleft()
        for d,j in enumerate(T[i]):
            if T[j] is None:
                T[j]=orient(j,False,(i,d));Q.append(j)
            check(T[j][(d+2)%4]==i)
    check(all(T))
    return T
def verify(T):
    n=len(T)
    def step(x,d):return T[x][d]
    def path(x,p):
        for d in p:x=T[x][d]
        return x
    Z=[path(x,(0,1,2,3)) for x in range(n)]
    check(all(Z[step(x,d)]==step(Z[x],d) for x in range(n) for d in range(4)))
    m=1;i=Z[0]
    while i:m+=1;i=Z[i]
    assert m>1
    for x in range(n):
        p=x
        for j in range(1,m+1):
            p=Z[p]
            assert (p==x)==(j==m)
    def seq(t,d):return [d if t>=0 else d+2]*abs(t)
    tests=0
    for base in (0,n//4,n//2,n-1):
        vals=[base]
        for _ in range(m-1):vals.append(Z[vals[-1]])
        for a,b in product(range(-12,13),repeat=2):
            dest=path(base,seq(a,0)+seq(b,1)+seq(-a,0)+seq(-b,1))
            assert dest==vals[(a*b)%m];tests+=1
    return m,tests
rows=[]
for q,m,bad in [(9,9,False),(10,5,False),(11,11,False),(12,6,False),(12,12,False),(9,1,False),(12,4,False),(9,9,True),(8,8,False)]:
    for seed in (123,789,1001):
        G,truth=generate(q,m,seed,bad)
        row=dict(q=q,m=m,rewired=bad,seed=seed,sites=len(G))
        try:
            T=decode(G)
            guess,k=verify(T)
            pi=[truth[0].index(j) for j in T[0]]
            assert all(tuple(r[d] for d in pi)==t for t,r in zip(T,truth))
            assert guess==m
            row.update(recovered=guess,tests=k,permutation=pi)
        except Reject:row.update(recovered=None)
        assert bool(row['recovered'])==(q>8 and m>4 and not bad)
        rows.append(row)
    print(row)
Path('results.json').write_text(json.dumps(dict(rows=rows,signatures=__import__("counts").check_signatures()),indent=2)+'\n')

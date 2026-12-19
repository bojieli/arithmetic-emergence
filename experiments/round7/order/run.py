"""Unlabeled directed events, complete slabs. Standard library only."""
from itertools import product
from random import Random
from collections import Counter,deque
from pathlib import Path
import json
class Reject(Exception):pass
def check(a):
    if not a:raise Reject
def generate(a,b,c,p,seed,control):
    points=list(product(range(a),range(b),range(c),range(p)))
    J={s:i for i,s in enumerate(points)}
    def steps(x,y,w,z):
        u=x if control!='flat' else 0
        return (J[(x+1)%a,y,w,z],J[x,(y+1)%b,w,(z+u)%p],J[(x-1)%a,y,w,z],
                J[x,(y-1)%b,w,(z-u)%p],J[x,y,(w+1)%c,z],J[x,y,(w-1)%c,z])
    T=[steps(*s) for s in points]
    n=len(T)
    ids=list(range(n*4))
    Random(seed).shuffle(ids)
    G=[set() for _ in ids]
    for t in range(3):
        for i,row in enumerate(T):
            G[ids[t*n+i]]={ids[(t+1)*n+j] for j in (i,*row)}
    x,y=ids[0],ids[n]
    if control=='swap':
        u,v=ids[1],ids[n+1]
        G[x].remove(y);G[x].add(v)
        G[u].remove(v);G[u].add(y)
    if control=='reverse':
        G[x].remove(y);G[y].add(x)
    if control=='missing':
        G[x].remove(y)
    return G,ids,T

def recover(G):
    # Rank by distance from the set of minima.
    parents=[set() for _ in G]
    for x,S in enumerate(G):
        for y in S:parents[y].add(x)
    layers=[[i for i,S in enumerate(parents) if not S]]
    seen=set(layers[0])
    while any(G[i] for i in layers[-1]):
        nxt=set().union(*(G[i] for i in layers[-1]))
        check(not seen.intersection(nxt) and len(nxt)==len(layers[0]))
        check(all(len(G[i])==7 for i in layers[-1]) and all(len(parents[i])==7 for i in nxt))
        layers.append(sorted(nxt));seen.update(nxt)
    check(len(seen)==len(G) and len(layers)>1)
    idx={x:i for i,x in enumerate(layers[0])}
    for t,L in enumerate(layers[:-1]):
        raw={}
        for x in L:
            # Count other sources per pair of daughters.
            val={y:sum(len(G[x]&G[z])-1 for z in parents[y] if z!=x) for y in G[x]}
            check(sorted(val.values())==[3]*4+[5]*2+[6])
            v=next(y for y in val if val[y]==6)
            check(v not in idx)
            idx[v]=idx[x];raw[idx[x]]=val
        edges=[tuple(frozenset(idx[y] for y in raw[i] if raw[i][y]==k) for k in (3,5))
               for i in range(len(L))]
        if t: check(edges==base)
        else: base=edges
    return layers,idx,base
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
def extend(edges):
    H,W=zip(*edges)
    check(all(i in edges[j][k] for i,row in enumerate(edges) for k,S in enumerate(row) for j in S))
    def component(u):
        Q=[u];seen={u}
        for i in Q:
            for j in H[i]-seen:
                Q.append(j);seen.add(j)
        return Q
    B=component(0);index={i:j for j,i in enumerate(B)}
    orient=decode([tuple(sorted(index[j] for j in H[i])) for i in B])
    T=[[B[j] for j in orient[index[i]]] if i in index else None for i in range(len(edges))]
    nextB=set(component(min(W[0])))
    prev={}
    for _ in range(len(edges)//len(B)):
        def one(S):
            check(len(S)==1)
            return next(iter(S))
        f={i:one(W[i]&nextB if not prev else W[i]-{prev[i]}) for i in B}
        check(len(set(f.values()))==len(B))
        for i,j in f.items():
            new=[f[k] for k in T[i][:4]]
            check(set(new)==H[j] and (T[j] is None or T[j][:4]==new))
            T[j]=new
            T[i].extend((j,one(W[i]-{j})))
        prev={j:i for i,j in f.items()};B=list(prev)
    # Last projection replaces the first frame. Restore its W links.
    for i in B:T[i].extend((one(W[i]-{prev[i]}),prev[i]))
    check(all(r and len(r)==6 for r in T))
    check(all(T[r[d]][(d+2)%4 if d<4 else 9-d]==i for i,r in enumerate(T) for d in range(6)))
    return T
def verify(T):
    n=len(T)
    def step(x,d):return T[x][d]
    def path(x,p):
        for d in p:x=T[x][d]
        return x
    Z=[path(x,(0,1,2,3)) for x in range(n)]
    check(all(Z[step(x,d)]==step(Z[x],d) for x in range(n) for d in range(6)))
    m=1;i=Z[0]
    while i:m+=1;i=Z[i]
    check(m>4)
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
def main():
    rows=[]
    for a,b,c,p,bad in [(9,9,9,9,''),(10,15,10,5,''),(12,12,12,6,''),(11,11,11,11,''),
                         (9,9,9,9,'reverse'),(9,9,9,9,'swap'),(9,9,9,9,'missing'),
                         (10,10,10,5,'flat'),(12,12,12,4,'')]:
        for seed in (733,231):
            G,ids,truth=generate(a,b,c,p,seed,bad)
            n=len(truth)
            row=dict(lengths=[a,b,c],p=p,control=bad,seed=seed,sites=n)
            try:
                layers,idx,edges=recover(G)
                T=extend(edges)
                guess,tests=verify(T)
                assert guess==p
                assert all(set(L)==set(ids[t*n:(t+1)*n]) for t,L in enumerate(layers))
                M=[idx[x] for x in ids[:n]]
                assert all(idx[x]==M[i%n] for i,x in enumerate(ids))
                pi=[[M[k] for k in truth[0]].index(j) for j in T[M[0]]]
                assert all(T[M[i]]==[M[r[d]] for d in pi] for i,r in enumerate(truth))
                row.update(period=guess,rectangles=tests,frame=pi)
            except Reject:row.update(period=None)
            assert bool(row['period'])==(not bad and p>4)
            rows.append(row);print(row,flush=True)
    Path('results.json').write_text(json.dumps(dict(rows=rows),indent=2)+'\n')
if __name__=='__main__':main()

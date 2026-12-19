"""Stress test in varying dimensions. Independent nested-list implementation."""
from itertools import permutations,product
from math import gcd,prod
from random import Random
from pathlib import Path
import json
if not __debug__:raise RuntimeError('Enable assertions')
def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]
def T(n,i,j,x):
    z=eye(n);z[i][j]=x;return z
def factors(q):
    for p in range(2,q+1):
        if q%p==0:
            r=1
            while q%p==0:r*=p;q//=p
            yield p,r
def mul(q,*matrices):
    z=matrices[0]
    for M in matrices[1:]:
        cols=list(zip(*M))
        z=[[sum(a*b for a,b in zip(row,col))%q for col in cols] for row in z]
    return z
def reach(n,gs,p):
    s=0
    while True:
        t=max([s]+[i for g in gs for i in range(s+1,n) if any(x%p for x in g[i][:s+1])])
        if t==s:return s==n-1
        s=t
def inverse_by_word(n,q,a):
    # small group powers by CRT Gauss elimination for each prime power
    res=[[0]*n for _ in range(n)]
    for p,r in factors(q):
        m=[x+y for x,y in zip(a,eye(n))]
        for k in range(n):
            j=next(j for j in range(k,n) if m[j][k]%p)
            m[j],m[k]=m[k],m[j]
            t=pow(m[k][k],-1,r)
            m[k]=[x*t%r for x in m[k]]
            for j in range(n):
                if j!=k:m[j]=[(x-m[j][k]*y)%r for x,y in zip(m[j],m[k])]
        h=q//r*pow(q//r,-1,r)
        res=[[(x+h*y)%q for x,y in zip(row,z[n:])] for row,z in zip(res,m)]
    assert mul(q,a,res)==eye(n)
    return res
def witness(q,n,gates,p):
    # Maintain independent first columns and the words that realize them.
    basis={};active=[eye(n)]
    for depth in range(n):
        fresh=[]
        for w in active:
            v=[row[0]%p for row in w]
            if v[-1]:return w,depth
            for j,b in sorted(basis.items()):v=[(x-v[j]*y)%p for x,y in zip(v,b)]
            if any(v):
                k=next(i for i,x in enumerate(v) if x)
                basis[k]=[x*pow(v[k],-1,p)%p for x in v];fresh.append(w)
        active=[mul(q,g,w) for g in gates for w in fresh]
    return None,None
def trial(n,q,gs,rng):
    D=n-1
    gates=gs+[T(n,i,j,1) for i in range(n) for j in range(i+1,n)]
    A=eye(n);B=eye(n);depth=0
    for p,r in factors(q):
        w,d=witness(q,n,gates,p)
        assert bool(w)==reach(n,gs,p)
        if w is None:return -1
        depth=max(depth,d)
        h=q//r*pow(q//r,-1,r)%q
        t=pow(w[D][0],-1,r)
        for i in range(D):w=mul(q,T(n,i,D,-w[i][0]*t),w)
        def inverse(x):return inverse_by_word(n,q,x)
        def comm(x,y):return mul(q,x,y,inverse(x),inverse(y))
        def lower(j):
            L=eye(n)
            for k in range(1,n):L[0][k]=h*w[j][k]*t%q
            z=mul(q,w,L,inverse(w));assert z==T(n,D,j,h)
            return z
        A=mul(q,A,T(n,1,D,h),inverse(lower(1)),T(n,1,D,h))
        y=comm(T(n,1,D,1),lower(0))
        B=mul(q,B,y,T(n,0,1,-h),y)
    Ai,Bi=inverse(A),inverse(B)
    def C(x):return T(n,0,D,x%q)
    def gate(x,y):return comm(mul(q,A,x,Ai),mul(q,B,y,Bi))
    for _ in range(3):
        a,b,c=[rng.randrange(q) for i in range(3)]
        assert gate(gate(C(a),C(b)),C(c))==C(a*b*c)
    return depth
def main():
    rng=Random(20261213);results=[]
    for n in [3,4,5,6]:
        for q in [2,6,8,15,30]:
            examples=[]
            examples.append([T(n,i+1,i,1) for i in range(n-1)])
            examples.append([T(n,n-1,0,2),T(n,n-1,0,3)])
            examples.append([T(n,n-1,0,6)])
            for _ in range(20):
                gs=[]
                for i in range(1+rng.randrange(3)):
                    g=eye(n)
                    for j in range(rng.randrange(1,4*n)):
                        a,b=rng.sample(range(n),2);g=mul(q,g,T(n,a,b,rng.randrange(q)))
                    gs.append(g)
                examples.append(gs)
            depths=[trial(n,q,gs,rng) for gs in examples]
            assert depths[0]==n-1 and depths[1]==1 and depths[2]==-1
            results.append(dict(n=n,q=q,enabled=sum(x>=0 for x in depths),blocked=depths.count(-1),max_depth=max(depths)))
    (Path(__file__).parent/'dimensions.json').write_text(json.dumps(results,indent=2)+'\n')
    print(sum(x['enabled'] for x in results),sum(x['blocked'] for x in results))
main()

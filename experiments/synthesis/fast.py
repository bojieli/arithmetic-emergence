"""Exact validation. Standard library only, Python 3.10+."""
from itertools import product,permutations
from math import gcd
from random import Random
from collections import Counter,deque
import json,csv,pathlib
ROOT=pathlib.Path(__file__).resolve().parent
if not __debug__: raise RuntimeError("Enable assertions")
I=(1,0,0,0,1,0,0,0,1)
def E(i,j,v):
    a=list(I);a[3*i+j]=v;return tuple(a)
def mat(q,A,B):
    return tuple((A[i]*B[j]+A[i+1]*B[j+3]+A[i+2]*B[j+6])%q for i in (0,3,6) for j in (0,1,2))
def compose(q,*args):
    u=I
    for x in args:u=mat(q,u,x)
    return u
def det(A):
    a,b,c,d,e,f,g,h,i=A
    return a*(e*i-f*h)+b*(f*g-d*i)+c*(d*h-e*g)
def inv(q,A):
    a,b,c,d,e,f,g,h,i=A
    u=pow(det(A),-1,q)
    return tuple(x*u%q for x in (e*i-f*h,c*h-b*i,b*f-c*e,f*g-d*i,a*i-c*g,c*d-a*f,d*h-e*g,b*g-a*h,a*e-b*d))
def pair(q,A,B):
    return compose(q,A,B,inv(q,A),inv(q,B))
def conj(q,S,G):return compose(q,S,G,inv(q,S))
def encode(n):return E(0,2,n)
def factor(q):
    out=[];n=q
    for p in range(2,q+1):
        if n%p:continue
        r=1
        while n%p==0:r*=p;n//=p
        out.append((p,r))
    return out
def criterion(q,P):return gcd(q,P[6],P[7]*P[3])==1

# Offline compiler. Every fixed E13 is [E12,E23], fixed Eij(k) is a power.
# Build the two routing permutations using P,X,Y and inverses only.
def compile_routes(q,P):
    F=I;G=I
    for p,r in factor(q):
        h=(q//r)*pow(q//r,-1,r)%q
        R=P if P[6]%p else mat(q,P,P)
        c=R[6]
        if c%p==0:return None
        t=pow(c,-1,r)
        R=compose(q,E(0,2,-R[0]*t),E(1,2,-R[3]*t),R)
        def lower(j):
            L=compose(q,E(0,1,h*R[3*j+1]*t),E(0,2,h*R[3*j+2]*t))
            result=conj(q,R,L)
            assert result==E(2,j,h)
            return result
        e32=lower(1);e21=pair(q,E(1,2,1),lower(0))
        F=compose(q,F,E(1,2,h),inv(q,e32),E(1,2,h))
        G=compose(q,G,e21,E(0,1,-h),e21)
    return F,G

# Fixed circuit. Only group operations, no inspection of a,b.
def circuit(q,routes,U,V):
    F,G=routes
    return pair(q,conj(q,F,U),conj(q,G,V))
def grid(q):
    return list(product(range(q),repeat=3))
def action(q,A,v):
    x,y,z=v;return tuple((A[i]*x+A[i+1]*y+A[i+2]*z)%q for i in (0,3,6))
def orbit(q,P):
    # no determinant or criterion in this test; find a route from e1 to a vector with unit last coordinate
    generators=(E(0,1,1),E(1,2,1),P)
    todo=deque([(1,0,0)]);seen=set(todo)
    while todo:
        v=todo.popleft()
        if gcd(q,v[2])==1:return True
        for G in generators:
            w=action(q,G,v)
            if w not in seen:todo.append(w);seen.add(w)
    return False
def test_generators():
    rng=Random(5809);out=[]
    for q in (2,3,4,5,6,8,9,10,12,15,18,25,30):
        def draws():
            if q<=3:
                for P in product(range(q),repeat=9):
                    if det(P)%q:yield P
            else:
                n=0
                while n<96:
                    P=tuple(rng.randrange(q) for _ in range(9))
                    if gcd(q,det(P))==1:
                        yield P;n+=1
                for s in permutations(range(3)):
                    yield tuple(int(s[i]==j) for i,j in product(range(3),repeat=2))
        row=Counter(q=q,enabled=0,blocked=0,products=0,nested=0)
        for P in draws():
            possible=criterion(q,P)
            routes=compile_routes(q,P)
            assert (routes is not None)==possible
            if q<=6:assert possible==orbit(q,P)
            if not possible:
                row['blocked']+=1
                p=next(p for p,_ in factor(q) if P[6]%p==0 and (P[7]*P[3])%p==0)
                assert P[6]%p==0 and (P[3]%p==0 or P[7]%p==0)
                continue
            row['enabled']+=1
            tests=product(range(q),repeat=2) if q<=6 else [tuple(rng.randrange(q) for _ in range(2)) for i in range(30)]
            for a,b in tests:
                U,V=encode(a),encode(b)
                result=circuit(q,routes,U,V)
                assert result==encode(a*b%q)
                row['products']+=1
                c=rng.randrange(q);W=encode(c)
                nested=circuit(q,routes,mat(q,result,U),W)
                assert nested==encode(((a*b+a)*c)%q)
                row['nested']+=1
        out.append(dict(row))
    return out
def eval_laws():
    # Discover fixed routing by blind search. Only opaque permutations + unit provided.
    # Canonical coordinates are used by fixture and scorekeeper ONLY.
    def mul(A,B):return tuple(A[i] for i in B)
    def inverse(A):
        r=list(A)
        for i,v in enumerate(A):r[v]=i
        return tuple(r)
    def wrap(A,B):return mul(A,mul(B,inverse(A)))
    def comm(A,B):return mul(wrap(A,B),inverse(B))
    def discover(gates,unit):
        start=tuple(range(len(unit)));Q=deque([unit]);paths={unit:start}
        while Q:
            x=Q.popleft()
            for g in gates:
                y=wrap(g,x)
                if y not in paths:
                    paths[y]=mul(g,paths[x]);Q.append(y)
        eligible=[g for g in paths if mul(unit,g)==mul(g,unit)]
        for x in eligible:
            for y in eligible:
                # xy=unit*yx tested pointwise; short-circuit at first witness
                if all(x[y[i]]==unit[y[x[i]]] for i in range(len(x))):
                    return len(paths),(paths[x],paths[y])
        return len(paths),None
    rows=[]
    for q in [2,3,4,5,6,7]:
        rng=Random(2941+q)
        v=grid(q);rng.shuffle(v);index={p:i for i,p in enumerate(v)}
        def perm(A):return tuple(index[action(q,A,x)] for x in v)
        for s in permutations(range(3)):
            P=tuple(int(s[i]==j) for i,j in product(range(3),repeat=2))
            gates=[perm(A) for A in (P,E(0,1,1),E(1,2,1))]
            rng.shuffle(gates)
            size,res=discover(gates,perm(encode(1)))
            assert bool(res)==criterion(q,P)
            n=0
            if res:
                F,G=res
                def op(A,B):return comm(wrap(F,A),wrap(G,B))
                for a,b,c in product(range(q),repeat=3):
                    U,V,W=[perm(encode(i)) for i in (a,b,c)]
                    result=op(U,V)
                    assert result==perm(encode(a*b%q))
                    assert op(mul(result,U),W)==perm(encode((a*b+a)*c%q))
                    n+=1
            rows.append(dict(q=q,routing=''.join(str(i+1) for i in s),orbit=size,found=bool(res),triples=n))
    return rows

def exact_bound():
    out={}
    for p in (2,3,5,7,11,13):
        best=max(sum((a*b-u*a-v*b-c)%p==0 for a,b in product(range(p),repeat=2))
                 for u,v,c in product(range(p),repeat=3))
        assert best==2*p-1
        out[p]=best
    return out
if __name__=='__main__':
    ans=dict(compiler=test_generators(),blind=eval_laws(),affine=exact_bound())
    print(ans['compiler']);print(ans['blind'][-6:])
    (ROOT/'fast.json').write_text(json.dumps(ans,indent=2)+'\n')

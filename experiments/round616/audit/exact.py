from itertools import product
from collections import Counter
import sympy as s
def build(n):
    V=list(product(range(5),range(5),range(5),range(n)))
    def addr(i,j,k,l):return ((i%5*5+j%5)*5+k%5)*n+l%n
    edges=[[addr(i+u,j+v,k+i*v,l+w) for u,v,w in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))] for i,j,k,l in V]
    b=[int(i==0) for i in range(len(V))]
    K=[];indices=[];rref=[]
    while True:
        red=list(map(s.Integer,b))
        for i,col in zip(indices,rref):
            if red[i]:
                x=red[i]
                red=[a-x*t for a,t in zip(red,col)]
        if not any(red):break
        i=next(i for i,v in enumerate(red) if v)
        indices.append(i);rref.append([a/red[i] for a in red])
        K.append(b)
        b=[6*x-sum(b[j] for j in r) for x,r in zip(b,edges)]
    x=s.Symbol('x')
    R=s.Matrix([[k[i] for k in K] for i in indices])
    q=R.inv()*s.Matrix([b[i] for i in indices])
    assert s.Matrix(K).T*q==s.Matrix(b)
    poly=s.Poly(x**len(K)-sum(v*x**i for i,v in enumerate(q)),x)
    print(n,'minimal polynomial',poly.factor_list())
    return poly,s.Matrix(K).T
x=s.Symbol('x')
f=s.Poly(x**4-15*x**3+75*x**2-140*x+80,x,domain=s.QQ)
g=s.Poly(x**2-5*x+5,x,domain=s.QQ)
def proj(poly,K,h):
    assert poly.count_roots(0,1)==1 and poly.count_roots(1,s.Rational(6,5))==1 and poly.count_roots(s.Rational(6,5),s.Rational(3,2))==1
    assert f.count_roots(1,s.Rational(6,5))==1 and g.count_roots(s.Rational(6,5),s.Rational(3,2))==1
    assert h.is_irreducible
    seq=[]
    a=s.Poly(0,x,domain=s.QQ)
    for b in poly.all_coeffs():
        a=(a*x+b)%h
        seq.append(a)
    assert seq.pop().is_zero
    deriv=s.invert(poly.diff(),h)
    cols=[(t*deriv*K.rows)%h for t in reversed(seq)]
    return K*s.Matrix([[t.nth(i) for i in range(h.degree())] for t in cols])
def second(row):
    # (a+b sqrt(5))/8
    hist=Counter((8*a+20*b,-4*b) for a,b in row.tolist())
    assert len(hist)==48 and hist[128,0]==1
    opts=[(a,b) for a in range(9) for b in range(9-a) if (128-20*(a+b),4*(a-b)) in hist and (128-20*(a+b),4*(b-a)) in hist]
    print('second restriction cases',opts)
    assert {a+b for a,b in opts}=={0,1,5,6}
    # oscillation around 6. For 8(K2-6)=A+B√5, multiply by (√5-1)/2
    def step(x,y):
        a,b=y
        return ((5*b-a)/2-x[0], (a-b)/2-x[1])
    seqs=set()
    for a,b in product(hist,repeat=2):
        ar=[(u-48,v) for u,v in (a,b)]
        for j in range(3):ar.append(step(*ar[-2:]))
        seq=tuple((u+48,v) for u,v in ar)
        if all(h in hist for h in seq):
            assert (128,0) in seq or (108,4) in seq
            seqs.add(tuple(sorted(seq)))
    print('patterns around 6',sorted(seqs))
    assert hist[128,0]+hist[108,4]==3
def first(row):
    # multiplication by (sqrt5−1)/2 in the real quartic field
    d=s.Poly((15-4*x)**2-65,x,domain=s.QQ)*s.invert(s.Poly(32-8*x,x,domain=s.QQ),f)%f
    assert (d*d-5)%f==s.Poly(0,x,domain=s.QQ)
    print('sqrt5 polynomial',d)
    c=(d-1).mul_ground(s.Rational(1,2))
    def tup(p):return tuple(p.nth(i) for i in range(4))
    def T(v):return tuple(sum(v[j]*matrix[j][i] for j in range(4)) for i in range(4))
    matrix=[tup((c*x**j)%f) for j in range(4)]
    a=tuple(s.Integer(i==0) for i in range(4))
    hist=Counter(tuple(t) for t in (row/10).tolist())
    assert hist[a]==1 and (0,0,0,0) not in hist and (1,-s.Rational(1,4),0,0) in hist
    def orb(a,b):
        ar=[a,b]
        for _ in range(3):ar.append(tuple(x-y for x,y in zip(T(ar[-1]),ar[-2])))
        return tuple(ar)
    def real(a):return orb(a,tuple(v/2 for v in T(a)))
    hist-=Counter(real(a))
    seqs={orb(u,v) for u,v in product(hist,repeat=2) if all(t in hist for t in orb(u,v))}
    radii=[u for u in hist if real(u) in seqs]
    assert len(seqs)==25 and len(radii)==5
    allorbs={real(u)[j:]+real(u)[:j] for u in radii for j in range(5)}
    assert seqs==allorbs
    counts=[hist[u]//2 for u in radii]
    rebuilt=Counter()
    for n,u in zip(counts,radii):
        for _ in range(2*n):rebuilt.update(real(u))
        assert sum(v in radii for v in real(u))==1
    assert rebuilt==hist
    print('quartic radii with inverse counts',list(zip(radii,counts)))
    return radii,counts,c

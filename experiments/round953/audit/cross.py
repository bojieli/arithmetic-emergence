"""Integer replay on selected endpoints. Validate block and cut coverage."""
from fractions import Fraction as Q
from math import isqrt
from collections import Counter
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,'../../round942/front')
from scan import moves,T,idx,tourpath
vals=[81,169,324,484,841]
S=10**15
def root(z):
    x=isqrt(S*S*z.numerator//z.denominator)
    return Q(x,S),Q(x+1,S)
def determinant(q,t):
    # forward application of x_{i+1}=x_{i-1}+a_i x_i
    a,b,c,d=1,0,0,1
    X,Y,Z=0,0,0
    den=1
    u,v=t.numerator,t.denominator
    for j in q:
        c,d=c*v-u*a,d*v-u*b
        a*=v
        b*=v
        X=v*v*j*X+j*a*a+400*c*c
        Z=v*v*j*Z+j*b*b+400*d*d
        Y=v*v*j*Y+j*a*b+400*c*d
        a,b=a*(j*v)+400*u*c,b*(j*v)+400*u*d
        c*=j*v
        d*=j*v
        X*=j*v*v;Y*=j*v*v;Z*=j*v*v
        den*=j*v*v
    return Q(X*Z-Y*Y,den**4)
for v in range(125):
    assert np.array_equal(moves[moves[:,v]],moves[:,moves[v]])
    assert len(set(moves[v]))==125
B=np.rint(T[0]*400).astype(int)
assert all(sum(B==v)==25 for v in vals)
expected={125:25,251:125,501:125,502:125,1002:125}
groups={}
for line in open('list.txt'):
    n,j,d,e,*q=line.split()
    n,j=int(n),int(j);e=Q(e);q=list(map(int,q))
    if n in [251,501]:
        assert q==q[::-1] and q[n//2]==B[j]
        assert Counter(q[:n//2])==Counter({u:n//125*25//2 for u in vals})
    if n==125:assert Counter(q)==Counter(map(int,B))
    D=n*sum(Q(400,v) for v in q)
    assert abs(float(d)-float(D))<1e-15*float(D)
    groups.setdefault(n,[]).append(root(1/(D/(n*n))))
    if j==0 or (n,j)==(1002,82):
        for x in [e,Q(93,32),Q(3)]:
            r=determinant(q,x)/D
            assert r>1
            print('exact check',n,j,x,'relative excess bit lengths', (r-1).numerator.bit_length()-(r-1).denominator.bit_length())
for n,rows in groups.items():
    assert len(rows)==expected[n]
    lo,hi=map(max,zip(*rows))
    print('max harmonic',n,float(lo),float(hi))
    if n in (251,501):
        l=len(rows)/sum(1/u for u,v in rows)
        h=len(rows)/sum(1/v for u,v in rows)
        print('growth bound',n,float(l),float(h))
assert set(groups)==set(expected)

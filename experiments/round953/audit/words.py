import sys
sys.path.insert(0,'../../round942/front')
from prepare import tour,pal,rot,np
import math
from fractions import Fraction as F
A=math.lcm(81,169,324,484,841)
# denominator at degree 2k is A^(k+1) for y,d; A^k for z; A^(k+1) for v at 2k+1
def coeff(q):
    n=len(q); y=[0]*5;z=y.copy();v=y.copy();d=y.copy()
    for a in q[::-1]:
        r=400*(A//a)
        for k in range(4,0,-1):
            y[k]+=r*(2*v[k-1]+r*z[k-1])
        y[0]+=r
        for k in range(5):
            v[k]+=r*z[k]
            d[k]+=r*z[k]+y[k]
        for k in range(1,5):
            z[k]+=y[k-1]-2*v[k-1]
        z[0]+=1
        for k in range(5):
            v[k]-=y[k]
    D=[F(v,A**(k+1)) for k,v in enumerate(d)]
    assert D[0]==n*sum(F(400,a) for a in q)
    e=F(1,2**(n.bit_length()+5))
    assert e*e*D[0]<F(1,20)**2
    assert D[1]>sum(abs(v)*e**(2*k-2) for k,v in enumerate(D) if k>=2)+400*D[0]**6*e**8
    assert abs(F.from_float(float(D[0]))-D[0])<D[0]/2**52
    assert F.from_float(float(e))==e
    return float(D[0]),float(e)
with open('list.txt','w') as out,open('words.txt') as inp:
    for a in [tour,pal(),pal()[:251],rot,rot[:501]]:
        keys=set()
        for j,col in enumerate(a.T):
            n,idx,*q=map(int,inp.readline().split())
            assert n==len(col) and j==idx and len(q)==n
            need=np.rint(400*col).astype(int)
            assert np.max(abs(need-400*col))<1e-11 and set(q)=={81,169,324,484,841}
            key=tuple(q)
            if n==125:
                assert any(np.array_equal(np.roll(need,k),q) for k in range(n))
                key=min(tuple(np.roll(need,k)) for k in range(n))
            else:assert np.array_equal(need,q)
            if key in keys:continue
            keys.add(key)
            d,e=coeff(q)
            print(n,idx,d,e,*q,file=out)
        print('verified input columns, unique tested',n,len(keys))

# Conservative scalar error factors for nearest rounding and determinant test
Q=F(111,1000)
assert ((1-Q)**-4-1-4*Q)/Q**2 < 14
assert F(286)/(1-F(14,11)/20) < 400
assert (1+F(1,2**53))**1020-1 < F(2,10**13)
assert F(1,2)*(1/(F(841,400)+10))>F(4,100)

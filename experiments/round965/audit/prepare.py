from fractions import Fraction as F
import math
A=math.lcm(81,169,324,484,841)
def coeff(q):
    m=11
    n=len(q)
    y=[0]*m
    z=y.copy();v=y.copy();d=y.copy()
    for a in q[::-1]:
        r=400*(A//a)
        for k in range(m-1,0,-1):y[k]+=r*(2*v[k-1]+r*z[k-1])
        y[0]+=r
        for k in range(m):
            v[k]+=r*z[k]
            d[k]+=r*z[k]+y[k]
        for k in range(1,m):z[k]+=y[k-1]-2*v[k-1]
        z[0]+=1
        for k in range(m):v[k]-=y[k]
    D=[F(v,A**(k+1)) for k,v in enumerate(d)]
    assert D[0]==n*sum(F(400,a) for a in q)
    e=F(1,2**(n.bit_length()+3))
    assert e*e*D[0]<F(1,5)**2
    assert D[1]>sum(abs(v)*e**(2*k-2) for k,v in enumerate(D) if k>=2)+3200*D[0]**(m+1)*e**(2*m-2)
    assert abs(F.from_float(float(D[0]))-D[0])<D[0]/2**52
    return float(D[0]),float(e)
assert F(math.comb(25,3))/(1-F(26,23)/5)<3200
assert (1+F(1,2**53))**2020-1<F(3,10**13)
for tag,count in [('allwords',500),('words',250)]:
    rows=open('../../round962/rotor/'+tag+'.txt').readlines()
    assert len(rows)==count
    for k,line in enumerate(rows):
        n,j,*q=map(int,line.split())
        assert n==len(q) and j==k%125
        print(n,j,*coeff(q),*q,flush=True)

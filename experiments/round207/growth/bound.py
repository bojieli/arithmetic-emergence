"""Finite-walk product-approximation bound from independent Poisson counts."""
from diagnostics import *
from math import prod
def line_cost(n,t,h=0):
    vals=[2*sin(pi*(j+h)/n)**2 for j in range(n)]
    weights=[exp(-2*t*v) for v in vals]
    return fsum(weights)/n,fsum(p*q for p,q in zip(vals,weights))/fsum(weights)
def bound(L,d,g,t):
    a=k*t
    # E[(net/5)^2 1_{net divisible by five}] via Poisson upper series
    tail=4*a**5/(6*7*8*9*10)
    M=2*exp(-2*a+a*a/6)*a**5/(120*(1-tail))
    F,G=factors(L,d,g,t)
    N=L//5
    b=w*t
    x0,x1=line_cost(N,b),line_cost(N,b,.5)
    denom=cost=0
    for j in range(2*N):
        x=2*sin(pi*j/(2*N))**2
        weight=exp(-2*b*x)
        other=x0[1]*(1+(d==4))
        if d>2:
            p,costW=x1 if g and j%2 else x0
            weight*=p
            other+=costW
        denom+=weight
        cost+=weight*(x+other)
    S=line(5,a)
    return M*(S**(d-1))*(cost/denom)/F
bounds=[]
for r in result:
    b=[bound(r['L'],r['d'],r['wrap'],t) for t in (1,4,16,64,256)]
    for x,y in zip(r['relative'],b):
        assert -1e-11<=x/(1+x)<=y+1e-11
    bounds.append(b)
print('convolution deficit bound by scale',*(max(row[i] for row in bounds) for i in range(5)))
print('max error in slopes bounded by',-log2(1-max(map(max,bounds))))

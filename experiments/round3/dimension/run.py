"""Continuous-time symmetric walker. Rebuild with python3 run.py."""
import math
import json
from functools import lru_cache
from pathlib import Path
from math import pi,sin,exp,log2,fsum,ceil,sqrt

@lru_cache(None)
def spectrum(L,M):
    # Lowest eigenvalue in [0,1]. The two discarded eigenvalues are at least one.
    g=1/L
    a=4+2*g; b=3*(1+2*g)
    roots=[0.]
    for j in range(1,M//2+1):
        if j*2==M and L==1:
            roots.append(1.);continue
        c=4*g*sin(pi*j/M)**2
        low=0.;high=1.
        for _ in range(75):
            mid=(low+high)/2
            if mid*(b-mid*(a-mid))>=c:high=mid
            else:low=mid
        val=(low+high)/2
        assert abs(val*(b-val*(a-val))-c)<2e-14
        roots.append(val)
    return roots

def rotor(L,P,t):
    assert t>=64
    # M-cell approximant for the infinite lift, with bound on image probability.
    if not P:
        v=t*(L+1)/(L+2)**2
        P=ceil(sqrt(100*v)+60)
        assert 2*exp(-P**2/(2*(v+P/3)))<1e-20
    roots=spectrum(L,P)
    return fsum((1 if j==0 or 2*j==P else 2)*exp(-t*r) for j,r in enumerate(roots))/(3*P)

def direct(L,P,t):
    # Full rotor transition row via short-time uniformization, then squaring.
    n=3*P
    M=[[0.]*n for _ in range(n)]
    for i in range(n):
        j=(i+1)%n;g=1/L if i%3==2 else 1.
        M[i][j]+=g/2;M[j][i]+=g/2
    for i in range(n):M[i][i]=1-sum(M[i])
    def mul(A,B):
        return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
    k=ceil(log2(t*2));s=2*t/2**k
    V=[[int(i==j) for i in range(n)] for j in range(n)]
    out=[[0.]*n for _ in range(n)]
    weight=exp(-s)
    for j in range(24):
        for i,row in enumerate(V):
            for h,x in enumerate(row):out[i][h]+=weight*x
        weight*=s/(j+1);V=mul(V,M)
    for _ in range(k):out=mul(out,out)
    return sum(out[i][i] for i in range(n))/n

def main():
    checks=[abs(direct(L,P,t)-rotor(L,P,t)) for L in [1,2,1023] for P in [1,2,4] for t in [64,512,4096]]
    assert max(checks)<1e-11
    tables=[]
    for L,P in [(1,1),(1,64),(1,0),(1023,64),(1023,0),(1048576,0)]:
        vals=[]
        for j in range(6,31,2):
            t=2**j
            a=rotor(L,P,t);b=rotor(L,P,t*2)
            vals.append(dict(time=t,rotor_return=a,relative_to_closed=a/rotor(L,1,t),
                             excess_exponent=2*log2(a/b)))
        print(L,P,[round(x['excess_exponent'],6) for x in vals])
        tables.append(dict(seam_cost=L,period=P or 'infinite',rows=vals))
    results=dict(direct_checks=len(checks),largest_abs_error=max(checks),experiments=tables)
    # Classification of two pre-specified memory models with a binary observable.
    # Apply a conservative 1e-9 engineering margin to computed probabilities.
    t=2**24;N=20000;a=60/N
    def bound(p):
        d=a*math.log(a/p)+(1-a)*math.log((1-a)/(1-p))
        return exp(-N*d)
    low=rotor(1023,0,t);high=rotor(1023,64,t)
    assert low+1e-9<a<high-1e-9
    results['binary_test']=dict(t=t,N=N,threshold=60,p_infinite=low,p_64=high,
                                false_finite_bound=bound(low+1e-9),false_infinite_bound=bound(high-1e-9))
    print(results['binary_test'])
    Path('results.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':main()

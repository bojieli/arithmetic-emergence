"""Exact checks for marked towers, in Python 3.10+ with standard library."""
from fractions import Fraction as F
from math import gcd, lcm, isqrt
from pathlib import Path
import json

def divisors(n):
    a=[i for i in range(1,isqrt(n)+1) if n%i==0]
    return a+[n//i for i in reversed(a) if i*i!=n]

def enumerate_towers(p,N):
    # Generate possibilities from order tests alone, without the gcd defect ansatz.
    options={n:[q for q in divisors(p*n*n) if q//gcd(q,n*n)==p]
             for n in range(2,N+1)}
    edges={n:[(m,(n//m)**2) for m in divisors(n) if 1<m<n] for n in options}
    # Visit primes and prime powers first to reduce the branch count.
    order=sorted(options,key=lambda n:(len(divisors(n)),n))
    periods={1:p}
    observed=set()
    def visit(i):
        if i==len(order):
            D=lcm(*(p*n*n//q for n,q in periods.items()))
            assert all(p*n*n//gcd(n*n,D)==q for n,q in periods.items())
            assert D not in observed
            observed.add(D)
            return
        n=order[i]
        for q in options[n]:
            if all(q//gcd(q,a)==periods[m] for m,a in edges[n]):
                periods[n]=q
                visit(i+1)
    visit(0)
    # Independently list all distinguishable defects by factoring lcm(1..N)^2.
    possible={1}
    L=lcm(*range(1,N+1))**2
    for i in range(2,N+1):
        if L%i:continue
        powers=[1]
        while L%i==0:
            L//=i
            powers.append(i*powers[-1])
        if p%i:possible={a*b for a in possible for b in powers}
    assert L==1 and observed==possible
    return dict(p=p,N=N,towers=len(observed))

def defect(n,kind):
    if kind=='exact':return 1
    if kind=='five':return gcd(n*n,5)
    if kind=='delay':return gcd(n*n,125)
    if kind=='omit5':
        t=1
        while n%5==0:n//=5;t*=25
        return t
    if kind=='radical':
        t=1
        for i in range(2,isqrt(n)+1):
            if n%i==0:
                if 12%i:t*=i
                while n%i==0:n//=i
        if n>1 and 12%n:t*=n
        return t
    raise ValueError(kind)

def period(n,kind):
    return 12*n*n//defect(n,kind)

def gap_bounds(n,kind):
    # Enclose squared magnetic frequency divided by 4*pi/p.
    q=period(n,kind)
    t=defect(n,kind)
    a=F(22,7*q)
    low=t*(1-a*a/6)/(1+2*a)
    high=t*(1+a)
    assert 0<low<t<high
    # Exact outward rounding to 10^-6.
    return [low.numerator*10**6//low.denominator, -((-high.numerator*10**6)//high.denominator)]

def main():
    data={'enumeration':[enumerate_towers(p,20) for p in (2,5,12,35)]}
    checks=0
    for kind in ['exact','five','delay','omit5','radical']:
        for n in range(1,201):
            q=period(n,kind)
            for r in range(1,101):
                v=period(n*r,kind)
                assert v//gcd(v,r*r)==q
                checks+=1
        data[kind]=dict(power_defects={a:[defect(a**j,kind) for j in range(1,6)] for a in [2,5,7,35]},
                        gap_squared_bounds_in_millionths={n:gap_bounds(n,kind) for n in [125,128,640,3125,4096,20480]})
    data['embedding_checks']=checks
    # Every fixed power in the radical model stabilizes after one step.
    for a in range(2,51):
        for j in range(1,6):assert defect(a**j,'radical')==defect(a,'radical')
    # A growing squarefree sequence witnesses the lack of a uniform bound.
    n=1
    data['radical_squarefree']=[]
    for prime in [5,7,11,13,17,19]:
        n*=prime
        assert defect(n,'radical')==n
        data['radical_squarefree'].append(n)
    assert gap_bounds(640,'five')[0]>gap_bounds(128,'five')[1]
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
    print(data['enumeration'],checks,data['five'])
if __name__=='__main__':main()

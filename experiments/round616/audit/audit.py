from exact import *
p,K=build(1)
r=proj(p,K,f)
radii,counts,c=first(r)
p,K=build(5)
assert proj(p,K,f)==s.Matrix([v for v in r.tolist() for j in range(5)])
second(proj(p,K,g))
import numpy as np
from math import prod

def modcase(P,a,zeta):
    assert s.isprime(P) and f.eval(a)%P==0 and pow(zeta,5,P)==1 and zeta%P!=1
    def ev(r):
        return sum(int(t.p)*pow(int(t.q),-1,P)*pow(a,i,P) for i,t in enumerate(r))%P
    assert (zeta+pow(zeta,-1,P))%P==ev([c.nth(i) for i in range(4)])
    d=np.array([ev(r) for r in radii])
    Z=np.array([pow(zeta,j,P) for j in range(5)])
    ix=np.arange(5)
    ph=np.array([[0,*q] for q in product(range(5),repeat=4)])
    choices=np.array(list(product(range(5),repeat=5)))
    n=np.array([np.bincount(v,minlength=5) for v in choices])
    E=Z[ph]*(pow(5,-1,P))%P
    bars=Z[-ph]*(pow(5,-1,P))%P
    U=Z[-np.outer(ix,ix)%5]
    V=Z[np.outer(ix,ix)%5]
    tests=ok=excluded=0
    for i,j,b in product(range(5),repeat=3):
        y=np.array([1,d[i],d[j]*Z[b],d[j]*Z[-b],d[i]])%P
        p=(U@y%P)*pow(5,-1,P)%P
        target=p*np.roll(p,-1)%P
        cts=np.array(counts)
        cts[i]-=1;cts[j]-=1
        valid=(n<=cts).all(axis=1)&((n@(d*d)-5*target.sum())%P==0)
        for line in choices[valid]:
            R=(E*d[line]%P@U)%P
            Rbar=(bars*d[line]%P@V)%P
            tests+=len(R)
            check=(R*Rbar%P==target).all(axis=1)
            for h in R[check]:
                ok+=1
                m=prod(map(int,h))%P
                den=prod(map(int,p))%P
                for k in range(1,5):
                    assert m!=den*int(Z[k])%P
                    excluded+=1
    print('prime, alpha, zeta, radii, trials, magnitude successes, excluded twists',P,a,zeta,d,tests,ok,excluded)
    assert ok>0
for P in range(10001,12000,10):
    if not s.isprime(P):continue
    roots=[j for j in range(P) if (j**4-15*j**3+75*j**2-140*j+80)%P==0]
    if roots:
        a=roots[0]
        zeta=next(z for z in range(2,P) if pow(z,5,P)==1 and (4*(z+pow(z,-1,P))-(-a**3+11*a*a-35*a+28))%P==0)
        modcase(P,a,zeta)
        break
else:raise ValueError

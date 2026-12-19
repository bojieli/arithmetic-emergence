"""Neutral contact impulse on the infinite graph via lattice Green function."""
from pathlib import Path
from math import pi,cos,log,log10,sqrt,sin,fsum,comb
import json
# Exact closed-walk coefficients on the cubic lattice.
# choose 2k of 2n steps out of plane, balanced walks on remaining square
M=[sum(comb(2*n,2*k)*comb(2*k,k)*comb(2*(n-k),n-k)**2 for k in range(n+1)) for n in range(28)]
def solve(U,c):
    # pole condition 1/U = sum M_j (2c)^(2j)/s^(2j+1).
    s=U
    for _ in range(40):
        terms=[v*((2*c/s)**2)**j for j,v in enumerate(M)]
        d=U*fsum(terms[1:])
        s=U+d
    inv=fsum((2*j+1)*t for j,t in enumerate(terms))
    assert abs(U*sum(terms)/s-1)<1e-13
    weight=(s/U)**2/inv
    return d,weight
rows=[]
for n in [4,8,16,32,64,128,256]:
    U=8*n;A=4*n**3
    d0,_=solve(U,1)
    for label,K in [('fixed k',1/n),('fixed K',.8*pi)]:
        d,w=solve(U,cos(K/2))
        wb2=1+A*(d0-d)
        # unbound |E|<=12cos(K/2) at common component K
        low=1+A*(U+d0-12*cos(K/2))
        hi=1+A*(U+d0+12*cos(K/2))
        assert low>wb2
        unbound=1-w
        total=1+A*d0
        e=1-w*wb2/total
        assert low*unbound<=total*e<=hi*unbound
        # unit integrated Gaussian pulse applied as force at contact, log odds
        def bound(T):return log10(unbound/w)-T*T*(low-wb2)/log(10)
        speed=sqrt(3)*A*sin(K/2)/(n*sqrt(low))
        rows.append(dict(n=n,sector=label,max_free_speed_bound=speed,omega2=wb2,lower=low,upper=hi,
            bare_displacement=e,instant_force=unbound,log10_upper_odds_fixed=bound(.01),log10_upper_odds_shrunk=bound(1/n**2)))
        print(n,label,round(speed,5),e,unbound,bound(.01))
Path("results.json").write_text(json.dumps(rows,indent=2)+'\n')

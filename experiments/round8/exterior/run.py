"""Scattering from infinity at fixed asymptotic impact parameter b=1."""
from math import exp, log1p, expm1, pi, fsum
from pathlib import Path
import json
def bend(kind,m,n):
    def logindex(q):
        return 3*log1p(q/2)-log1p(-q/2) if kind=='GR' else q*(1 if kind=='clock' else 2)
    q=m
    for _ in range(32): q=m*exp(logindex(q))
    assert abs(q-m*exp(logindex(q)))<1e-16
    def integrand(t):
        if t==0:
            slope=1.5/(1+q/2)+.5/(1-q/2) if kind=='GR' else (1 if kind=='clock' else 2)
            return 2/(2-2*q*slope)**.5
        u=1-t*t
        if kind=='GR':
            dl=3*log1p(-q*t*t/(2+q))-log1p(q*t*t/(2-q))
        else: dl=-logindex(q)*t*t
        return 2*t/(t*t*(2-t*t)+expm1(2*dl))**.5
    return 2*fsum((1 if i in (0,n) else 4 if i%2 else 2)*integrand(i/n) for i in range(n+1))/(3*n)-pi
rows=[]
for m in [.01,.005,.001,.0005,.0001,.00005]:
    for k in ['clock','both','GR']:
        a=bend(k,m,8192)
        err=abs(a-bend(k,m,4096))
        assert err<2e-13
        second=(a-(2 if k=='clock' else 4)*m)/m**2
        rows.append(dict(m=m,model=k,angle=a,second=second,grid_change=err))
        print(m,k,a,second)
assert abs(rows[-1]['second']-15*pi/4)<.003
assert abs(rows[-2]['second']-4*pi)<.003
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')

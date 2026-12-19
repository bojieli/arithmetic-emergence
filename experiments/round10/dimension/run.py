"""Six-edge Laplacian spectral test. Standard library only."""
from pathlib import Path
from math import pi,sqrt,cos,sin,gcd,log2
from bisect import bisect_right
import json
from math import isqrt

P=12
def gap(k):
    q=P//gcd(k,P)
    diag=[4+2*cos(2*pi*k*j/P) for j in range(q)]
    v=[1.0]*q
    for n in range(5000):
        w=[diag[j]*v[j]+v[(j-1)%q]+v[(j+1)%q] for j in range(q)]
        ratios=[a/b for a,b in zip(w,v)]
        lo=8-max(ratios)
        hi=8-min(ratios)
        if hi-lo<2e-13:break
        norm=max(w)
        v=[a/norm for a in w]
    assert hi-lo<2e-13
    lam=(lo+hi)/2
    # Integer brackets for 2 cos(pi*j/6). Positive test vector rounded to integers.
    B=10**18
    c=isqrt(3*B*B)
    alpha=[2*B,c,B,0,-B,-c,-2*B,-c,-B,0,B,c]
    a=[max(1,round(z*B)) for z in v]
    med=[4*B+alpha[(j*k)%12]+(a[(j-1)%q]+a[(j+1)%q])*B//a[j] for j in range(q)]
    exact_lo=8*B-max(med)-2
    exact_hi=8*B-min(med)+1
    assert exact_hi-exact_lo<500000
    return dict(k=k,q=q,lambda_bracket_scaled_1e18=[exact_lo,exact_hi],lam=lam,lower=lo,upper=hi,omega=sqrt(lam*(lam+2)),iterations=n+1)

def count(N,om):
    # Midpoint k-grid, positive octant. Frequencies from the linearization.
    bound=om**2/(sqrt(1+om**2)+1)
    E=[4*sin(pi*(i+0.5)/N)**2 for i in range(N//2)]
    m=bisect_right(E,bound)
    n=0
    for i in range(m):
        top=bound-E[i]
        for j in range(bisect_right(E,top)):
            n+=bisect_right(E,top-E[j])
    return n*8

sectors=[gap(k) for k in range(P)]
for k in range(1,P):assert abs(sectors[k]['lam']-sectors[P-k]['lam'])<1e-12
assert abs(sectors[6]['lam']-(4-2*sqrt(2)))<1e-12
first=min(s['omega'] for s in sectors[1:])
assert first>0.8
rows=[]
for N in (1024,2048,4096,8192):
    for omega in (.05,.1,.2,.4,.8):
        n=count(N,omega)
        acoustic=omega**3/(6*pi**2*sqrt(2)**3)
        rows.append(dict(N=N,omega=omega,count=n,per_base_site=n/N**3,ratio_to_leading=n/N**3/acoustic,exponent=log2(n/rows[-1]['count']) if omega>.05 else None))
assert abs(rows[-4]['exponent']-3)<.02
print(sectors)
print(rows[-5:])
Path(__file__).with_name("results.json").write_text(json.dumps(dict(sectors=sectors,hidden_threshold=first,counts=rows),indent=2)+'\n')

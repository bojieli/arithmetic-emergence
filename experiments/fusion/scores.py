"""Direct output Bloch vectors from the two instruments on every label."""
import cmath, math, json
from pathlib import Path
def scores(q):
    z=lambda n: cmath.exp(1j*math.tau*(n%q)/q)
    c,s=z(1).real,z(1).imag
    sums=[0,0]
    for a in range(q):
        for b in range(q):
            x,y,u,v=[z(k)/2 for k in (0,b,a,a+b)]
            i,j,k,l=[t/math.sqrt(2) for t in (x+v,y+u,x-v,y-u)]
            # Negative sector prepares pure equatorial states by outcome
            minus=(abs(k)**2*(1-c+1j*s)+abs(l)**2*(1-c-1j*s))/abs(1-z(1))
            # Positive sector rotates by pi/2 about X or measures X
            t,w=(i-1j*j)/math.sqrt(2),(j-1j*i)/math.sqrt(2)
            for n,plus in enumerate((2*t.conjugate()*w,2*(i.conjugate()*j).real)):
                assert abs(plus+minus)<1+1e-12
                sums[n]+=(1+((plus+minus)*z(-a*b)).real)/2
    allf,mp=[t/q**2 for t in sums]
    assert abs(allf-(.5+(4+2*s+4*math.sin(math.pi/q))/(8*q)))<1e-12
    assert abs(allf-mp-s/(4*q))<1e-12
    return dict(q=q,joint=allf,measure_prepare=mp)
data=[scores(q) for q in [*range(2,33),61,97]]
Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
print(data[2])

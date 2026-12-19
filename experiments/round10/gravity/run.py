"""Axis Green function on the infinite cubic lattice. Python 3 stdlib."""
import math as m
from pathlib import Path
import json

def quadrature(n):
    """Legendre polynomial roots and weights mapped to [0, 1]."""
    samples=[]
    for i in range(n):
        z=m.cos(m.pi*(i+.75)/(n+.5))
        for _ in range(15):
            p,q=1.,0.
            for k in range(1,n+1):
                p,q=((2*k-1)*z*p-(k-1)*q)/k,p
            dp=n*(q-z*p)/(1-z*z)
            z-=p/dp
            if abs(p/dp)<1e-15: break
        assert abs(p/dp)<1e-15
        samples.append(((1+z)/2,1/((1-z*z)*dp*dp)))
    assert abs(sum(w for z,w in samples)-1)<1e-14
    return samples

def kernel(s,n):
    grid=quadrature(n)
    # Integrate kx exactly and map triangular half of the remaining quadrant.
    terms=[]
    for u,wu in grid:
        ky=m.pi*u
        for v,wv in grid:
            kz=ky*v
            h=s+4*(m.sin(ky/2)**2+m.sin(kz/2)**2)
            q=2*m.asinh(m.sqrt(h)/2)
            terms.append((q,u*wu*wv/m.sinh(q)))
    return [m.fsum(w*m.exp(-q*r) for q,w in terms) for r in range(66)]

out={}
for s in (0,2):
    prev=kernel(s,48)
    g=kernel(s,96)
    change=max(abs(x/y-1) for x,y in zip(prev,g))
    residual=abs((6+s)*g[0]-6*g[1]-1)
    assert residual<1e-13 and change<1e-10
    rows=[dict(r=r,green=g[r],scaled=4*m.pi*r*g[r],rate=m.log((r*g[r])/((r+1)*g[r+1]))) for r in (1,2,4,8,16,32,64)]
    out[s]=dict(g_origin=g[0],origin_residual=residual,max_relative_change=change,axis_exponent=m.acosh(1+s/2),rows=rows)
    print(s,out[s])
assert abs(out[2]['rows'][-1]['rate']-m.acosh(2))<.001
assert abs(out[0]['rows'][-1]['scaled']-1)<.001
Path(__file__).with_name("results.json").write_text(json.dumps(out,indent=2)+'\n')

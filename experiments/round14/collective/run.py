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
    for t,wt in grid:
        u=t**4;wu=4*t**3*wt
        ky=m.pi*u
        for v,wv in grid:
            kz=ky*v
            h=s+4*(m.sin(ky/2)**2+m.sin(kz/2)**2)
            q=2*m.asinh(m.sqrt(h)/2)
            terms.append((q,u*wu*wv/m.sinh(q)))
    return [m.fsum(w*m.exp(-q*r) for q,w in terms) for r in (0,1,8,16,32,64,128)]

def physical(s,n):
    g=kernel(s,n)
    assert abs((6+s)*g[0]-6*g[1]-1)<1e-12
    return dict(zip([0,1,8,16,32,64,128],g))
ref=physical(0,160)
hard=physical(2,160)
rows=[]
for N in (1,2,10,100,1000,10**4,10**6,10**8,10**10,10**12,10**18,10**24):
    g=1/(1+N)
    lo=physical(2*g,112)
    hi=physical(2*g,160)
    err=max(abs(hi[r]-lo[r])/ref[r] for r in hi)
    ratios=[]
    for r in [8,16,32,64,128]:
        k=4*m.sin(.5/r)**2
        ws=m.sqrt(k*(k+2*g))
        ratios.append(dict(r=r,fixed_each=hi[r]/ref[r],one_source_other=(hi[r]-hard[r])/N/ref[r],
                      one_source_same=(hard[r]+(hi[r]-hard[r])/N)/ref[r],uncoupled=hard[r]/ref[r],
                      soft_over_sound=ws/m.sqrt(2*k),relative_over_sound=m.sqrt(1+k/2)))
    rows.append(dict(N=N,range=1/(2*m.asinh(m.sqrt(2*g)/2)),err=err,signals=ratios))
    print(N,err,ratios[-2]['fixed_each'],ratios[-2]['one_source_other'])
# independent direct finite matrix inverse, uniform and single source
checks=[]
for n in [2,5,13,31]:
 for K in (.001,.1,1.,8.):
    for allsources in (False,True):
        M=[[(K+2)*(i==j)-2/(n+1) for j in range(n)]+[float(allsources or i==0)] for i in range(n)]
        for i in range(n):
            M[i]=[x/M[i][i] for x in M[i]]
            for j in range(n):
                if j!=i:M[j]=[x-M[j][i]*y for x,y in zip(M[j],M[i])]
        mean=1 if allsources else 1/n
        err=max(abs(row[-1]-(mean/(K+2/(n+1))+(float(allsources or j==0)-mean)/(K+2))) for j,row in enumerate(M))
        assert err<1e-10
        checks.append(err)
Path('results.json').write_text(json.dumps(dict(sweeps=rows,inversion_error=max(checks)),indent=2)+'\n')

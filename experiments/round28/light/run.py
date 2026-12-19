"""Compact Maxwell and charged Gaussian probe tests. Standard library only."""
import json
from cmath import exp as phase
from math import pi, tau, sqrt, exp, erfc, sin, cos
from pathlib import Path
from random import Random

L, alpha, charge = 12., .1, .01

def rank(rows):
    # Exact incidence elimination. Every nonzero pivot has modulus 1.
    pivots = {}
    for row in rows:
        while any(row):
            k = next(i for i, a in enumerate(row) if a)
            assert abs(row[k]) == 1
            if k not in pivots:
                pivots[k] = [a * row[k] for a in row]
                break
            row = [a-row[k]*b for a,b in zip(row,pivots[k])]
    return len(pivots)

def incidence(n, periodic):
    vertices = n if periodic else n+1
    rows = [[int(i==(j+1)%vertices)-int(i==j) for i in range(vertices)] for j in range(n)]
    r = rank(rows)
    return dict(vertices=vertices, edges=n, vectors=vertices-r, scalars=n-r)

def probes(n):
    rng = Random(83)
    h, m = L/n, n//2
    q = [rng.uniform(-2.,2.) + 3*tau*j/n for j in range(n)]
    theta = [rng.uniform(-.1,.1) for j in range(n)]
    transformed = [t+q[(j+1)%n]-q[j]+(3*tau if j==n-1 else 0.) for j,t in enumerate(theta)]
    loop = abs(phase(1j*sum(theta))-phase(1j*sum(transformed)))
    shifts = [d for d in range(n) if all((-j+d)%n in ((j+d)%n,(-j-d)%n) for j in range(n))]
    # Matter current from the discrete forward covariant difference.
    f = [phase(1j*tau*j/n) for j in range(n)]
    def currents(u,links):
        return [(u[j].conjugate()*u[(j+1)%n]*phase(-1j*t)).imag/h for j,t in enumerate(links)]
    j0 = currents(f,[0.]*n)
    j1 = currents(f,theta)
    j2 = currents([z*phase(1j*t) for z,t in zip(f,q)],transformed)
    # The standing-wave projection has no signed current.
    standing = currents([z.real for z in f],[0.]*n)
    codes = [phase(-1j*tau*r/12) for r in range(12)]
    labels, no_orientation, twist = [],set(),[]
    cancellation = 0.
    for r in range(12):
        # Residual gauge phase is arbitrary at each point of the interval.
        plus = [phase(1j*(tau*r*j/n+q[j])) for j in range(m+1)]
        minus = [phase(1j*(-tau*r*j/n+q[j])) for j in range(m+1)]
        # Common translation on the periodic covering circle, compare to r=0
        # of identical charge with the same gauge transformation.
        d = n//12
        ref = phase(1j*(q[d]-q[0]-sum(transformed[:d])))
        moved = plus[d]*plus[0].conjugate()*phase(-1j*sum(transformed[:d]))
        twist.append(min(range(12),key=lambda r:abs(codes[r]-(moved/ref).conjugate())))
        y = n//24
        sample = plus[y].conjugate()*minus[y]
        labels.append(min(range(12), key=lambda r:abs(codes[r]-sample)))
        no_orientation.add(round(sample.real,10))
        for j in range(m):
            link = phase(-1j*(q[j+1]-q[j]))
            total = (plus[j].conjugate()*plus[j+1]+minus[j].conjugate()*minus[j+1])*link
            cancellation = max(cancellation,abs(total.imag/h))
    result = dict(n=n, circle=incidence(n,True), interval=incidence(m,False),
        allowed_shifts=[h*d for d in shifts], loop_error=loop,
        current_error=max(abs(a-b) for a,b in zip(j1,j2)),
        r1_mean_current_per_charge=sum(j0)/n, standing_max=max(map(abs,standing)),
        paired_max=cancellation, paired_labels=labels, relative_twist_labels=twist, real_only_codes=len(no_orientation))
    assert shifts == [0,m] and twist==labels==list(range(12)) and len(no_orientation)==7
    assert result['circle']['scalars']==1 and result['interval']['scalars']==0
    assert result['circle']['vectors']==result['interval']['vectors']==1
    assert max(loop,cancellation,result['current_error'],result['standing_max'])<1e-11
    return result

def radial(mass,h):
    # Solve for u = R A_s/(e k), with Robin condition u'= -mass*u in
    # the exterior implemented by exact discrete vacuum decay.
    N = round(32/h)
    z = (h*mass)**2
    decay = 2/(2+z+sqrt(z*(z+4)))
    a,b = [0.],[0.]
    for i in range(1,N+1):
        R = i*h
        diag = 2+z-a[-1]-(decay if i==N else 0.)
        a.append(1/diag)
        b.append((h*h*R*exp(-alpha*R*R)+b[-1])/diag)
    u=[0.]*(N+2)
    for i in range(N,0,-1):
        u[i]=a[i]*u[i+1]+b[i]
    return (4*u[1]-u[2])/(2*h)

def screening(mass):
    v = mass/(2*sqrt(alpha))
    fraction = 1-sqrt(pi)*v*exp(v*v)*erfc(v)
    values = [2*alpha*radial(mass,h) for h in (.1,.05,.025,.0125,.00625)]
    errors = [abs(a-fraction) for a in values]
    assert errors[-1]<1e-5 and 3.8 < errors[-2]/errors[-1] < 4.2
    return dict(mass=mass, analytic_ratio=fraction, grid_ratios=values,
                absolute_errors=errors, central_r1=charge*(tau/L)*values[-1]/(2*alpha))

if __name__=='__main__':
    out = dict(alpha=alpha,L=L,charge=charge,probes=[probes(n) for n in (24,48,96,192)],
               steps=[.1,.05,.025,.0125,.00625],screening=[screening(m) for m in (0.,.1,.5,1.,2.)])
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out['probes'][-1])
    print([(r['mass'],r['analytic_ratio'],r['absolute_errors'][-1]) for r in out['screening']])

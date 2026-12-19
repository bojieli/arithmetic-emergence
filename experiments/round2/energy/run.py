"""Exact alias separations, deterministic noisy traces, and a normalization control."""
from fractions import Fraction as F
from math import pi, sin, cos, atan2, sqrt, lcm
from pathlib import Path
import json

def norm(x):
    return abs(x-round(x))

def gap(offsets, n):
    g,d=min((max(norm(t*i) for t in offsets), i) for i in range(1,n))
    return dict(separation=str(g),witness_difference=d,
                exact_alias_period=lcm(*(t.denominator for t in offsets)))

def study(m):
    n=m*(m+1)
    grids=dict(one=[F(1,n)],coprime=[F(1,m),F(1,m+1)],
               nested=[F(1,m),F(1,2*m)])
    results={k:gap(v,n) for k,v in grids.items()}
    assert F(results['one']['separation'])==F(1,n)
    assert F(results['coprime']['separation'])==F(1,m+1)
    assert F(results['nested']['separation'])==0
    # Golden offset. Bound sqrt(5) using a verified decimal bracket.
    a=F(61803398874989484820,10**20)
    b=a+F(1,10**20)
    assert a*a+a<1<b*b+b
    best,d=min((norm(a*i),i) for i in range(1,n))
    error=(b-a)*n
    assert min(norm(a*i) for i in range(1,n) if i!=d)>best+2*error
    results['golden']=dict(witness_difference=d,lower=str(best-error),
                           upper=str(best+error),approx=float(best))
    return dict(m=m,N=n,offsets=results)

def trace_test(m):
    # theta=pi/3. Real displacement at t and t+1 recovers both quadratures.
    n=m*(m+1)
    theta=pi/3
    worst=0.
    for k in range(n):
        w=theta+2*pi*k
        residues=[]
        for j,den in enumerate((m,m+1)):
            t=1/den
            x=cos(w*t)
            y=(x*cos(theta)-cos(w*(1+t)))/sin(theta)
            a=atan2(y,x)/(2*pi)-t/6
            worst=max(worst,norm(a-k*t))
            # Adversarial alternating error in measured phase, well inside bound.
            a+=(-1)**(k+j)*0.49/(m+1)
            residues.append(round(den*a)%den)
        a,b=residues
        # k=a mod m and k=b mod m+1
        assert a + m*((a-b)%(m+1)) == k
    assert worst<1e-10
    return dict(tested=n,largest_phase_extraction_error_turns=worst,
                injected_phase_error_turns=0.49/(m+1),recovered=n)

def normalization():
    # Canonical momentum P=mass*p. H=(theta/b)(P^2/mass+mass*b^2*q^2)/2.
    theta=pi/3
    b=sin(theta)
    r=theta/b
    rows=[]
    for mass in (0.125,1,8):
        q,p=1.,0.
        P=mass*p
        energy=0.5*r*(P*P/mass+mass*b*b*q*q)
        trace=[q*cos(theta*t)+P*sin(theta*t)/(mass*b)
               for t in (0.,0.01,0.13,sqrt(2),1.,4.45)]
        # Unit calibrated canonical impulse at rest produces response at one tick.
        rows.append(dict(mass=mass,energy=energy,trace=trace,
                         unit_impulse_response=sin(theta)/(mass*b)))
    assert all(x['trace']==rows[0]['trace'] for x in rows)
    assert rows[-1]['energy']==64*rows[0]['energy']
    return rows

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    data=dict(designs=[study(m) for m in (4,8,16,32,64)],
              noisy_readout=trace_test(64),normalization=normalization())
    Path('results.json').write_text(json.dumps(data,indent=2)+'\n')
    print(data['designs'][-1],data['noisy_readout'],data['normalization'])

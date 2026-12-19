"""Oscillator spectrum, nonlinear Gaussian invariant sector, all-shape energy bounds."""
import json, math
from pathlib import Path
from math import sqrt,log,exp,pi


def modes(omega):
    out=[]
    for n in range(13):
        b=4*n-2+4*omega**2
        c=4*n*(n-1)
        D=b*b-4*c
        roots=[(-b+sign*sqrt(D))/2 for sign in (1,-1)]
        for r in roots:
            assert abs((r+2*n-2)*(r+2*n)+4*omega**2*r)<1e-9
        out.append(dict(level=n,multiplicity=(n+1)*(n+2)//2,lambda_squared=roots))
    return out


def bisect(f,a,b):
    assert f(a)*f(b)<=0
    for _ in range(75):
        m=(a+b)/2
        if f(a)*f(m)<=0: b=m
        else: a=m
    return (a+b)/2

def potential(r):
    return 2/r**2+r*r*(5-2*log(r))/2

def force(r):
    return 4/r**3-r*(4-2*log(r))


def bounds(energy,saddle):
    return [bisect(lambda r:potential(r)-energy,.01,1),
            bisect(lambda r:potential(r)-energy,1,saddle)]


def evolve(v,n,T):
    # Independent complex field amplitude equations. No radial reduction in solver.
    z,p=1+0j,v+2j
    def acceleration(x):return (2*log(abs(x))-4)*x
    def invariants():
        r=abs(z)
        return .5*(abs(p)**2+r*r*(5-2*log(r))),(z.conjugate()*p).imag
    dt=1/n
    E,J=invariants()
    errE=errJ=0.
    lo=hi=1.
    cross=None
    hits=[]
    for j in range(n*T):
        a=acceleration(z)
        b=acceleration(z+dt*p/2)
        c=acceleration(z+dt*(p+dt*a/2)/2)
        d=acceleration(z+dt*(p+dt*b/2))
        old=abs(z)
        z,p=z+dt*(p+dt*(a+b+c)/6),p+dt*(a+2*b+2*c+d)/6
        r=abs(z)
        lo=min(lo,r);hi=max(hi,r)
        if old<1<=r: hits.append((j+(1-old)/(r-old))*dt)
        if old<20<=r:cross=(j+(20-old)/(r-old))*dt
        e,q=invariants()
        errE=max(errE,abs(e-E));errJ=max(errJ,abs(q-J))
        if cross:break
    return dict(kick=v,steps_per_time=n,last_time=(j+1)*dt,lo=lo,hi=hi,hit_20=cross,
                period=(hits[-1]-hits[0])/(len(hits)-1) if v and len(hits)>1 else None,
                max_energy_error=errE,max_charge_error=errJ)


def main():
    saddle=bisect(force,exp(1.75),exp(2))
    barrier=potential(saddle)
    vc=sqrt(2*(barrier-potential(1)))
    controls=[]
    for s in [.75,.95,1.05,1.25]:
        excess=.75*(1/s**2-1+2*log(s))
        controls.append(dict(width=s,excess=excess,allowed_norm_range=bounds(4.5+excess,saddle)))
    runs=[]
    for v in [0.,.01,.5,.99*vc,1.01*vc]:
        for n in [400,800,1600]:
            row=evolve(v,n,20)
            if v<vc:
                assert row['hit_20'] is None
                if v:
                    a,b=bounds(4.5+v*v/2,saddle)
                    row['predicted_range']=[a,b]
                    assert a-1e-5<row['lo']<=row['hi']<b+1e-5
            else: assert row['hit_20'] is not None
            runs.append(row)
            if n==1600:print(row)
    assert abs(runs[5]['period']-2*pi/sqrt(14))<1e-4
    assert abs(runs[-1]['hit_20']-runs[-2]['hit_20'])<1e-5
    payload=dict(saddle=saddle,barrier=barrier,critical_kick=vc,small_period=2*pi/sqrt(14),
                 controls=controls,modes={str(w):modes(w) for w in (.5,1/sqrt(2),2)},runs=runs)
    print(saddle,barrier,vc,payload['small_period'],controls)
    Path('results.json').write_text(json.dumps(payload,indent=2)+'\n')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    main()

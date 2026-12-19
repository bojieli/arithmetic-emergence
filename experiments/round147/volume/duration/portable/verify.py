"""Recompute the given radial witness using only Python's standard library."""
from math import pi,cos,sin,sqrt,hypot,fsum,tau
from pathlib import Path
import json
from cmath import exp
K0=.20890894205034952
C=12*(1+K0)
A=84.79318771573914;B=35.209983648649875
r=1+.04*(.2*__import__("math").log(A)-.8)
z=((1+1/r)/2)**2*(1+r*r)/2
c2=z*(1+K0);speed=sqrt(c2);mass=sqrt(z*K0*(5-sqrt(5))/2)
def leg(n,a,b):
    out=[]
    for j in range(n):
        x=cos(pi*(j+.75)/(n+.5))
        for _ in range(20):
            s,t=1.,x
            for l in range(2,n+1):s,t=t,((2*l-1)*x*t-(l-1)*s)/l
            deriv=n*(s-x*t)/(1-x*x)
            z=x-t/deriv
            if abs(z-x)<2e-16:break
            x=z
        out.append(((a+b+(b-a)*x)*.5,(b-a)/((1-x*x)*deriv*deriv)))
    return out
cut=tau/5;focus=34.35;R=4.
def extension():
    result=json.loads(Path('recipe.json').read_text())
    data=leg(72,0.,cut);q=leg(32,0.,R);td=[4.95,4.05]
    wz=[(x,hypot(mass,speed*x),sqrt(b)*a)for (x,b),a in zip(data,result['weights'])]
    def value(p):
        omega=hypot(mass,speed*p)
        z=[(x,a*sum(cos(t*(w-omega))for t in td)*.5)for x,w,a in wz]
        return 2/pi/result['roots'][-1]*sum(((sin(p*r)/p)if p else r)*d*sum(a*sin(x*r)for x,a in z)for r,d in q)
    return value
def check(n,z):
    x=leg(n,0.,cut);r=leg(z,0.,R)
    base=extension()
    y=[base(p)*p for p,d in x];omega=[hypot(mass,speed*p)for p,d in x]
    power=fsum(v*v*d for v,(_,d)in zip(y,x));charge=fsum(w*v*v*d for v,(_,d),w in zip(y,x,omega))
    V=[[sqrt(2*e/pi)*sin(p*b)*d*v for v,(p,d)in zip(y,x)]for b,e in r]
    def sample(t):
        a=[exp(-1j*t*w)for w in omega];b=[y*w for y,w in zip(a,omega)]
        u=sum(s*p*d*v for s,(p,d),v in zip(a,x,y))
        v=sum(s*p*d*g for s,(p,d),g in zip(b,x,y))
        I=Q=0
        for row in V:
            F=sum(g*k for g,k in zip(row,a))
            P=sum(g*k for g,k in zip(row,b))
            I+=abs(F)**2;Q+=(F.conjugate()*P).real
        return [I/power,Q/charge,abs(u),(v/u).real]
    steps=[sample(j*.05)for j in range(100)]
    w0=mass;w1=hypot(mass,speed*cut)
    margin=(w1-w0)**2*.05**2/8
    lo=[min(t[j]for t in steps)for j in range(4)]
    return dict(n=n,z=z,power=power,charge=charge,floor=lo,lower=[lo[0]-margin,lo[1]-margin*w1*power/charge],
           extended={str(t):sample(t) for t in (5.,5.5,6.,8.,10.,34.35)},steps=steps)
def J(x):return R/2-sin(2*x*R)/(4*x)
def speed0(x):return c2*x/hypot(mass,speed*x)
def limit(n):
    best=0.;upper=0.;pbest=None
    for j in range(n):
        a=j*cut/n;b=(j+1)*cut/n
        # sin²(pr) ≤ (pr)² and |J'(p)| ≤ R²/2.
        t=4*R**3*b*hypot(mass,speed*b)/(3*c2)
        v=4*J(b)/speed0(b)
        if a:
            t=min(t,4*(J(b)+(b-a)*R*R/2)/speed0(a))
        upper=max(upper,t)
        if v>best:best=v;pbest=b
    return dict(subdivisions=n,best_sample=best,p=pbest,upper=upper,half_time_limit=2*upper)
def verify():
    data=[check(n,z)for n,z in [(72,32),(96,64),(128,96)]]
    y=data[-1]
    err=max(abs(a-b) for trial in data[:-1]for x,t in zip(trial['steps'],y['steps']) for a,b in zip(x,t))
    assert err<1.e-10
    phase_floor=min(row[2]**2*row[3]for row in y['steps'])
    w=hypot(mass,speed*cut)
    phase_bound=phase_floor-(w-mass)**2*w*y['power']*cut**3/3*.05**2/8
    assert phase_bound>0 and min(y['lower'])>.55
    hi=limit(100000)
    assert hi['half_time_limit']<24.25
    scores={}
    for name in ('test','match'):
        rows=json.loads(Path(name+'.json').read_text())
        for key,case in rows.items():
            scores[key]=min(case['times'][t][field]for field in ('intensity','charge')for t in ('29.4','30.3','38.4','39.3'))
    out=dict(continuum=data,agreement=err,origin_phase_product_min=phase_bound,duration=hi,discrete_floor=scores)
    Path('results.json').write_text(json.dumps(out,indent=1)+'\n')
    print('Recorded endpoint intensity and charge',*y['steps'][-1][:2])
    print('Between-sample lower bounds',*y['lower'])
    print('Lower bound for phase numerator',phase_bound)
    print('Total time above 50% bounded by',hi['half_time_limit'])
    print('Four-time lattice scores from archives',scores)
if __name__=='__main__':verify()

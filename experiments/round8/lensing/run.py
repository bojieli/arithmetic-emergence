"""Gaussian source, independent Newtonian calibration, two null observables."""
import math as m,json
from pathlib import Path
if not __debug__:raise RuntimeError('Enable assertions')
s=m.sqrt(m.pi)
total=4.5*m.pi**1.5
L=24
def U(r):return (m.erf(r)/r if r else 2/s)-2*m.exp(-r*r)/(9*s)
def M(r):return m.erf(r)-2*r*(1+2*r*r/9)*m.exp(-r*r)/s
def integ(f,a,b,n=2048):
    h=(b-a)/n
    return h/3*sum((1 if i in (0,n) else 4 if i%2 else 2)*f(a+h*i) for i in range(n+1))
def orbit(r,mu,gamma):
    N=m.exp(-mu*U(r));A=m.exp(gamma*mu*U(r))
    q=mu*M(r)/r
    v2=q/(1-gamma*q)
    w=N*m.sqrt(v2)/(A*r)
    return dict(r=r,static=N,local_v2=v2,Omega=w,rotation=N*m.sqrt(1-v2),
                Kepler_fraction=w*w*r**3/(mu*M(r)),weak_clock_loss=mu*(U(r)+M(r)/(2*r)))
def shoot(b,mu,gamma,k):
    # Equal-height endpoints. By symmetry the turning point is at x=0.
    h=L/k;C=mu*(1+gamma)
    def rhs(x,y,a):
        r=m.hypot(x,y);p=m.tan(a)
        z=C*U(r)
        return p,-C*M(r)*(y-x*p)/r**3,m.expm1(z)/m.cos(a)+2*m.sin(.5*a)**2/m.cos(a)
    def integrate(y):
        a=t=0.
        for i in range(k):
            x=i*h
            u,v,w=rhs(x,y,a)
            j,l,o=rhs(x+h/2,y+h*u/2,a+h*v/2)
            d,e,f=rhs(x+h/2,y+h*j/2,a+h*l/2)
            p,q,r=rhs(x+h,y+h*d,a+h*e)
            y+=h*(u+2*j+2*d+p)/6
            a+=h*(v+2*l+2*e+q)/6
            t+=h*(w+2*o+2*f+r)/6
        return y-b,-2*a,2*t
    y=b
    for trial in range(15):
        err,angle,delay=integrate(y)
        if abs(err)<1e-12:break
        y-=err
    assert abs(err)<1e-12
    return dict(impact=b,mid=y,endpoint_error=err,angle=angle,delay=delay)
def bench(b):
    angle=2*integ(lambda x:b*M(m.hypot(x,b))/m.hypot(x,b)**3,0,L)
    far=2*(1-(1+2*b*b/9)*m.exp(-b*b))/b
    assert abs(angle-(far-2*b/(m.hypot(L,b)*(m.hypot(L,b)+L))))<1e-10
    return angle,2*integ(lambda x:U(m.hypot(x,b)),0,L)
def main():
    assert abs(integ(lambda r:4*m.pi*r*r*(3+r*r)*m.exp(-r*r),0,10)-total)<1e-11
    out={'mass_unit':total,'L':L,'tests':[],'controls':[]}
    for b in [.5,1.5,4]:
        angle,delay=bench(b)
        for mu in [1e-3,1e-5,1e-7]:
            for gamma in [0,1]:
                trial=shoot(b,mu,gamma,1024)
                orb=orbit(b,mu,gamma)
                scale=orb['Kepler_fraction']*mu
                trial.update(mu=mu,gamma=gamma,clock=orb,gamma_bend=trial['angle']/(scale*angle)-1,
                             gamma_delay=trial['delay']/(scale*delay)-1,linear_bend=mu*(1+gamma)*angle,linear_delay=mu*(1+gamma)*delay)
                if mu==1e-7:
                    assert abs(trial['gamma_bend']-gamma)<2e-5 and abs(trial['gamma_delay']-gamma)<2e-5
                out['tests'].append(trial)
                if b==1.5:print(mu,gamma,trial)
                coarse=shoot(b,mu,gamma,512)
                trial['mesh_change']=max(abs(coarse[key]/trial[key]-1) for key in ('angle','delay'))
        # Light-only degeneracy
        scaled=shoot(b,2e-5,0,1024);ref=shoot(b,1e-5,1,1024)
        assert scaled==ref
        out['controls'].append(dict(b=b,ratio_omega2=(orbit(b,2e-5,0)['Omega']/orbit(b,1e-5,1)['Omega'])**2))
    print(max(t['mesh_change'] for t in out['tests']),out['controls'])
    Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()

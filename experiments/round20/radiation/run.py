"""Weak Maxwell probe of Gaussian clocks. Standard library Python 3."""
from pathlib import Path
from math import pi,tau,sqrt,sin,cos,exp,log,erf,fsum
import json,random,cmath
alpha=.1
L=12
M=(pi/alpha)**1.5
e=.01
def rotor(p,r):
    k=tau*r/L
    if not p:return 1+3*alpha+k*k,k
    ds=L/p
    return 1+3*alpha+(2*sin(pi*r/p)/ds)**2,sin(tau*r/p)/ds

def gauge(p):
    rng=random.Random(p)
    ds=L/p
    u=[complex(rng.uniform(-1,1),rng.uniform(-1,1)) for j in range(p)]
    a=[rng.uniform(-.3,.3) for j in range(p)]
    g=[rng.uniform(-2,2) for j in range(p)]
    v=[u[j]*cmath.exp(1j*e*g[j]) for j in range(p)]
    b=[a[j]+(g[(j+1)%p]-g[j])/ds for j in range(p)]
    def data(u,a):
        d=[cmath.exp(-1j*e*ds*x) for x in a]
        s=[(d[j]*u[(j+1)%p]-u[j])/ds for j in range(p)]
        J=[-e*(z.conjugate()*x).imag for z,x in zip(u,s)]
        # d rho/dt from the true discrete matter equation at zero temporal potential
        acc=[(s[j]-d[j-1].conjugate()*s[j-1])/ds-(1-alpha*log(abs(u[j])**2))*u[j] for j in range(p)]
        err=max(abs(e*(u[j].conjugate()*acc[j]).imag+(J[j]-J[j-1])/ds) for j in range(p))
        return J,err,ds*fsum(a),fsum(abs(x)**2 for x in s)
    J,err,W,H=data(u,a);K,err2,V,G=data(v,b)
    return dict(p=p,charge=max(err,err2),current=max(abs(j-k) for j,k in zip(J,K)),loop=abs(W-V),relative_stiffness=abs(H/G-1))
def simpson(fn,n,top=27):
    return top/(3*n)*fsum(fn(top*j/n)*(2+2*(j%2) if 0<j<n else 1) for j in range(n+1))

def shell(n,R):
    # radial shell integration at R=0 or positive multiples of the shell spacing
    val=simpson(lambda x:4*pi*exp(-alpha*x*x)*x*x/max(x,R) if x>0 else 0,n,32)/(4*pi)
    pred=M*(erf(R*sqrt(alpha))/R if R else 2*sqrt(alpha/pi))/(4*pi)
    return dict(n=n,R=R,value=val,predicted=pred,error=abs(val/pred-1))
def frequency(p,r,potential,scalar):
    k=tau*r/L-e*scalar
    q=k if not p else 2*p/L*sin(k*L/(2*p))
    return e*potential+sqrt(1+3*alpha+q*q)
def static(p):
    y,K=rotor(p,1);w=sqrt(y)
    R=16;P=M*erf(R*sqrt(alpha))/(4*pi*R)
    pot=e*w*P;a=e*K*P
    A=frequency(p,1,pot,a);B=frequency(p,-1,pot,a)
    # ordinary and internal Wilson loop, and field gradients
    mass=lambda v:(frequency(p,1,0,v)**2-1-3*alpha)
    t=.001
    fd=-(mass(t)-mass(-t))/(4*t*e)
    large=abs(frequency(p,2,pot,a+tau/(e*L))-A)
    force_factor=erf(R*sqrt(alpha/2))-2*sqrt(alpha/2/pi)*R*exp(-.5*alpha*R*R)
    return dict(p=p,omega=w,K=K,current_ratio=-K/w,scalar_fraction=(K/w)**2,
        electric_charge=e*w*M,internal_current=-e*K*M,A0=pot,a=a,holonomy=e*L*a,
        phase_difference=A-B,difference_linear=-2*e*a*K/w,neutral_shift=frequency(p,0,pot,a)-sqrt(1+3*alpha),
        same_force=e*e*(y-K*K)*M*M*force_factor/(4*pi*R*R),
        opposite_force=e*e*(y+K*K)*M*M*force_factor/(4*pi*R*R),
        current_derivative_error=abs(fd-K),large_gauge_error=large)
def breathe(p,r,A,n):
    y,K=rotor(p,r);w=sqrt(y);nu=sqrt(4*y-2*alpha)
    # Classical radial breathing at exactly fixed charge.
    def step(x,u,h):
        def f(t):return y/t**3-(y-alpha*log(t*t))*t
        k=f(x);l=f(x+h*u/2);m=f(x+h*u/2+h*h*k/4);q=f(x+h*u+h*h*l/2)
        return x+h*u+h*h*(k+l+m)/6,u+h*(k+2*l+2*m+q)/6
    def energy(x,v):return .5*(v*v+y/(x*x)+(y+alpha-alpha*log(x*x))*x*x)
    x=1+A;v=0;dt=tau/(nu*n);count=0;E0=energy(x,v)
    # localize next maximum
    while True:
        xx,vv=step(x,v,dt)
        if v>0 and vv<=0:break
        x,v=xx,vv;count+=1
        assert count<2*n
    lo=0;hi=dt
    for _ in range(42):
        mid=(lo+hi)/2
        if step(x,v,mid)[1]>0:lo=mid
        else:hi=mid
    period=count*dt+(lo+hi)/2;omega=tau/period
    x=1+A;v=0;s=[];drift=0
    for j in range(n):
        s.append(2*(x*x-1)*cos(tau*j/n)/n)
        drift=max(drift,abs(energy(x,v)-E0)/(E0-energy(1,0)))
        x,v=step(x,v,period/n)
    amp=fsum(s)
    form=simpson(lambda z:4*pi*z*exp(-alpha*z*z)*sin(omega*z)/omega,4096)/M
    pred=exp(-omega**2/(4*alpha))
    c=e*K*M*amp*form/(4*pi)
    return dict(p=p,r=r,A=A,steps=n,omega=omega,linear=nu,drift=drift,first=amp,gaussian=form,analytic=pred,coefficient=c,power=2*pi*c*c*omega**2)
checks=[gauge(p) for p in [12,48,192,768]]
shells=[shell(n,R) for R in (0,1,4,8,16) for n in (256,1024,4096)]
stat=[static(p) for p in (12,48,192,768,None)]
dyn=[breathe(p,r,A,n) for p in (12,192,None) for r in (0,1,-1) for A in (.001,.05) for n in (256,1024,4096)]
assert all(max(a[k] for k in ['current','charge','loop','relative_stiffness'])<1e-10 for a in checks)
assert all(a['error']<1e-9 for a in shells if a['n']==4096)
assert all(a['large_gauge_error']<1e-12 and a['current_derivative_error']<1e-9 for a in stat)
assert all(abs(a['gaussian']/a['analytic']-1)<1e-8 for a in dyn)
assert all(abs(a['phase_difference']/a['difference_linear']-1)<1e-7 for a in stat)
print(stat[-1]);print(checks[-1])
print([d for d in dyn if d['p']==None and d['steps']==4096 and d['r']>=0])
print(max(a['error'] for a in shells if a['n']==4096))
Path('results.json').write_text(json.dumps(dict(gauge_checks=checks,shells=shells,static=stat,breathing=dyn),indent=2)+'\n')

"""Unforced neutral perturbations of a tuned 4-tick checkerboard. Standard library."""
from math import sin,cos,sqrt,acos,log,log1p,pi,atan2
from cmath import exp
from pathlib import Path
import json
dt=.2
kappa=.20890894205034952
C=12*(1+kappa)
A,B=84.79318771573914,35.209983648649875
U=[A,B,-B,-A,-A,-B,B,A]
def transfer(l):
    a,b,c,d=1,0,0,1
    for u in U[:4]:
        t=2-dt*dt*(l+.8-.2*log(abs(u)))
        a,b,c,d=t*a-c,t*b-d,a,b
    return a,b,c,d
def theta(l):
    a,b,c,d=transfer(l)
    return acos(max(-1,min(1,(a+d)/2)))
def mode(l):
    a,b,c,d=transfer(l)
    v=1.
    p=(exp(1j*theta(l))-a)/b
    z=[p]
    for u in U[:4]:
        z.append(v)
        t=2-dt*dt*(l+.8-.2*log(abs(u)))
        p,v=v,t*v-p
    return z
def root(f,a,b):
    fa=f(a)
    assert fa*f(b)<=0
    for _ in range(60):
        c=(a+b)*.5
        if f(c)*fa>0:a=c
        else:b=c
    return (a+b)*.5
def lam(k):
    return 4*sin(2.5*k)**2+4*kappa*sin(.5*k)**2
def beat(l):
    return theta(l)+theta(C-l)-pi
def coeff(l):
    low=mode(l)
    high=mode(C-l)
    return sum(e[i]*.1*low[i+1]*high[i+1]/U[i] for i in range(4))/4
def summary(l):
    z=coeff(l)
    return dict(l=l,low=theta(l),high=theta(C-l),miss=beat(l),real=z.real,imag=z.imag,mag=abs(z))
e=[1.,1.-dt*dt*(.8-.2*log(A))]
e+=e[::-1]
ls=root(beat,1e-9,.01)
ks=root(lambda k:lam(k)-ls,0,.1)
if __name__=='__main__':
    print(e,summary(ls),ks,2*pi/ks,summary(lam(2*pi/150)))
def energy(a,b):
    # Diagnostic positive kinetic and spatial terms plus log potential at slice a.
    # Two transverse parities. Shift the initial half-step velocity convention identically.
    n=len(a)//2
    t=0
    for j,v in enumerate(a):
        i=j%n
        off=j-i
        t+=.5*((v-b[j])/dt)**2+.5*v*v*(1.1-.2*log(abs(v)))
        t+=.5*(2*(1+kappa)*(a[(j+n)%(2*n)]-v)**2+(a[off+(i+5)%n]-v)**2+
               kappa*(a[off+(i+1)%n]-v)**2)
    return t/(2*n)
def evolve(n,blocks,amp,phase,low_sign=1,high_sign=1,packet=False,standing=False):
    k=2*pi/n*(9 if packet else 1)
    l=lam(k)
    lo,hi=mode(l),mode(C-l)
    phi=exp(1j*phase)
    sigma=[(-1)**(j//n+j%n) for j in range(2*n)]
    def init(t):
        x=[]
        for j,s in enumerate(sigma):
            z=exp(1j*k*(j%n))
            window=(.5+.5*cos(2*pi*(j%n)/n))**8 if packet else 1.
            if standing:z=complex(sqrt(2)*z.real)
            x.append(amp*window*(low_sign*(lo[t+1]*z).real+s*high_sign*(hi[t+1]*phi*z.conjugate()).real))
        return x
    a,b=init(0),init(-1)
    E=energy([u+s*A for u,s in zip(a,sigma)],[u+s*A for u,s in zip(b,sigma)])
    q=0
    initwr=e[-1]*sum(a)/(2*n)-e[0]*sum(b)/(2*n)
    for t in range(4*blocks):
        u=U[t%8]
        cur=.2*log(abs(u))-.8
        z=[]
        accum=0.
        for j,v in enumerate(a):
            i=j%n
            off=j-i
            lap=4*(1+kappa)*(a[(j+n)%(2*n)]-v)
            lap+=a[off+(i+5)%n]+a[off+(i-5)%n]-2*v
            lap+=kappa*(a[off+(i+1)%n]+a[off+(i-1)%n]-2*v)
            bg=sigma[j]*u
            nl=.2*((bg+v)*log1p(v/bg)-v)
            accum+=nl
            z.append(2*v-b[j]+dt**2*(lap+cur*v+nl))
        q+=e[t%4]*accum/(2*n)
        b,a=a,z
    W=e[-1]*sum(a)/(2*n)-e[0]*sum(b)/(2*n)
    rate=q/(4*blocks*amp**2)
    expected=low_sign*high_sign*sum((coeff(l)*phi*exp(1j*beat(l)*i)).real for i in range(blocks))/blocks
    return dict(n=n,blocks=blocks,amp=amp,phase=phase,low=low_sign,high=high_sign,packet=packet,standing=standing,
      energy=E,rate=rate,expected=expected if not (packet or standing) else None,mean_motion=sum(a)/(2*n),
      wronskian_error=(W-initwr)/(4*blocks*amp**2*dt**2)-rate)
def phase(n):
    z=coeff(lam(2*pi/n))
    return -atan2(z.imag,z.real)
def window(n):
    l=lam(2*pi/n)
    b=beat(l)
    return dict(n=n,**summary(l),fractions={str(i):abs(sin(i*b/2)/(i*sin(b/2))) for i in (10,100,1000,10000)})
def shifted(r):
    # varying complementary high wavenumber and selecting low partner to match time
    kp=ks*r
    h=C-lam(kp)
    k=root(lambda z:theta(lam(z))+theta(h)-pi,1e-6,.02)
    low=mode(lam(k))
    high=mode(h)
    z=sum(e[i]*.1*low[i+1]*high[i+1]/U[i] for i in range(4))/4
    return dict(r=r,low=k,high_offset=kp,q=k-kp,output_lambda=lam(k-kp),
        error=theta(lam(k))+theta(h)-pi,source=abs(z))
def velocity(k):
    h=1e-7
    return (theta(lam(k+h))-theta(lam(k-h)))*.2/(2*h*4*dt)
if __name__=='__main__':
    s=dict(shifted=[shifted(r) for r in (.5,.9,.99,1.01,1.1,1.5)],
           standing=[evolve(1804,8,.01,phase(1804)+p,standing=True) for p in (0,pi)],
           velocity=[velocity(k) for k in (ks,pi-ks)],C=C,kappa=kappa,U=U,e=e,root=summary(ls),k=ks,period=2*pi/ks,
           minimum_neutral=4*kappa*sin(pi/150)**2,minimum_counter=kappa*sin(pi/5)**2/2,
           windows=[window(i) for i in (150,300,900,1804,1806,3608)],
           nonlinear=[evolve(1804,8,h,phase(1804)+p) for p in (0,pi/2,pi) for h in (.1,.01,.001)],
           controls=[evolve(1804*(9 if t else 1),8,.01,phase(1804),x,y,t) for x,y,t in
             ((1,0,False),(0,1,False),(1,1,True),(-1,1,True))],
           short=[evolve(150,m,.001,phase(150)) for m in (8,40,100,200)])
    Path(__file__).with_name('results.json').write_text(json.dumps(s,indent=2)+'\n')
    for r in s['nonlinear']+s['controls']+s['short']:print(r['rate'],r['expected'],r['wronskian_error'],r['energy'],r['mean_motion'])

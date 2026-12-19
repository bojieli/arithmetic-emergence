"""CPU-only experiment. Python 3 standard library."""
from math import pi,sin,cos,log,sqrt,acosh,acos,exp
import json
from pathlib import Path

def R(A,t):
    x=sin(t)
    return 1.1-.2*log(A)+(.2*x*x*log(x)/(1-x*x) if 0<x<1 else (-.1 if x==1 else 0))

def theory(A,N=4096):
    I=J=D=0
    h=pi/2/N
    for i in range(N+1):
        t=i*h
        r=sqrt(R(A,t))
        w=(1 if i in (0,N) else 4 if i%2 else 2)*4*h/3
        I+=w/r
        J+=w*A*A*cos(t)**2*r
        D+=w*.1/r**3/(A*A*(1-.2*log(A)))
    return dict(period=I,action=J,dTdE=D,slope=J*D,sound2=-J*D/I**2)

def quarter(A,l,N):
    def deriv(s,y):
        if not s:return (0,)*4
        t=pi/2*s**4
        h=2*pi*s**3/sqrt(R(A,t))
        f=-h*(l+.8-.2*log(A*sin(t)))
        a,b,c,d=y
        return h*c,h*d,f*a,f*b
    h=1/N
    y=(1.,0.,0.,1.)
    for i in range(N):
        def stage(k,frac):
            return deriv((i+frac)*h,tuple(z+h*frac*v for z,v in zip(y,k)))
        u=deriv(i*h,y)
        v=stage(u,.5)
        w=stage(v,.5)
        x=stage(w,1.)
        y=tuple(z+h*(a+2*b+2*c+d)/6 for z,a,b,c,d in zip(y,u,v,w,x))
    a,b,c,d=y
    return 2*(a*d+b*c),a*d-b*c

def root(f,a,b):
    fa=f(a)
    assert fa*f(b)<=0
    for _ in range(55):
        c=(a+b)/2
        if fa*f(c)>0:a=c
        else:b=c
    return (a+b)/2

def rates(trace,half):
    return dict(halftrace=trace,growth=acosh(max(abs(trace)/2,1))/half,
                phase_gap=acos(max(-1,min(1,-trace/2)))/half)
def continuum(A):
    d=theory(A)
    checks=[]
    for N in (128,256,512,1024):
        z,det=quarter(A,0,N)
        l=1e-4
        slope=(quarter(A,l,N)[0]**2-quarter(A,-l,N)[0]**2)/(2*l)
        checks.append(dict(N=N,det_error=det-1,neutral_error=z+2,relative_slope_error=slope/d['slope']-1))
    assert abs(checks[-1]['relative_slope_error'])<1e-5
    d.update(A=A,checks=checks,probes=[dict(k=k,**rates(quarter(A,k*k,512)[0],d['period']/2)) for k in (.001,.01,.1,.2,.3,.4,.5,.6)])
    return d

def force(u):
    return u*(.1*log(max(1e-100,u*u))-1)
def orbit(m,F,zero=False):
    assert m%2==0
    dt=.2/F
    def wave(b):
        A=exp(5*(1-b))
        x=[A*(1-.5*dt*dt*b) if zero else A,A]
        for _ in range(2*m):
            x.append(2*x[-1]-x[-2]+dt*dt*force(x[-1]))
        return x[1:]
    def err(b):
        x=wave(b)
        return x[m//2] if zero else x[m//2]+x[m//2-1]
    b0=(pi/(m*dt))**2
    b=root(err,.6*b0,1.4*b0)
    return wave(b)
def trace(x,m,dt,l):
    a,b,c,d=1,0,0,1
    for u in x[:m]:
        g=2-dt*dt*(l+.8-.2*log(abs(u)))
        a,b,c,d=g*a-c,g*b-d,a,b
    return a+d
def lam(L,F):
    return 4*(1.01*F*F-.01)*sin(pi/(L*F))**2+sin(pi/(5*L*F))**2
def sampled(m,F):
    dt=.2/F
    x=orbit(m,F)
    h=lambda l:trace(x,m,dt,l)
    probes=[dict(L=L,l=lam(L,F),**rates(h(lam(L,F)),m*dt)) for L in (10,16,24,32,40,64,80,160,320)]
    grid=[i*.002 for i in range(201)]
    g=[h(t)+2 for t in grid]
    edges=[root(lambda t:h(t)+2,a,b) for a,b,u,v in zip(grid,grid[1:],g,g[1:]) if u*v<0]
    err=max(abs(x[i]+x[i+m]) for i in range(m))/x[0]
    assert err<1e-9
    return dict(m=m,F=F,A_sample=x[0],zero_orbit_A=orbit(m,F,True)[0],min_abs=min(map(abs,x)),
                antiperiodicity_error=err,edges=edges,**rates(h(0),m*dt),probes=probes)
def nonlinear(L,F,eps):
    m=16*F
    dt=.2/F
    N=5*L*F
    A=orbit(m,F)[0]
    mode=[cos(2*pi*i/N) for i in range(N)]
    D=1.01*F*F-.01
    def evolve(p,q):
        a=[A+p*z for z in mode]
        b=[A+q*z for z in mode]
        for _ in range(m):
            c=[2*u-b[i]+dt**2*(force(u)+D*(a[i-5]+a[(i+5)%N]-2*u)+.25*(a[i-1]+a[(i+1)%N]-2*u)) for i,u in enumerate(a)]
            b,a=a,c
        return a,b
    tr=0
    for j,(p,q) in enumerate(((eps,0),(0,eps))):
        plus,minus=evolve(p,q)[j],evolve(-p,-q)[j]
        tr+=sum((u-v)*z for u,v,z in zip(plus,minus,mode))/(N*eps)
    target=trace(orbit(m,F),m,dt,lam(L,F))
    return dict(L=L,F=F,eps=eps,target=target,measured=tr,error=tr-target)
def clipped(m,F,floor):
    x=orbit(m,F,True)
    # Enforce the exact odd reflection zero. Floating-point root finding leaves roundoff.
    residual=x[m//2]
    x[m//2]=0.
    dt=.2/F
    def tr(l):
        a,b,c,d=1,0,0,1
        for u in x[:m]:
            k=.8-.2*log(abs(u)) if u else 1-.1*log(floor)
            g=2-dt*dt*(l+k)
            a,b,c,d=g*a-c,g*b-d,a,b
        return a+d
    return dict(m=m,F=F,floor=floor,residual=residual,edge_error=tr(.2)+2,**rates(tr(0),m*dt))
def static(F,l):
    # Response to +1 constant drive in the tangent acceleration.
    m=16*F
    x=orbit(m,F)
    dt=.2/F
    def propagate(a,b,rhs):
        y=[a]
        for u in x[:m]:
            g=2-dt*dt*(l+.8-.2*log(abs(u)))
            a,b=g*a-b+dt*dt*rhs,a
            y.append(a)
        return a,b,y
    a,c,_=propagate(1,0,0)
    b,d,_=propagate(0,1,0)
    u,v,_=propagate(0,0,1)
    det=(1-a)*(1-d)-b*c
    p=((1-d)*u+b*v)/det
    q=((1-a)*v+c*u)/det
    i,j,y=propagate(p,q,1)
    return dict(F=F,l=l,mean=sum(y[:-1])/m,peak=max(map(abs,y)),
                periodicity_error=max(abs(i-p),abs(j-q)),det=det)
if __name__=='__main__':
    data=dict(clipped=[clipped(16*F,F,floor) for F in (1,2,4,8,16) for floor in (1e-12,1e-40,1e-100)],
            static=[static(F,l) for F in (1,2,8,32) for l in (0,1e-6,1e-4,.01,.1,.2)],
            continuum=[continuum(A) for A in (.1,.5,1,2,10)],
            sampled=[sampled(m,1) for m in (14,18,20)]+[sampled(16*F,F) for F in (1,2,4,8,16,32,64)],
            nonlinear=[nonlinear(L,F,e) for F in (1,2) for L in (10,24,80) for e in (1e-4,1e-5,1e-6)],
            zero_secants={str(e):force(e)/e for e in (1e-4,1e-8,1e-16,1e-32,1e-48,1e-60)})
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
    for d in data['continuum']:print(d['A'],d['period'],d['sound2'],d['checks'][-1])
    for d in data['sampled']:print(d['m'],d['F'],d['A_sample'],d['edges'],d['phase_gap'],d['growth'])
    for d in data['nonlinear']:
        if d['eps']==1e-6:print(d)

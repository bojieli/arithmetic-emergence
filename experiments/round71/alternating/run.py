"""Standard library, fixed spatial stencil and separate time refinement."""
from math import sin,cos,pi,sqrt,log,exp,acos,acosh
from pathlib import Path
import json
lx=sin(pi/5)**2
def lam(k):
    return 4*sin(k/2)**2+sin(k/10)**2
def root(f,a,b):
    fa=f(a)
    assert fa*f(b)<=0,(fa,f(b))
    for _ in range(50):
        c=(a+b)*.5
        if f(c)*fa>0:a=c
        else:b=c
    return .5*(a+b)
def info(q,t):
    return dict(trace=q,growth=acosh(max(1,abs(q)/2))/t,
        phase_freq=acos(max(-1,min(1,-q/2)))/t,
        steady_freq=acos(max(-1,min(1,q/2)))/t,steady_det=2-q)
def continuum(A,l,N=512,C=5):
    # y=(a,b,c,d,p,q,int a,int p,t), homogeneous columns and unit acceleration.
    b0=C+1-.2*log(A)
    def rhs(s,y):
        if not s:return (0.,)*9
        t=pi/2*s**4
        x=sin(t)
        r=b0+.1+.2*x*x*log(x)/(1-x*x) if x<1 else b0
        h=2*pi*s**3/sqrt(r)
        g=-h*(l+.8-.2*log(A*x))
        a,b,c,d,p,q,u,v,z=y
        return h*c,h*d,g*a,g*b,h*q,g*p+h,h*a,h*p,h
    y=(1.,0.,0.,1.,0.,0.,0.,0.,0.)
    for i in range(N):
        def step(f,k):
            return rhs((i+f)/N,tuple(z+f*v/N for z,v in zip(y,k)))
        u=rhs(i/N,y)
        v=step(.5,u)
        w=step(.5,v)
        x=step(1.,w)
        y=tuple(z+(a+2*b+2*c+d)/(6*N) for z,a,b,c,d in zip(y,u,v,w,x))
    a,b,c,d,p,q,u,v,z=y
    return dict(A=A,l=l,T=4*z,Neumann=c,mean=(v-q*u/c)/z,det_error=a*d-b*c-1,
                **info(2*(a*d+b*c),2*z))
def force(u):
    return u*(.1*log(max(1e-100,u*u))-1)
def orbit(m,dt):
    def sol(b):
        A=exp(5*(6-b))
        a=[A if m%2==0 else A*(1-.5*b*dt*dt),A]
        for _ in range(2*m):
            a.append(2*a[-1]-a[-2]+dt*dt*(force(a[-1])-5*a[-1]))
        return a
    def err(b):
        a=sol(b)
        j=(m+1)//2
        return (a[j]+a[j+1])/a[1]
    v=4*sin(pi/(2*m))**2/dt**2
    y=sol(root(err,.9*v,1.1*v))
    assert max(abs(y[i]+y[i+m]) for i in range(m))/y[1]<1e-10
    return y
def sampled(m,dt,y,l):
    def evolve(a,b,r):
        z=[a]
        for u in y[1:m+1]:
            g=2-dt*dt*(l+.8-.2*log(abs(u)))
            a,b=g*a-b+dt*dt*r,a
            z.append(a)
        return a,b,z
    a,c,_=evolve(1,0,0)
    b,d,_=evolve(0,1,0)
    p,q,_=evolve(0,0,1)
    det=(1-a)*(1-d)-b*c
    i=((1-d)*p+b*q)/det
    j=((1-a)*q+c*p)/det
    u,v,z=evolve(i,j,1)
    return dict(l=l,mean=sum(z[:-1])/m,initial=[i,j],bc_error=max(abs(u-i),abs(v-j)),**info(a+d,m*dt))
def counter():
    # ground state in z harmonic 1, y constant. Perron iteration on 2I-H.
    def H(x):
        return [(1-.5*cos(2*pi*i/5))*x[i]-.25*(x[i-1]+x[(i+1)%5]) for i in range(5)]
    x=[1]*5
    for _ in range(150):
        v=[2*a-b for a,b in zip(x,H(x))]
        n=sqrt(sum(a*a for a in v))
        x=[a/n for a in v]
    h=H(x)
    mu=sum(a*b for a,b in zip(x,h))
    err=max(abs(a-mu*b) for a,b in zip(h,x))
    k=root(lambda k:lam(k)-mu+.1,0,pi)
    return dict(vector=x,eigenvalue=mu,error=err,k=k,l=5+mu-lam(k))
def modes():
    return dict(ordinary=0,counter=counter()['l'],ordinary_small=lam(.01),carrier=5,
                sideband=5-lam(pi/12),transverse=5+lx,mixed=5+lx-lam(5*pi/32),
                mixed_opposite=5+lx-lam(-5*pi/32))
def discrete(m,dt):
    y=orbit(m,dt)
    p=lambda l:sampled(m,dt,y,l)
    grid=[4.95+i*.002 for i in range(151)]
    cross=[root(lambda l:p(l)['trace']+2,a,b) for a,b in zip(grid,grid[1:]) if (p(a)['trace']+2)*(p(b)['trace']+2)<0]
    return dict(m=m,dt=dt,A=y[1],min_abs=min(map(abs,y)),edges=cross,probes={k:p(l) for k,l in modes().items()})
def nonlinear(m,eps,mode):
    dt=.2
    y=orbit(m,dt)
    N=320
    phase=dict(ordinary=0,sideband=pi/20,carrier=0,mixed=pi/32,mixed_opposite=-pi/32)[mode]
    mixed=mode.startswith('mixed')
    l=(0 if mode=='ordinary' else 5-lam(5*phase)) +lx*mixed
    P=sampled(m,dt,y,l)
    base=[(-1)**w for i in range(5) for w in range(N)]
    phi=[cos(w*phase+i*2*pi/5*mixed)*(1 if mode=='ordinary' else (-1)**w) for i in range(5) for w in range(N)]
    norm=sum(v*v for v in phi)
    def evolve(e):
        a=[y[1]*s+e*P['initial'][0]*v for s,v in zip(base,phi)]
        b=[y[0]*s+e*P['initial'][1]*v for s,v in zip(base,phi)]
        z=[]
        for _ in range(m):
            z.append(sum(u*v for u,v in zip(a,phi))/norm)
            r=[]
            for j,t in enumerate(a):
                w=j%N
                i=j-w
                small=a[(j-N)%(5*N)]+a[(j+N)%(5*N)]+a[i+(w-1)%N]+a[i+(w+1)%N]-4*t
                big=a[i+(w-5)%N]+a[i+(w+5)%N]-2*t
                r.append(2*t-b[j]+dt*dt*(force(t)+.25*small+big+e*phi[j]))
            b,a=a,r
        return sum(z)/m,sum(u*v for u,v in zip(a,phi))/norm
    e=eps*y[1]
    a,b=evolve(e)
    c,d=evolve(-e)
    return dict(m=m,mode=mode,l=l,eps=eps,target=P['mean'],mean=(a-c)/(2*e),
                error=(a-c)/(2*e)-P['mean'],closure=(b-d)/(2*e)-P['initial'][0])
def critical(N):
    a=root(lambda z:continuum(z,0,N)['Neumann'],10,200)
    return dict(N=N,A=a,probes=[continuum(a,l,N) for l in (.01,.001,.0001,1e-5,modes()['mixed'])])
def spatial(F):
    B=1.01*F*F-.01
    C=4*B+1
    sol=lambda a,l:continuum(a,l,1024,C)
    A=root(lambda z:sol(z,0)['Neumann'],90,130)
    k=5*pi/32
    delta=lx-4*B*sin(k/(2*F))**2-sin(k/(10*F))**2
    mix=sol(A,C+delta)
    w=sol(A,.001)
    return dict(F=F,C=C,A=A,delta=delta,mixed_growth=mix['growth'],residue=.001*w['mean'],
        speed2=w['steady_freq']**2/.001,peak_spatial_energy=C*A*A/2,T=w['T'],
        ordinary_det=w['steady_det'],mixed_trace=mix['trace'],stable=w['steady_freq']>0)

if __name__=='__main__':
    out=dict(counter=counter(),spatial=[spatial(f) for f in (1,2,4,8,16,32)],continuum={k:continuum(1,v) for k,v in modes().items()},
             discrete=[discrete(m*f,.2/f) for m in (6,7) for f in (1,2,4,8)],
             critical=[critical(n) for n in (128,256,512,1024)],
             nonlinear=[nonlinear(m,e,p) for m in (6,7) for e in (1e-4,1e-5,1e-6)
                        for p in ('ordinary','sideband','carrier','mixed','mixed_opposite')])
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
    for k,v in out['continuum'].items():print(k,v['l'],v['trace'],v['growth'],v['mean'])
    for v in out['discrete']:
        p=v['probes']
        print(v['m'],v['A'],v['edges'],p['ordinary']['growth'],p['ordinary']['mean'],p['carrier']['phase_freq'],p['mixed']['growth'])
    for v in out['critical']:print(v['N'],v['A'],[u['mean']*u['l'] for u in v['probes']])
    for v in out['nonlinear']:
        if v['eps']==1e-6:print(v)

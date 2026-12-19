"""Standard library, fixed spatial stencil and separate time refinement."""
from math import atan2, sin,cos,pi,sqrt,log,exp,acos,acosh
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
def continuum(A,l,N=512,C=15):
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
def orbit(m,dt,C):
    def sol(b):
        A=exp(5*(1+C-b))
        a=[A if m%2==0 else A*(1-.5*b*dt*dt),A]
        for _ in range(2*m):
            a.append(2*a[-1]-a[-2]+dt*dt*(force(a[-1])-C*a[-1]))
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
def eig(a):
    n=len(a)
    for _ in range(200*n*n):
        r,p,q=max((abs(a[i][j]),i,j) for i in range(n) for j in range(i))
        if r<1e-13:break
        t=.5*atan2(2*a[p][q],a[p][p]-a[q][q])
        u,v=cos(t),sin(t)
        for i in range(n):
            a[i][p],a[i][q]=u*a[i][p]+v*a[i][q],-v*a[i][p]+u*a[i][q]
        for i in range(n):
            a[p][i],a[q][i]=u*a[p][i]+v*a[q][i],-v*a[p][i]+u*a[q][i]
    assert r<1e-13
    return sorted(a[i][i] for i in range(n))
def transverse(z,y,X=10,Y=50):
    a=[[0.]*X for i in range(X)]
    for i in range(X):
        # y unit step shifts z by x; stride 5 leaves z invariant.
        a[i][i]=3-.5*cos(2*pi*(y/Y+z*i/5))+4*sin(5*pi*y/Y)**2
        for j,w in ((1,.25),(-1,.25),(5,1),(-5,1)):a[i][(i+j)%X]-=w
    return eig(a)
def space():
    z0=[];z1=[]
    for z in range(5):
        for y in range(50):
            for l in transverse(z,y):
                for j in range(20):
                    (z1 if z else z0).append(l+lam(10*pi*j/20))
    def describe(x):
        x.sort()
        return dict(size=len(x),lo=x[0],hi=x[-1],second=x[1],sym_error=max(abs(u+v-15) for u,v in zip(x,x[::-1])))
    return describe(z0),describe(z1)
def edges(m,dt,C):
    y=orbit(m,dt,C)
    assert min(map(abs,y))>1e-50
    def H(sign):
        h=[[0.]*m for _ in range(m)]
        for i in range(m):
            h[i][i]=2/dt**2-.8+.2*log(abs(y[i+1]))
            for j in (i+1,i-1):h[i][j%m]-=(1 if 0<=j<m else sign)/dt**2
        return eig(h)
    return H(1),H(-1)
def discrete(m,dt,C):
    y=orbit(m,dt,C)
    p,a=edges(m,dt,C)
    l=[0,.001,.1,1,C/2,C-.1,C]
    return dict(m=m,dt=dt,C=C,peak=y[1],minimum=min(map(abs,y)),periodic=p,anti=a,
                probes=[sampled(m,dt,y,x) for x in l])
def tune(m,C=15):
    t=2*sin(pi/(2*m))/sqrt(C)
    dt=root(lambda s:edges(m,s,C)[0][0],.98*t,1.01*t)
    y=orbit(m,dt,C)
    p,a=edges(m,dt,C)
    return dict(m=m,C=C,dt=dt,peak=y[1],minimum=min(map(abs,y)),lower=p[0],upper=a[0],
                probes=[sampled(m,dt,y,x) for x in (1e-5,.01,C)])
def critical(C,N):
    A=root(lambda z:continuum(z,0,N,C)['Neumann'],90,130)
    return dict(A=A,C=C,N=N,energy=C*A*A/2,
       probes=[continuum(A,l,N,C) for l in (1e-5,.001,.1,1,C/2,C-.1,C)],
       offsets=[continuum(A*r,0,N,C) for r in (.99,.999,1.001,1.01)])
def tune_kappa():
    C=15-edges(4,.2,15)[0][0]
    k=(C-12)/12
    y=orbit(4,.2,C)
    h=edges(4,.2,C)
    return dict(C=C,kappa=k,samples=y,periodic=h[0],anti=h[1],
       probes=[sampled(4,.2,y,l) for l in (1e-5,.001,.1,1,C/2,C-.1,C)],
       offsets=[dict(delta=d,p=edges(4,.2,C+12*d)[0][0]) for d in (-.001,-.0001,.0001,.001)])
if __name__=='__main__':
    s=dict(tune_kappa=tune_kappa(),space=space(),critical=[critical(15,n) for n in (128,256,512,1024)],
           refinement=[critical(11+4*(1.01*f*f-.01),512) for f in (2,4,8)],
           sampled=[discrete(m,.2,15) for m in (3,4)],
           tuned=[tune(m) for m in (3,4,5,6,8,12,16)],
           fixed=[discrete(m,.2/f,11+4*(1.01*f*f-.01)) for m,f in ((6,2),(7,4),(8,8))])
    Path(__file__).with_name('results.json').write_text(json.dumps(s,indent=2)+'\n')
    print(s['space'])
    for v in s['critical']:
        print(v['A'],v['probes'][0]['mean']*1e-5,v['probes'][0]['steady_freq']**2/1e-5)
    for v in s['sampled']+s['fixed']:
        print(v['m'],v['dt'],v['C'],v['peak'],v['periodic'][0],v['anti'][:2],v['probes'][0]['mean'],v['probes'][0]['growth'])
    for v in s['tuned']:
        print(v['m'],v['dt'],v['peak'],v['lower'],v['upper'],v['probes'][0]['mean']*1e-5,v['probes'][-1]['phase_freq'])

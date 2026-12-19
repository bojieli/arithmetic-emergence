"""Independent checks by scalar Sturm recursion and a weighted half-line model."""
from math import pi, sin, cos, exp, log, sqrt, fsum
import json
from pathlib import Path

def zero(f,a,b):
    v=f(a)
    assert v*f(b)<0
    for _ in range(56):
        m=(a+b)/2
        if f(m)*v>0:a=m
        else:b=m
    return (a+b)/2

def sturm():
    h=.2
    def quarter(A):
        u=[A,A]
        for i in range(8):
            x=u[-1]
            u.append(2*x-u[-2]+h*h*x*(.2*log(abs(x))-1))
        return u[1:]
    A=zero(lambda a:sum(quarter(a)[-2:]),1.4,1.5)
    p=quarter(A)[:-1]
    def count(l,DN):
        diag=[2+h*h*(.2*log(x)-.8-l) for x in p]
        diag[0]+=DN;diag[-1]-=DN
        b=0;n=0
        for x in diag:
            q=x-b
            n+=q<0
            b=1/q
        return n
    eig={}
    for kind,DN in [('DN',1),('ND',-1)]:
        a,b=-.1,.3
        assert count(a,DN)==0 and count(b,DN)==1
        for _ in range(40):
            m=(a+b)/2
            if count(m,DN):b=m
            else:a=m
        eig[kind]=(a+b)/2
    assert abs(eig['ND']-.2)<1e-11 and abs(eig['DN']-.01833935)<1e-8
    return dict(A=A,quarter=p,eigenvalues=eig,lambda_floor=1-.1*log(1e-100))

def period(A,w,eps,N):
    s=log(A)
    def value(i):
        t=i*pi/(2*N)
        x=sin(t)
        R=1.1-.2*s+eps*sin(w*s)
        if i==N:R=1-.2*s+eps*(sin(w*s)+w/2*cos(w*s))
        elif i:
            y=log(x)
            R+=x*x/(cos(t)**2)*(.2*y-2*eps*cos(w*(s+y/2))*sin(w*y/2))
        return 1/sqrt(R)
    return (2*pi/N)/3*fsum((1 if i in (0,N) else (4 if i%2 else 2))*value(i) for i in range(N+1))

def test(d,eps):
    w=2*pi/d
    details=[]
    for N in [128,512,2048]:
        h=1e-5
        details.append(dict(N=N,T=period(1,w,eps,N),
            slope=(period(exp(h),w,eps,N)-period(exp(-h),w,eps,N))/(2*h)))
    assert eps*w>.2 and eps*(1+w/2)<1
    return dict(d=d,eps=eps,frequency=w,derivative_margin=eps*w-.2,restoring_margin=1-eps*(1+w/2),period=details)

def infinite():
    d=zero(lambda d:fsum((j*j-1)*exp(-d*j*j) for j in range(60)),.35,.40)
    h=lambda j:d*(1-j*j)
    g=lambda j:exp(h(j))
    f=lambda j:.2*fsum(-h(k)*g(k) for k in range(j+1,42))
    weights=[f(j)/(g(j)-g(j+1)) for j in range(30)]
    w=2*pi/d
    ratio=lambda u:-1+.2*u-.02*(sin(w*u)+w/2*cos(w*u))
    err=[]
    for j in range(30):
        r=weights[j]*(g(j+1)/g(j)-1)
        if j:r+=weights[j-1]*(g(j-1)/g(j)-1)
        err.extend(abs(r+ratio(h(j)+u/7)-ratio(u/7)) for u in range(-70,71))
    assert min(weights)>0 and max(err)<1e-10
    return dict(**test(d,.02),weights=weights,max_error=max(err),norm2=fsum(g(j)**2 for j in range(40)))
if __name__=='__main__':
    result=dict(sampled=sturm(),finite=test(log(2)/3,.01),infinite=infinite())
    print(result)
    Path(__file__).with_name('results.json').write_text(json.dumps(result,indent=2)+'\n')

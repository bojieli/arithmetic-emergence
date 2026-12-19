"""Independent analytic-envelope check, no routing or nonlinear pilot."""
from math import sin,log,sqrt,pi
from pathlib import Path
import json
L=1.0335520108566278
def travel(k,a,b,N,v=(1.,0.,0.,1.,0.)):
    def rhs(s,y):
        if not s:return (0.,)*5
        x=sin(pi/2*s**4)
        R=1.4+.2*x*x*log(x)/(1-x*x) if x<1 else 1.3
        h=2*pi*s**3/sqrt(R)
        g=h*(.2*log(x)-1.1-k*L)
        u,v,r,t,z=y
        return h*r,h*t,g*u,g*v,h
    h=(b-a)/N
    for i in range(N):
        def step(f,w):return rhs(a+h*(i+f),tuple(x+h*f*r for x,r in zip(v,w)))
        u=rhs(a+h*i,v)
        r=step(.5,u)
        s=step(.5,r)
        t=step(1.,s)
        v=tuple(x+h*(p+2*q+2*m+n)/6 for x,p,q,m,n in zip(v,u,r,s,t))
    return v
def solve(N):
    duration=60*sqrt(1-.35**2/1.01)
    T=travel(0,0,1,N)[4]
    n=int(duration/T)
    tail=duration-n*T
    a,b=0.,1.
    for _ in range(45):
        s=(a+b)/2
        if travel(0,0,s,256)[4]<(tail if n%2 else T-tail):a=s
        else:b=s
    out=[]
    for k in (0,1/4096,1/1024,1/256,1/64,1/16,1/8,.18,.19,.2/L,.197,.20890894205035,.25):
        a,b,c,d,_=travel(k,0,1,N)
        trace=2*(a*d+b*c)
        F=sqrt(1.3+.25*L)
        u,v=1,1j*F
        for i in range(n):
            if i%2:u,v=a*u+b*v,c*u+d*v
            else:u,v=d*u+b*v,c*u+a*v
        if n%2:u,_,v,_,_=travel(k,0,s,N,(u,0,v,0,0))
        else:
            u,_,v,_,_=travel(k,1,s,N,(u,0,-v,0,0))
            v=-v
        out.append(dict(kappa=k,trace=trace,C=d,Sprime=a,power=(abs(u)**2+abs(v)**2)/(1+F**2)))
    return dict(N=N,quarter=T,rows=out)
if __name__=='__main__':
    s=[solve(N) for N in (256,512,1024)]
    Path(__file__).with_name('pilot.json').write_text(json.dumps(s,indent=2)+'\n')

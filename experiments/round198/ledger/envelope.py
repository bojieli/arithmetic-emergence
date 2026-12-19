from base import *
from math import exp
def realspace(c,z,j,width):
    h=.2/c['n'];X=c['M'];W=c['W']
    def env(x):
        u=abs(h*x)/c['sx'];taper=1 if u<=2 else 0 if u>=3 else .5+.5*cos(pi*(u-2))
        return taper*exp(-.5*u*u)*z['cell'][x%5]
    def long(w):
        v=h*w;t=cmath.exp(1j*v*z['q'])
        return exp(-.5*(v/width)**2)*(sqrt((1+j)/2)*t+1j*sqrt((1-j)/2)*t.conjugate())
    x=[env(i) for i in range(-X//2,X//2)];w=[long(i) for i in range(-W//2,W//2)]
    nx=sum(v*v for v in x);nw=sum(abs(v)**2 for v in w)
    def energy(v,d):return sum(abs(a-b)**2 for a,b in zip(v,v[d:]+v[:d]))
    def symbol(d):
        y=sum(2*(1-cos(tau*z['r']*(j%5)*d/5))*v*v for j,v in enumerate(x))
        return (energy(x,d)+y)*nw+energy(w,d)*nx
    a,b,l=[symbol(d) for d in (1,4,5)]
    k=K/c['n']**2;H=1+K-k
    P=nx*sum((((w[(i+5)%W]-w[(i-5)%W])*.5*c['n']).conjugate()*w[i]*complex(*z['prev'])).real/h for i in range(W))
    return dict(norm=nx*nw,blend=k*(.8*a+.2*b),full=k*a+H*l,action=nx*nw*z['prev'][1]/h,P=P)
def mode(r,n,q):return dict(wave(5,r,n,q),cell=profile(5,r,n)[0])

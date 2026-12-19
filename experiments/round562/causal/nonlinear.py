"""Infinite strip via compact physical-space truncation. This checks constants, not the proof."""
import numpy as np
j=np.array([1,4,6,9,11,14,16]);w=np.array([73920,13860,-9240,-2464,2016,264,-231])/625000
m0=.75+6*sum(abs(w));mstar=.75+sum((4+2*np.cosh(j/5))*abs(w))
def test(h,dt):
    # W-axis reduction. Constant in x,y,z, so x,y terms cancel exactly.
    N=round(16/h)
    x=np.arange(-N,N+1)*h
    X=1+.12*np.cos(3*x)+.035*np.sin(2*x)
    d=.08*(abs(x)<=.35)*np.cos(7*x)
    V=-.12*np.sin(5*x)
    e=.18*(abs(x)<=.35)*np.cos(4*x)
    a=5*h
    lam=a**(-.8)
    weight=np.exp(lam*x)
    norm=lambda u:np.linalg.norm(u*weight)
    D,B=norm(d),norm(e)
    def lap(u):
        return (16*(np.roll(u,5)+np.roll(u,-5))-np.roll(u,10)-np.roll(u,-10)-30*u)/(12*a*a)
    def M(u):
        out=.25*u
        for k,c in zip(j,w):out-=c*(np.roll(u,k)+np.roll(u,-k))
        return out
    def accel():
        g=M(X*X)
        return lap(X)-.5*X*g,lap(d)-.5*(d*g+(X+d)*M((2*X+d)*d))
    p,q=accel()
    steps=round(1/dt)
    maxfield=0;close=0
    for i in range(steps):
        V+=.5*dt*p;e+=.5*dt*q
        X+=dt*V;d+=dt*e
        p,q=accel()
        V+=.5*dt*p;e+=.5*dt*q
        maxfield=max(maxfield,abs(X).max(),abs(X+d).max())
        L=(mstar+m0/2)*1.5**2
        Om=np.hypot(lam*(1+.1*(lam*a)**4),np.sqrt(L))
        t=dt*(i+1)
        bound=np.cosh(t*Om)*D+np.sinh(t*Om)*B/Om
        if t>=.25: close=max(close,norm(d)/bound)
    print('h dt max amplitude weighted ratio at 1 max ratio from .25 RMS',h,dt,maxfield,norm(d)/bound,close,np.sqrt(np.mean(d*d)))
    assert maxfield<1.5 and close<1
for h in [1/20,1/40,1/80]:
    for dt in [h/4,h/8]: test(h,dt)

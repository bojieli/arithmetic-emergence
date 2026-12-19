from derive import *
from scipy.optimize import brentq
def tidal(tag,D0,time):
    path,field=pair(tag,D0,1100,silent=True)
    t=np.array(time,dtype=float)
    x,z,v,w=path(t);g=1/np.sqrt(1-v*v)
    def f(dt,dz,perp):
        return 1+field(t[:,None,None]+g[:,None,None]*(dt+v[:,None,None]*dz),
                       x[:,None,None]+g[:,None,None]*(dz+v[:,None,None]*dt),perp)
    p,q=prof[tag[0]][1:3]
    r=p[1:561:2]
    weight=q[1:561:2]*r*r;weight/=weight.sum()
    c,omega=roots_legendre(24)
    rho=f(0,0,0)
    h=2.
    T=(f(h,0,0)-f(-h,0,0))/(2*h)
    Z=(f(0,h,0)-f(0,-h,0))/(2*h)
    TT=(f(h,0,0)+f(-h,0,0)-2*rho)/h**2
    # pull back by inverse SCT: y→X=[y/ρ+b(y/ρ)^2]/[1+2b·y/ρ+b²(y/ρ)^2]
    b=-T/(2*rho)
    d=Z/(2*rho)
    R=r[None,:,None]/rho
    u=R*c
    den=1+2*d*u+(d*d-b*b)*R*R
    correction=f(b*R*R/den,(u+d*R*R)/den,R*np.sqrt(1-c*c)/den)/(rho*den)-1
    actual=(correction@(omega/2))@weight
    est=(TT-(3*T*T+Z*Z)/(2*rho)).ravel()*(weight@(r*r))/(6*rho.ravel()**3)
    print('conformal',tag,actual*1e6,est*1e6)
def front(tag,D0,order):
    path,field=pair(tag,D0,1100,silent=True)
    r0,I=prof[tag[0]][1:3]
    r=r0[1:561:2]
    W=I[1:561:2]*r*r;W/=W.sum()
    c,wt=roots_legendre(order)
    def get(t):
        x,z,v,w=path(t)
        g=1/np.sqrt(1-v*v)
        # front through inertial center at proper offset (D0/2−x−t)/γ(1+v)
        t0=(D0/2-x-t)/(g*(1+v))
        d=np.clip(t0,-r,r)
        mean=0
        for a,b in [(-r,d),(d,r)]:
           dt=((b-a)[:,None]*c+(a+b)[:,None])/2
           avg=field(t+g*dt,x+v*g*dt,0)@wt
           mean+=W@((b-a)*avg/(4*r))
        return (mean-field(t,x,0))*1e6
    t0=brentq(lambda t:D0/2-path(t)[0]-t,D0*.8,D0*1.1)
    print('front',tag,order,'center',t0,'offsets -60,-30,0,30,60',*[get(t0+j) for j in [-60,-30,0,30,60]])
for tag in ['aa','bb','ab','ba']:
    tidal(tag,220,[600,800,1000,1100])
    for order in [6,12]:front(tag,220,order)

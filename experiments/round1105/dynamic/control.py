import numpy as np
# Static harmonic exterior F=r^3/3 and rolling background r=1+.2t
def D(v,h):return (v[2:]-v[:-2])/(2*h)
def L(v,h):return (v[2:]-2*v[1:-1]+v[:-2])/h**2
for h in [.1,.05,.025,.0125]:
 x=np.array([-h,0,h])
 r=(1+.6*x)**(1/3)
 F=r**3/3
 a=r**-4
 chi=np.cos(x)+.08*x
 rr=D(r,h)[0];rx2=L(r,h)[0]
 ctt=L(chi,h)[0]+4*rr*D(chi,h)[0]+(4*rx2+6*rr**2)*chi[1]
 static=ctt-L(r*r*chi,h)[0]
 roll=1+.2*x
 rolling=L(roll**2,h)[0]+D(roll**(-4),h)[0]*D(roll**2,h)[0]
 print(h,L(F,h)[0],static,rolling)
assert abs(static)<1e-4 and abs(rolling+.24)<1e-4
# angular chart n(theta)=cos(theta)1+sin(theta)v in a unit-speed great circle
i=np.arange(5)
v=np.sqrt(2)*np.cos(2*np.pi*i/5);m2=(1-np.cos(2*np.pi/5))/4
def V(t):
 n=np.cos(t)+np.sin(t)*v
 return np.mean((n*n-np.roll(n*n,1))**2)/64
for e in [.01,.005,.0025,.00125]:
 # angular acceleration constructed directly from local action with spatial and temporal coefficients
 x=np.arange(-1,2)*e
 r=1.11+.09*np.sin(x)+.04*x*x
 rt=.15
 theta=1+.3*np.sin(x)-.1*x*x
 thetat=.12
 J=r**-4;B=np.ones(3);C=r**-2
 Jt=((r[1]+e*rt)**-4-(r[1]-e*rt)**-4)/(2*e)
 force=(V(e*theta[1])+V(-e*theta[1])-2*V(0))/(e*e*theta[1])
 accel=(L(theta,e)[0]-C[1]*force-Jt*thetat)/J[1]
 # direct metric d'Alembertian with local mass m
 residual=accel-4*rt/r[1]*thetat+.2*r[1]**4+m2*r[1]**2
 print(e,force,residual)
assert abs(residual)<1.e-6

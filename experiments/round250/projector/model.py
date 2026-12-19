from run import *
def modes(d):
 return [(1,0),(1,17),(2,0),(2,19),(0,3)]
@lru_cache(None)
def profile(d,r,j):
 v=[1.]*5
 for _ in range(400):
  u=[v[i-1]+v[(i+1)%5]+(4+2*cos(2*pi*r*i/5))*v[i] for i in range(5)]
  v=[a/u[0] for a in u]
 lam0=8-u[0] if r else 0.
 k=k0/d**2;w=1+k0-k;t=2*pi*j/(600*d)
 lam=k*(lam0+4*sin(t/2)**2)+4*w*sin(2.5*t)**2
 rev=k*(lam0+4*(.8*sin(t/2)**2+.2*sin(2*t)**2))
 a,b,c,h=1.,0.,0.,1.
 for i in range(4):
  z=2+.04*(f[i]-lam)
  a,b,c,h=z*a-c,z*b-h,a,b
 th=acos((a+h)/2)
 prior=complex((cos(th)-a)/b,-sin(th)/b)
 X=2+.04*(f[0]-lam);Y=2+.04*(f[1]-lam)
 J=.00008*((X*Y-2)*(e[0]*Y+e[1]*X)-(X-Y)*(e[0]-e[1]))/(.8/d*sin(th))
 if not r:J*=(1-lam/(12*(1+k0)))**2
 return v,prior,th,J*rev,J*lam
def target(d,r,j,law):
 v,z,t,short,full=profile(d,r,j)
 return full if law=='full' or (not r and law=='split') else short

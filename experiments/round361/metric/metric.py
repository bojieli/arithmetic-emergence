import numpy as np
from scipy.integrate import solve_ivp
from itertools import product
from math import exp, tanh,cosh,sqrt,sin,cos,pi
shift=np.roll(np.eye(5),-1,axis=0)
def matrix(r,p):
 U=np.exp(1j*p)*shift
 D=np.diag(4-2*np.cos(2*pi*r*np.arange(5)/5))
 return D-U-U.conj().T,-1j*(U-U.conj().T)
def band(r,i,p):
 A,B=matrix(r,p)
 h,v=np.linalg.eigh(A)
 return h[i],np.vdot(v[:,i],B@v[:,i]).real
def ax(r,i):
 vals=np.linalg.eigvalsh(matrix(r,0)[0])
 return 25/np.prod(np.delete(vals-vals[i],i))
def uniform():
 err=0.
 for r,i in product([1,2],range(5)):
  h=band(r,i,0)[0];A=ax(r,i)
  d=.0003
  fd=(band(r,i,d)[0]-h)/d**2
  assert abs(fd-A)<2e-5
  print('r j m curvature finiteDifference accelX/accelW(5-link control n=2,8,32)',r,i,sqrt(h),A,fd,*[(25*n*n+A)/(25*n*n+1) for n in (2,8,32)])
  for a,b,Q in product([-1,0,1],[-1,0,1],[-.4,0,.4]):
   k=exp(2*b*tanh(Q));inv=exp(2*a*tanh(Q))
   freq=np.sqrt(np.linalg.eigvalsh(k*matrix(r,0)[0])[i]*inv)
   light=np.sqrt(k*inv)
   err=max(err,abs(freq/sqrt(h)-exp((a+b)*tanh(Q))),abs(light*sqrt(h)/freq-1))
 print('max clock and light-ruler discrepancy',err)
def release(r,i,direction,width,dt,g,a=1):
 N=2*(int(7*width)+600)+1
 x=np.arange(-(N//2),N//2+1)
 C=np.exp(a*np.tanh(g*x))
 h,v=np.linalg.eigh(matrix(r,0)[0].real)
 cap=np.exp(-.25*(x/width)**2)
 if direction=='X':
  V=2-2*np.cos(2*pi*r*(x%5)/5)
  cap*=v[x%5,i]
 else:V=np.full_like(x,h[i],dtype=float)
 # u=C w. Kinematic variable wdot has identity inertia.
 d=(V+2)*C*C
 t=C[1:]*C[:-1]
 def H(u):
  y=d*u
  y[1:]-=t*u[:-1];y[:-1]-=t*u[1:]
  return y
 u=np.zeros(N);p=cap/np.linalg.norm(cap)
 def stat():
  q=u*C
  e=p*p+V*q*q
  z=.5*np.diff(q)**2
  e[:-1]+=z;e[1:]+=z
  e[0]+=q[0]**2;e[-1]+=q[-1]**2
  return x@e/sum_fast(e),sum_fast(e),max(e[0],e[-1])
 def sum_fast(x):return np.sum(x)
 ini=stat()[0];out=[]
 y=H(u)
 for k in range(1,round(320/dt)+1):
  p-=.5*dt*y
  u+=dt*p
  y=H(u)
  p-=.5*dt*y
  if k in (round(80/dt), round(160/dt), round(320/dt)):
   mid,e,wall=stat()
   out.append([-2*(mid-ini)/(g*(k*dt)**2),abs(e-1),wall])
 return np.array(out)
def fall():
 maxerr=maxwall=maxen=0
 with open('fall.txt','w') as f:
  for r,i,dr in product([1,2],[0,1],['X','W']):
   coef=ax(r,i) if dr=='X' else 1.
   params=[(w,.05,1e-5,1)for w in (40,80,160)]+[(160,.025,1e-5,1),(160,.025,5e-6,1),(160,.025,-5e-6,1),(160,.025,5e-6,-1),(160,.025,5e-6,0)]
   for w,dt,g,a in params:
    q=release(r,i,dr,w,dt,g,a)
    maxwall=max(maxwall,max(q[:,2]));maxen=max(maxen,max(q[:,1]))
    print(r,i,dr,w,dt,g,a,a*coef,*q[:,0],max(q[:,1]),max(q[:,2]),file=f)
    if g==5.e-6 and a==1:
     print('release r band dir prediction T80 T160 T320',r,i,dr,coef,*q[:,0],flush=True)
     maxerr=max(maxerr,abs(q[-1,0]-coef))
 print('max final acceleration discrepancy, energy drift, boundary fraction',maxerr,maxen,maxwall)
def ray(r,j,p0,eps,kind):
 lam=band(r,j,0)[0] if r else 0.
 Z=60.
 def local(px,pw):
  if kind=='continuum':return lam+px*px+pw*pw,2*px,2*pw
  if r:L,d=band(r,j,px)
  else:L,d=4*sin(px/2)**2,2*sin(px)
  return L+4*sin(pw/2)**2,d,2*sin(pw)
 def rhs(w,u):
  x,px,pw=u
  R=sqrt(x*x+w*w);h,hx,hw=local(px,pw)
  gain=-2*h*eps/(hw*R**3*cosh(eps/R)**2)
  return hx/hw,gain*x,gain*w
 s=solve_ivp(rhs,[-Z,Z],[1,0,p0],rtol=1.e-11,atol=[1.e-13,1.e-18,1.e-15],method='DOP853',max_step=.5)
 assert s.success
 x,px,pw=s.y[:,-1]
 h,hx,hw=local(px,pw);h0,_,hw0=local(0.,p0)
 v=hw0/(2*sqrt(h0))
 ratio=-(hx/hw)*v*v/(eps*2*Z/sqrt(1+Z*Z))
 pred=1. if not r or kind=='continuum' else ax(r,j)
 return v,pred,ratio
def lens():
 with open('rays.txt','w') as f:
  for r,j in [(0,0),(1,0),(2,0),(1,1),(2,1)]:
   for p in (.1,.2):
    for kind in ('lattice','continuum'):
     vals=[]
     for eps in (1e-5,1e-6,1e-7):
      v,pred,q=ray(r,j,p,eps,kind);vals.append(q)
     print(r,j,p,kind,v,pred,*vals,file=f)
     if p==.1 and kind=='lattice':print('ray r j v predicted measured',r,j,v,pred,*vals,flush=True)
if __name__=='__main__':uniform();fall();lens()

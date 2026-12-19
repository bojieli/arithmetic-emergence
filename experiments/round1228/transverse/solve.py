import numpy as np,csv
from scipy.special import gamma,roots_genlaguerre
from scipy.interpolate import PchipInterpolator
from numpy.polynomial import Polynomial
from functools import lru_cache
c=np.sqrt(.95)
t=np.arange(1025)/4
tr=np.arange(1409)/4
mass=lambda k:np.sqrt((1-np.cos(2*np.pi*k/5))/4)
S=Polynomial([0.,0.,0.,10.,-15.,6.])
def pulse(u,r,sine):
 s=np.clip((c*u-96)/64,0,1)
 b=r-1;area=b+b*b*(181/462)
 if sine:
  b=2*area/(1+np.sqrt(1+1.5*area))
  F=np.sin(np.pi*s)**2
  I=s/2-np.sin(2*np.pi*s)/(4*np.pi)
  J=3*s/8-np.sin(2*np.pi*s)/(4*np.pi)+np.sin(4*np.pi*s)/(32*np.pi)
  return (64/c)*(2*b*I+b*b*J),1+b*F
 a=np.minimum(s,1-s)*2
 f=((1+b*S)**2-1).integ()
 return 32/c*np.where(s<=.5,f(a),2*f(1)-f(a)),1+b*S(a)
@lru_cache(None)
def path(r,sine):
 dt=np.zeros_like(t)
 for _ in range(7):
  shift,rho=pulse(t-dt,r,sine)
  dt-=(2*dt-shift)/(1+rho**2)
 assert np.max(abs(2*dt-pulse(t-dt,r,sine)[0]))<1e-11
 return dt
def quad(d,n,rotation):
 if not d:return np.array([0.]),np.array([1.])
 x,w=roots_genlaguerre(n,d/2-1)
 z=np.exp(-1j*rotation)
 w=w*np.exp((1-z*z)*x)*z**d/gamma(d/2)
 keep=abs(w)>1e-17
 return z*z*2*x[keep],w[keep]
def integral(k,d,W,n,rot=np.pi/8):
 m=mass(k)
 q2,w=quad(1,n,rot);p2,s=quad(d,n,rot)
 q=c*np.sqrt(q2[:,None])/12;p2=c*c*p2[None,:]/W**2
 O=np.sqrt(m*m+q*q+p2);beta=p2/(m*m+p2)
 fwd=(w[:,None]*s*(1+m/O)/2).ravel()
 rev=(w[:,None]*s*(1-m/O)/2).ravel()
 O=O.ravel();Z=O*np.broadcast_to(beta,(len(w),len(s))).ravel();G=(q*beta).ravel()
 def calc(times,delay):
  y=[]
  for start in range(0,len(times),128):
   sl=slice(start,start+128)
   a=-1j*times[sl,None]*O
   if delay is not None:
    b=delay[sl,None]
    v=np.exp(a+1j*b*Z)*np.cos(b*G)
   else:v=np.exp(a)
   y.append(v@fwd+np.conj(v@rev))
  return np.concatenate(y)
 return calc
def save(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def phase(y):return -np.unwrap(np.angle(y/y[0]))
@lru_cache(None)
def pairs(r,sine,start):
 T=t+path(r,sine)
 a=start*4
 i,j=np.where(T[None,a:]-T[a:,None]>=32-1e-10)
 i+=a;j+=a
 return i,j,1e6/(T[j]-T[i])
def stat(r,sine,start,x):
 i,j,g=pairs(r,sine,start)
 e,f=[(z[j]-z[i])*g for z in x]
 gap=f-e
 peak=lambda z:z[abs(z).argmax()]
 return dict(light=peak(e),heavy=peak(f),gap=peak(gap),bad=np.sum(np.maximum.reduce([abs(e),abs(f),abs(gap)])>500),n=len(e))
def solve(d,W,n,savehist=False):
 fs=[integral(k,d,W,n) for k in [1,2]]
 sr=np.array([f(tr,None) for f in fs])
 R=[PchipInterpolator(phase(z),tr,extrapolate=False) for z in sr]
 rows=[];data={'rest':sr}
 for r in [.8,1.25]:
  for sine in range(1+int(W==12)):
   delay=path(r,sine);T=t+delay
   y=np.array([f(T,delay) for f in fs])
   yh=np.array([f(T,None) for f in fs])
   data[f'{r}_{sine}']=y
   e=np.array([g(phase(a))-T for g,a in zip(R,y)])
   assert np.isfinite(e).all()
   p=np.array([phase(a)-phase(b) for a,b in zip(y,yh)])
   steps=np.concatenate([np.diff(phase(z)) for z in [*sr,*y]])
   amp=min(abs(sr).min(),abs(y).min())
   dt=delay[960]
   for start in [200,0]:
    stats=stat(r,sine,start,e)
    rows.append(dict(d=d+1,W=W,nodes=n,r=r,sine=sine,start=start,delay=dt,err1=e[0,960],err2=e[1,960],phase1=p[0,960],phase2=p[1,960],wide1=-dt*d*c*c/(W*mass(1))**2,wide2=-dt*d*c*c/(W*mass(2))**2,amp=amp,minstep=steps.min(),maxstep=steps.max(),signal=int(amp>.05 and steps.min()>0 and steps.max()<np.pi),**stats))
 return rows,data
def cases():return [(0,12)]+[(d,W) for d in [1,2] for W in [12,24,48,96,192]]
if __name__=='__main__':
 rows=[];grid=[]
 for d,W in cases():
  print(d,W,flush=True)
  r,h=solve(d,W,64)
  s,l=solve(d,W,40)
  np.savez_compressed(f'data/{d}_{W}.npz',**h)
  rows.extend(r)
  grid.append(dict(d=d+1,W=W,signals=max(abs(h[k]-l[k]).max() for k in h),ages=max(abs(a[k]-b[k]) for a,b in zip(r,s) for k in ['err1','err2']),rates=max(abs(a[k]-b[k]) for a,b in zip(r,s) for k in ['light','heavy','gap'])))
 save('scores',rows);save('grid',grid)

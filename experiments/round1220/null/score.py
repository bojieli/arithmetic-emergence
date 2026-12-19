from run import *
from scipy.interpolate import PchipInterpolator,CubicSpline
from functools import lru_cache
import csv
def save(name,data):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
def line(T,X,K,W,L=2560):
 n=int(10*L/(2*np.pi*W))+1
 k=np.arange(-n,n+1)*2*np.pi/L;w=W*np.sqrt(2*np.pi)/L*np.exp(-.5*(W*k)**2)
 m=mass(K);om=np.hypot(m,c*k);f=(1+m/om)/2
 return np.exp(1j*(X[:,None]*k-T[:,None]*om))@(w*f)+np.exp(1j*(X[:,None]*k+T[:,None]*om))@(w*(1-f))
@lru_cache(None)
def analytic(r,W,K):
 x,T,rho=paths(r)
 z=reference(T,np.broadcast_to(offsets,T.shape),K,W)
 grid=np.arange(-640,640)
 a,b,e=coords(256,grid,r)
 g=line(a,b,K,W)
 return z,g,e
def ph(z):return -np.unwrap(np.angle(z/z[0]))
def rates(x,tau,start):
 w=np.arange(4*start,len(t))
 i,j=np.where(tau[w][None,:]-tau[w][:,None]>=32-1e-10)
 i=w[i];j=w[j]
 errors=[1e6*(a[j]-a[i])/(tau[j]-tau[i]) for a in x]
 e,f=errors;d=f-e
 peak=lambda z:z[np.argmax(abs(z))]
 return dict(first=peak(e),second=peak(f),gap=peak(d),bad=sum(np.maximum.reduce([abs(e),abs(f),abs(d)])>500),n=len(i))
def score():
 rows=[];times=[]
 for key in cases():
  if not name(key).exists():continue
  j,r,m,d,W,tilt=key
  pos,T,rho=paths(r)
  s=np.load(name(key));Z=s['hist'];grid=s['grid']
  X=np.arange(-640,640)
  meta=dict(h=2.**-j,r=r,tangent=m,div=d,W=W,tilt=tilt)
  diffs=[];pe=[];ce=[]
  for K in (1,2):
   z,g,e=analytic(r,W,K)
   q=Z[:,:,2*K-2]+1j*Z[:,:,2*K-1];f=grid[2*K-2]+1j*grid[2*K-1]
   P=ph(q[:,0]);delta=P-ph(z[:,0])
   rows.append(dict(**meta,K=K,center=max(abs(q[:,0]-z[:,0])),offaxis=np.max(abs(q[:,1:]-z[:,1:])),phase=max(abs(delta)),phase_final=delta[-1],field_rel=np.linalg.norm(f-g)/np.linalg.norm(g),field_max=max(abs(f-g)),rho=np.max(abs(Z[:,:,4]-rho)),rho_grid=max(abs(grid[4]-e)),amp=min(abs(q[:,0])),lo=min(np.diff(P)),hi=max(np.diff(P))))
   if r==1:continue
   tr=np.arange(352*4+1)/4
   pp=ph(reference(tr,np.zeros_like(tr),K,W))
   diffs.append(CubicSpline(pp,tr)(P)-T[:,0])
   if W==12 and d==4:
    rest=np.load(name((j,1,m,4,12,0)))['hist'][:,0,:]
    p0=ph(rest[:,2*K-2]+1j*rest[:,2*K-1])
    # If detector age exceeds t=256 use a separate longer stationary integration.
    if P[-1]>p0[-1]:p0=long_rest(j,K)
    pe.append(PchipInterpolator(p0,tr[:len(p0)])(P)-T[:,0])
    ce.append(CubicSpline(p0,tr[:len(p0)])(P)-T[:,0])
  if r==1:continue
  for calib,p in [('free spline',diffs),('matched pchip',pe),('matched spline',ce)]:
   if p:
    for start in [0,184]:times.append(dict(**meta,calib=calib,start=start,**rates(p,T[:,0],start)))
 save('fields',rows);save('rates',times)
@lru_cache(None)
def long_rest(j,K):
 # Exact transfer matrix for homogeneous oscillator subject to the same symplectic time steps.
 h=2.**-j;dt=h/4;n=round(1280/h)
 k=2*np.pi*np.fft.fftfreq(n,h);m=mass(K);om=np.sqrt(m*m+4*B*np.sin(.5*h*k)**2/h**2)
 good=abs(k)<10/12
 k=k[good];om=om[good];w=np.sqrt(2*np.pi)*12/1280*np.exp(-.5*(12*k)**2)
 alpha=1/(2-np.cbrt(2))
 q=np.ones_like(k)+0j;p=-1j*m*q
 for step in [alpha,1-2*alpha,alpha]:
  a=dt*step;p-=.5*a*om**2*q;q+=a*p;p-=.5*a*om**2*q
 theta=np.arccos(q.real);I=np.arange(1409)[:,None]*(.25/dt)
 return ph((np.cos(theta*I)+1j*q.imag/np.sin(theta)*np.sin(theta*I))@w)
if __name__=='__main__':score()

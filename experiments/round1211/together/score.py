from jobs import *
import numpy as np,csv
from scipy.interpolate import PchipInterpolator,CubicSpline
out=[]
for h,d,a,sign,kind in tasks():
 if kind==0:continue
 q,r=[np.loadtxt(name(h,d,a,sign,l)) for l in (kind,0)]
 assert np.all(q[:,6]==q[:,10]) and np.all(r[:,6]==r[:,10])
 t=q[:,0];dt=t[1]-t[0];assert len(t)==865 and dt==.25
 x=q[:,6];v=np.diff(x)/dt/np.sqrt(.95)
 assert max(abs(v))<1
 tau=np.r_[0,np.cumsum(np.sqrt(1-v*v)*dt)]
 w=np.where((t>=128)&(t<=208))[0]
 i,l=np.where(tau[w][None,:]-tau[w][:,None]>=32);i=w[i];l=w[l]
 def rate(z):return 1e6*(z[l]-z[i])/(tau[l]-tau[i])
 def peak(z):return z[np.argmax(abs(z))]
 speed=np.polyfit(t[w],x[w],1)[0]/np.sqrt(.95)
 amp=[];steps=[];errors=[];spl=[];lab=[]
 for o in (7,11):
  phases=[]
  for data in (r,q):
   z=data[:,o]+1j*data[:,o+1]
   ph=-np.unwrap(np.angle(z/z[0]))
   amp.append(min(abs(z/z[0])));steps.extend(np.diff(ph));phases.append(ph)
  p,y=phases
  age=PchipInterpolator(p,t,extrapolate=False)(y)
  assert np.isfinite(age[:833]).all()
  errors.append(rate(age-tau));spl.append(rate(age-CubicSpline(p,t)(y)));lab.append(rate(age-t))
 e,f=errors;gap=f-e
 ret=min(q[w,9])
 bad=(abs(e)>500)|(abs(f)>500)|(abs(gap)>500)
 rec=dict(h=h,d=d,a=a,sign=sign,kind=kind,speed=speed,first=peak(e),second=peak(f),gap=peak(gap),bad=bad.sum(),n=len(i),ret=ret,amp=min(amp),slow=min(steps),fast=max(steps),interp=np.max(np.abs(spl)),minLab=np.min(np.abs(lab)),maxwork=np.max(abs(q[:,1]-q[0,1]-q[:,2]))/q[0,1],maxv=max(abs(v)))
 rec['passed']=int(not bad.any() and speed>.14 and ret>.5 and min(amp)>.05 and min(steps)>0 and max(steps)<np.pi)
 print(*[round(z,4) for z in rec.values()])
 out.append(rec)
with open('scores.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=out[0]);w.writeheader();w.writerows(out)

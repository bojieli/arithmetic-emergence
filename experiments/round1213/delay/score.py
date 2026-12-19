from jobs import *
import csv,numpy as np
from scipy.interpolate import PchipInterpolator,CubicSpline
def peak(z):return z[np.argmax(abs(z))]
def measure(h,kind,delay,sign):
 q=np.loadtxt(name(h,kind,delay,sign))
 r=np.loadtxt(name(h,0,64,0))
 t=q[:,0];assert np.all(q[:,6]==q[:,10])
 end=208+delay
 w=np.where((t>=delay+128)&(t<=end))[0]
 assert len(w)==321
 v=np.diff(q[:,6])*4/np.sqrt(.95)
 assert max(abs(v))<1
 age=np.r_[0,np.sqrt(1-v*v).cumsum()/4]
 i,j=np.where(age[w][None,:]-age[w][:,None]>=32)
 i=w[i];j=w[j]
 def rate(z):return 1e6*(z[j]-z[i])/(age[j]-age[i])
 e=[];a=[];steps=[];sens=[];elapsed=[];lab=[]
 for o in (7,11):
  ph=[]
  for s in [r,q]:
   z=s[:,o]+1j*s[:,o+1]
   x=-np.unwrap(np.angle(z/z[0]))
   a.append(min(abs(z/z[0])));steps.extend(np.diff(x));ph.append(x)
  T=PchipInterpolator(ph[0],r[:,0],extrapolate=False)(ph[1])
  assert np.isfinite(T[w]).all()
  e.append(rate(T-age));elapsed.append(T[w[-1]]-T[w[0]])
  sens.append(max(abs(rate(T-CubicSpline(ph[0],r[:,0])(ph[1])))))
  lab.append(min(abs(rate(T-t))))
 e1,e2=e;g=e2-e1
 failed=(abs(e1)>500)|(abs(e2)>500)|(abs(g)>500)
 speed=np.polyfit(t[w],q[w,6],1)[0]/np.sqrt(.95)
 ret=min(q[w,9]);drift=max(abs(q[:,1]-q[0,1]-q[:,2]))/q[0,1]
 early=max(abs(q[:4*delay+1,:]-r[:4*delay+1,:]).ravel())
 x=abs(e1)+0
 for y in [e2,g]:x=np.maximum(x,abs(y))
 m=np.argmax(x)
 stats=dict(h=h,kind=kind,delay=delay,sign=sign,speed=speed,first=peak(e1),second=peak(e2),gap=peak(g),bad=sum(failed),n=len(i),maxi=t[i[m]],maxj=t[j[m]],ret=ret,releaseE=q[w[0],9],amp=min(a),minstep=min(steps),maxstep=max(steps),maxv=max(abs(v)),minLab=min(lab),proper=age[w[-1]]-age[w[0]],reading1=elapsed[0],reading2=elapsed[1],maxwork=drift,precheck=early,sensitivity=max(sens),passed=int(not failed.any() and abs(speed)>.14 and ret>.5 and min(a)>.05 and min(steps)>0 and max(steps)<np.pi))
 if delay==0 and sign==1:
  old=np.loadtxt(f'../../round1211/together/data/{h}_4_1_1_{kind}.dat')
  print('R1211 reproduction',h,kind,max(abs(q-old).ravel()))
  np.testing.assert_allclose(q,old,atol=1e-12,rtol=0)
 return stats,np.stack([e1,e2,g]),q
rows=[]
for h,k,delay,sign in jobs:
 if sign!=1:continue
 a,u,f=measure(h,k,delay,1)
 b,v,g=measure(h,k,delay,-1)
 print('R',*[round(a[key],6) for key in 'h kind delay speed first second gap bad n maxi maxj ret amp passed'.split()])
 print('Parity max displacement phase channel and peak error',max(abs(f[:,6]+g[:,6])),max(abs(f[:,[7,8,11,12]]-g[:,[7,8,11,12]]).ravel()),max(abs(u-v).ravel()))
 rows.extend([a,b])
with open('scores.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

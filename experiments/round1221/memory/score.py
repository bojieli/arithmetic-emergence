from run import *
from scipy.interpolate import PchipInterpolator
import csv
rows=[]
for h,a,r,sine in cases():
 if r==1 or not name(h,a,r,sine).exists() or not name(h,a,1,0).exists():continue
 z=np.load(name(h,a,r,sine))['q'];s=np.load(name(h,a,1,0))['q']
 t=z[:,0];x=z[:,6];b=np.diff(x)*4/np.sqrt(.95);assert max(abs(b))<1
 tau=t+x/np.sqrt(.95);pred=32*area(r)/np.sqrt(.95)
 assert abs(tau[-1]-t[-1]-pred)<1e-7
 amp=[];steps=[];ages=[]
 for o in [7,11]:
  pp=[]
  for data in [s,z]:
   q=data[:,o]-1j*data[:,o+1];p=np.unwrap(np.angle(q/q[0]))
   pp.append(p);amp.append(min(abs(q/q[0])));steps.extend(np.diff(p))
  p,y=pp
  age=PchipInterpolator(p,s[:,0],extrapolate=False)(y)
  assert np.isfinite(age).all()
  ages.append(age)
 for start in [200,0]:
  w=np.where(t>=start)[0]
  i,j=np.where(tau[w][None,:]-tau[w][:,None]>=32-1e-10);i=w[i];j=w[j]
  def rate(y):return 1e6*(y[j]-y[i])/(tau[j]-tau[i])
  def peak(y):return y[abs(y).argmax()]
  e,f=[rate(age-tau) for age in ages]
  gap=f-e;bad=np.maximum.reduce([abs(e),abs(f),abs(gap)])>500
  v=np.polyfit(t[w],z[w,16],1)[0]/np.sqrt(.95)
  rec=dict(h=h,A=a,r=r,sine=sine,start=start,offset=pred,age1=ages[0][960]-240,age2=ages[1][960]-240,displacement=pred*np.sqrt(.95),centroid=z[960,16],speed=v,first=peak(e),second=peak(f),gap=peak(gap),bad=bad.sum(),n=len(i),amp=min(amp),ret=min(z[w,17]),drift=max(abs(z[:,1]/z[0,1]-1)),minstep=min(steps),maxstep=max(steps),rhoStart=z[w[0],15],maxoffset=max(max(abs(u[w]-tau[w])) for u in ages),maxgap=max(abs(ages[0][w]-ages[1][w])))
  rec['ok']=int(not bad.any() and min(amp)>.05 and min(steps)>0 and max(steps)<np.pi)
  rows.append(rec);print(*[round(rec[k],6) for k in ['h','A','r','sine','start','offset','age1','age2','displacement','centroid','speed','first','second','gap','bad']])
if len(rows)==32:
 with open('scores.csv','w') as f:
  wr=csv.DictWriter(f,fieldnames=rows[0]);wr.writeheader();wr.writerows(rows)

from run import *
from scipy.interpolate import PchipInterpolator,CubicSpline
import csv
rows=[]
for h,d,a,r in cases():
 if not name(h,d,a,r).exists() or not name(h,d,a,1).exists():continue
 z=np.load(name(h,d,a,r))['q'][:1025];s=np.load(name(h,d,a,1))['q']
 t=z[:,0];x=z[:,6];b=np.diff(x)*4/np.sqrt(.95);assert max(abs(b))<1
 tau=t+x/np.sqrt(.95)
 approx=np.r_[0,np.cumsum(.125*(z[:-1,15]+z[1:,15])*np.sqrt(1-b*b))]
 amp=[];steps=[];ages=[];sens=[]
 for o in [7,11]:
  pp=[]
  for data in [s,z]:
   q=data[:,o]-1j*data[:,o+1];p=np.unwrap(np.angle(q/q[0]))
   pp.append(p);amp.append(min(abs(q/q[0])));steps.extend(np.diff(p))
  p,y=pp
  age=PchipInterpolator(p,s[:,0],extrapolate=False)(y)
  assert np.isfinite(age).all()
  ages.append(age);sens.append(age-CubicSpline(p,s[:,0])(y))
 for start in [184,0]:
  w=np.where(t>=start)[0]
  i,j=np.where(tau[w][None,:]-tau[w][:,None]>=32-1e-10);i=w[i];j=w[j]
  def rate(z):return 1e6*(z[j]-z[i])/(tau[j]-tau[i])
  def peak(q):return q[abs(q).argmax()]
  e,f=[rate(age-tau) for age in ages]
  gap=f-e;bad=np.maximum.reduce([abs(e),abs(f),abs(gap)])>500
  v=np.polyfit(t[w],z[w,16],1)[0]/np.sqrt(.95)
  rec=dict(h=h,d=d,A=a,r=r,start=start,target=(r*r-1)/(r*r+1),speed=v,first=peak(e),second=peak(f),gap=peak(gap),bad=bad.sum(),n=len(i),amp=min(amp),ret=min(z[w,17]),drift=max(abs(z[:,1]/z[0,1]-1)),minstep=min(steps),maxstep=max(steps),rhoStart=z[w[0],15],background=max(abs(z[:,14]-z[:,15])),sensitivity=max(abs(peak(rate(u))) for u in sens),tauCheck=peak(rate(approx-tau)),age=tau[-1]-tau[w[0]],reading1=ages[0][-1]-ages[0][w[0]],reading2=ages[1][-1]-ages[1][w[0]])
  rec['ok']=int(not bad.any() and min(amp)>.05 and min(steps)>0 and max(steps)<np.pi)
  rows.append(rec);print(*[round(rec[k],6) for k in ['h','d','A','r','start','target','speed','first','second','gap','bad','amp','ret','background','tauCheck']])
if len(rows)==40:
 with open('scores.csv','w') as f:
  wr=csv.DictWriter(f,fieldnames=rows[0]);wr.writeheader();wr.writerows(rows)

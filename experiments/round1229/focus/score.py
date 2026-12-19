from run import *
from scipy.interpolate import PchipInterpolator
import csv
rows=[]
for h,d,r,chirp in cases():
 if r==1 or not name(h,d,r,chirp).exists() or not name(h,d,1,chirp).exists():continue
 z=np.load(name(h,d,r,chirp))['q'];s=np.load(name(h,d,1,chirp))['q']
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
  if np.min(np.diff(p))<=0:
   print('Abstain on nonmonotone calibration',h,d,r,chirp,o,np.min(np.diff(p)))
   break
  age=PchipInterpolator(p,s[:,0],extrapolate=False)(y)
  assert np.isfinite(age).all()
  ages.append(age)
 if len(ages)<2:continue
 for start in [200,0]:
  w=np.where(t>=start)[0]
  i,j=np.where(tau[w][None,:]-tau[w][:,None]>=32-1e-10);i=w[i];j=w[j]
  def rate(y):return 1e6*(y[j]-y[i])/(tau[j]-tau[i])
  def peak(y):return y[abs(y).argmax()]
  e,f=[rate(age-tau) for age in ages]
  gap=f-e;bad=np.maximum.reduce([abs(e),abs(f),abs(gap)])>500
  v=np.polyfit(t[w],z[w,16],1)[0]/np.sqrt(.95)
  rec=dict(h=h,div=d,r=r,chirp=chirp,start=start,offset=pred,age1=ages[0][960]-240,age2=ages[1][960]-240,displacement=pred*np.sqrt(.95),centroid=z[960,16],speed=v,first=peak(e),second=peak(f),gap=peak(gap),bad=bad.sum(),n=len(i),amp=min(amp),ret=min(z[w,17]),drift=max(abs(z[:,1]/z[0,1]-1)),minstep=min(steps),maxstep=max(steps),rhoStart=z[w[0],15],maxoffset=max(max(abs(u[w]-tau[w])) for u in ages),maxgap=max(abs(ages[0][w]-ages[1][w])))
  rec['ok']=int(not bad.any() and min(amp)>.05 and min(steps)>0 and max(steps)<np.pi)
  rec.update(min1=min(abs(e)),min2=min(abs(f)),endpoint=int(max(abs(u[960]-tau[960]) for u in ages)<=.05),posok=int(abs(z[960,16]-pred*np.sqrt(.95))<=.25),locok=int(min(z[w,17])>.5),miss=max(z[:,20]),meanerr=max(abs(z[:,14]-z[:,15])),ret240=z[960,17],min_neutral_removed=min(z[:,18]/z[0,18]),loc240=z[960,9],maxPostVel=max(abs(np.diff(z[800:,16])))*4/np.sqrt(.95))
  rec.update(restRet=min(s[w,17]),relative=min(z[w,17]*z[w,18]/z[0,18]),restRelative=min(s[w,17]*s[w,18]/s[0,18]))
  rows.append(rec);print(*[round(rec[k],6) for k in ['h','div','r','chirp','start','offset','age1','age2','displacement','centroid','speed','first','second','gap','bad']])
if rows:
 with open('scores.csv','w') as f:
  wr=csv.DictWriter(f,fieldnames=rows[0]);wr.writeheader();wr.writerows(rows)

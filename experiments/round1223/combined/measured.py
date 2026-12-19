from run import *
from scipy.interpolate import PchipInterpolator
import csv
rows=[]
for h,a,r,d in cases():
 if r==1 or not name(h,a,r,d).exists() or not name(h,a,1,d).exists():continue
 z=np.load(name(h,a,r,d))['q'];s=np.load(name(h,a,1,d))['q']
 t=z[:,0];x=z[:,6];b=np.diff(x)*4/np.sqrt(.95)
 tau=t+x/np.sqrt(.95)
 def integ(v,speed):
  return np.r_[0,np.cumsum(.125*(v[:-1]+v[1:])*np.sqrt(1-speed*speed))]
 ages=[]
 for o in [7,11]:
  def phase(q):
   y=q[:,o]-1j*q[:,o+1]
   return np.unwrap(np.angle(y/y[0]))
  ages.append(PchipInterpolator(phase(s),s[:,0],extrapolate=False)(phase(z)))
 def norm(q):return np.sqrt(q[:,14]**2+2*np.sum(q[:,[7,8,11,12]]**2,axis=1)/(1-q[:,20]))
 moving=integ(z[:,14],b)
 for label,alpha in [('analytic',tau),('raw',moving),('mean',PchipInterpolator(integ(s[:,14],0),s[:,0],extrapolate=False)(moving)),('rms',PchipInterpolator(integ(norm(s),0),s[:,0],extrapolate=False)(integ(norm(z),b)))]:
  assert np.isfinite(alpha).all()
  for start in [200,0]:
   w=np.where(t>=start)[0]
   i,j=np.where(tau[w][None,:]-tau[w][:,None]>=32-1e-10);i=w[i];j=w[j]
   def rate(z):return 1e6*(z[j]-z[i])/(alpha[j]-alpha[i])
   def peak(z):return z[abs(z).argmax()]
   e,f=[rate(age-alpha) for age in ages]
   gap=f-e;bad=np.maximum.reduce([abs(e),abs(f),abs(gap)])>500
   rec=dict(h=h,ab=d,A=a,r=r,law=label,start=start,first=peak(e),second=peak(f),gap=peak(gap),bad=bad.sum(),n=len(i),offset240=alpha[960]-240,prediction=alpha[-1]-alpha[w[0]],reading1=ages[0][-1]-ages[0][w[0]],reading2=ages[1][-1]-ages[1][w[0]])
   rows.append(rec)
   if h==.125 and a==1 :print(*[round(v,4) if not isinstance(v,str) else v for v in rec.values()])
if len(rows)==96:
 with open('measured.csv','w') as f:
  wr=csv.DictWriter(f,fieldnames=rows[0]);wr.writeheader();wr.writerows(rows)

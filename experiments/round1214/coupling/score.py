from run import *
from scipy.interpolate import PchipInterpolator,CubicSpline
import csv
out=[]
bound=1-.75*np.exp(-.5)*(1+.7*(1+np.sqrt(5))/2)
assert bound>0
print('lower potential multiplier',bound)
ref=list(csv.DictReader(open('../../round1211/together/scores.csv')))
for h,d,a,eta in cases():
 if eta<0:continue
 if not path(h,d,a,eta).exists():continue
 q,r=[np.load(path(h,d,a,v))['q'] for v in [eta,-1]]
 t=q[:,0];w=np.where((t>=128)&(t<=208))[0];x=q[:,6]
 v=np.diff(x)*4/np.sqrt(.95);assert max(abs(v))<1
 tau=np.r_[0,np.cumsum(np.sqrt(1-v*v)/4)]
 i,j=np.where(tau[w][None,:]-tau[w][:,None]>=32);i=w[i];j=w[j]
 def rate(z):return (z[j]-z[i])*1e6/(tau[j]-tau[i])
 def peak(z):return z[abs(z).argmax()]
 def speed(n):return np.polyfit(t[w],q[w,n],1)[0]/np.sqrt(.95)
 amp=[];steps=[];err=[];interp=[]
 for o in [7,11]:
  phases=[]
  for b in [r,q]:
   z=b[:,o]-1j*b[:,o+1];p=np.unwrap(np.angle(z/z[0]))
   phases.append(p);amp.append(min(abs(z/z[0])));steps.extend(np.diff(p))
  p,y=phases;assert np.diff(p).min()>0
  age=PchipInterpolator(p,t,extrapolate=False)(y)
  err.append(rate(age-tau))
  interp.append(rate(age-CubicSpline(p,t)(y)))
 e,f=err;gap=f-e
 fail=np.maximum.reduce([abs(e),abs(f),abs(gap)])>500
 invalid=not np.isfinite(gap).all()
 ret=min(q[w,9]);s=speed(6)
 row=dict(h=h,d=d,A=a,eta=eta,speed=s,v1=speed(14),v2=speed(15),first=peak(e),second=peak(f),gap=peak(gap),fail=len(i) if invalid else fail.sum(),n=len(i),ret=ret,amp=min(amp),slow=min(steps),fast=max(steps),interp=np.max(np.abs(interp)),work=max(abs(q[:,1]-q[0,1]-q[:,2]))/q[0,1],momentum=max(abs(q[:,3]-q[:,4]))/q[0,1],invalid=invalid)
 row['passed']=int(not invalid and not fail.any() and s>.14 and ret>.5 and min(amp)>.05 and min(steps)>0 and max(steps)<np.pi)
 if eta==0:
  z=[v for v in ref if [float(v[k]) for k in ('h','d','a','kind','sign')]==[h,d,a,1,1]]
  if z:assert max(abs(float(z[0][k])-row[k]) for k in ('speed','first','second','gap'))<1e-5
 print(h,d,a,eta,*[round(row[k],5) for k in ['speed','v1','v2','first','second','gap','ret','amp','fail','passed']])
 out.append(row)
if len(out)==34:
 with open('scores.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=out[0]);w.writeheader();w.writerows(out)

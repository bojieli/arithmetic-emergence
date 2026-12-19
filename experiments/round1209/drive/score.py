from run import *
import numpy as np,csv
from scipy.interpolate import PchipInterpolator,CubicSpline
c=np.sqrt(.95)
def proc(k,w,l,h,j,mode):
 a=np.loadtxt(filename(k,w,l,h,j))
 r=np.loadtxt(filename(k,w,'rest',h,j))
 assert len(a)==len(r)==865
 o=6 if mode=='energy' else 10
 def phase(d):
  q=d[:,o+1]+1j*d[:,o+2]
  z=-np.unwrap(np.angle(q))
  return z-z[0],abs(q)/abs(q[0])
 p,amp=phase(a);p0,amp0=phase(r)
 n=833
 t=a[:n,0];i=512
 x=a[:n,o];v=np.diff(x)*4/c
 assert max(abs(v))<1 and min(np.diff(p0))>0
 tau=np.r_[0,np.cumsum(np.sqrt(1-v*v)/4)]
 age=PchipInterpolator(p0,r[:,0],extrapolate=False)(p[:n])
 spl=CubicSpline(p0,r[:,0])(p[:n])
 assert np.isfinite(age).all()
 fit=np.polyfit(t[i:],x[i:],1)[0]/c
 u=a[:n,3]/a[:n,1]
 dP=(a[:n,3]-a[:n,4])/a[0,1]
 dE=(a[:n,1]-a[0,1]-a[:n,2])/a[0,1]
 row=dict(mode=mode,name=l,width=w,k=k,h=h,div=j,speed=fit,maxv=max(abs(v)),pathSpread=np.std(v[i:]),bulk=c*u[-1],work=a[n-1,2]/a[0,1],imp=a[n-1,4]/a[0,1],Ediff=max(abs(dE)),Pdiff=max(abs(dP)),amp=min(amp[:n]),retain=min(a[i:n,o+3]),stepMin=min(np.diff(p[:n])),stepMax=max(np.diff(p[:n])),driveAge=age[i],driveTau=tau[i],driveResidual=age[i]-tau[i],whole=((age[-1]-age[i])/(tau[-1]-tau[i])-1)*1e6)
 return t[i:],tau[i:],age[i:],spl[i:],row
def top(a):return a[np.argmax(abs(a))]
def score_pair(w,l,h,j,mode):
 t,t1,a1,s1,r1=proc(1,w,l,h,j,mode);_,t2,a2,s2,r2=proc(2,w,l,h,j,mode)
 i,b=np.where(np.minimum(t1[None,:]-t1[:,None],t2[None,:]-t2[:,None])>=32)
 def D(x):return x[b]-x[i]
 def rates(x,y):return 1e6*D(x-y)/D(y)
 e1,e2=rates(a1,t1),rates(a2,t2)
 gap=e2-e1;raw=1e6*D(a2-a1)/D((t1+t2)/2)
 for r,a,T,s,e in [(r1,a1,t1,s1,e1),(r2,a2,t2,s2,e2)]:
  r.update(worst=top(e),bad=sum(abs(e)>500),labWorst=top(rates(a,t)),labBest=min(abs(rates(a,t))),cadence=top(e-rates(s,T)))
 pair=dict(mode=mode,name=l,width=w,h=h,div=j,speedDiff=r2['speed']-r1['speed'],pairs=len(i),gap=top(gap),raw=top(raw),badPair=sum(abs(gap)>500),union=sum((abs(gap)>500)|(abs(e1)>500)|(abs(e2)>500)))
 return [r1,r2],pair,(e1,e2,gap)
def save(name,rows):
 with open(name+'.csv','w') as f:
  wr=csv.DictWriter(f,fieldnames=rows[0]);wr.writeheader();wr.writerows(rows)
if __name__=='__main__':
 rows=[];pairs=[]
 for k,w,l,h,j in jobs:
  if k!=1:continue
  for mode in ['energy','intensity']:
   rr,p,_=score_pair(w,l,h,j,mode)
   rows.extend(rr);pairs.append(p)
   print(mode,l,w,h,j,*[round(x,6) for x in [rr[0]['speed'],rr[1]['speed'],rr[0]['worst'],rr[1]['worst'],p['gap'],p['raw'],p['union']/p['pairs']]])
 save('fields',rows);save('pairs',pairs)

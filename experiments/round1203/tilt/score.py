from run import *
import numpy as np,csv
from scipy.interpolate import CubicSpline,PchipInterpolator
t=np.arange(481)/8;tau=t/np.sqrt(1.25)
i,j=np.where(tau[None,:]-tau[:,None]>=20)
def peak(z):
 rates=1e6*(z[j]-z[i])/(tau[j]-tau[i])
 ix=np.argmax(abs(rates))
 return rates[ix],t[i[ix]],t[j[ix]],np.sqrt(np.mean(rates**2))
def save(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def read(k,h,m,e,dt=8,q=2):
 data=np.loadtxt(label(k,h,m,e,dt,q))
 np.testing.assert_array_equal(data[:,0],t)
 z=data[:,1]+1j*data[:,2];p=-np.unwrap(np.angle(z))
 assert min(abs(z)/abs(z[0]))>.05 and min(np.diff(p))>0 and max(np.diff(p))<np.pi
 return p-p[0],data
def measure(k,h,m,e,dt=8,q=2):
 x,_=read(k,h,0,e,dt);y,_=read(k,h,m,e,dt,q)
 dp=y-CubicSpline(t,x)(tau)
 d=PchipInterpolator(x,t,extrapolate=False)(y)-tau
 assert np.isfinite(d).all()
 dc=CubicSpline(x,t)(y)-tau
 return dp,d,y,dc
def add(z):
 p,l,r,rms=peak(z)
 return dict(peak=p,start=l,end=r,rms=rms)
rows=[];pairs=[];diag=[];control=[]
for k,h,m,e,dt,q in jobs:
 key=dict(k=k,h=h,mode=m,edge=e,div=dt,quality=q)
 y,a=read(k,h,m,e,dt,q)
 diag.append(dict(**key,amp=min(np.hypot(a[:,1],a[:,2]))/np.hypot(*a[0,1:3]),step=min(np.diff(y)),E0=a[0,3],energyDrift=max(abs(a[:,3]/a[0,3]-1)),retention=min(a[:,4]),Y=max(a[:,5]),edgePhase=max(abs(y-read(k,h,m,0)[0])) if dt==8 and q==2 else None))
 if not m:continue
 dp,d,y,dc=measure(k,h,m,e,dt,q)
 rows.append(dict(**key,phaseMax=max(abs(dp)),phaseEnd=dp[-1],ageEnd=d[-1],whole=d[-1]/tau[-1]*1e6,**add(d),cadence=peak(d-dc)[0]))
 if k==2:
  dp1,d1,_,_=measure(1,h,m,e,dt,q)
  pairs.append(dict(h=h,mode=m,edge=e,div=dt,quality=q,ageEnd=d[-1]-d1[-1],whole=(d[-1]-d1[-1])/tau[-1]*1e6,**add(d-d1)))
 if e:
  ref=measure(k,h,m,0 if dt==8 and q==2 else 1)
  test='exchange' if dt==8 and q==2 else ('time' if dt==16 else 'launch')
  control.append(dict(**key,test=test,dPhase=max(abs(dp-ref[0])),dAge=max(abs(d-ref[1])),**add(d-ref[1])))
print('eligible',len(i))
for name,table in [('rates',rows),('pairs',pairs),('fields',diag),('controls',control)]:
 save(name,table)
 if name=='fields':continue
 for r in table:
  if r['edge'] or name=='controls':
   print(name,*[f'{v:.8g}' if isinstance(v,float) else v for v in r.values()])
for k in (1,2):
 a,b=[np.fromfile(f'data/tilt{k}_{q}.bin').reshape(2,-1,5) for q in (1,2)]
 print('launch U,P refinement',k,np.max(abs(a-b),axis=(1,2)),'edge tails',np.max(abs(b[:,-1]),axis=-1))
 assert np.max(abs(b[:,-1]))<1e-12
 for m in [1,2]:
  rates=[r for r in rows if r['edge'] and r['k']==k and r['mode']==m and r['div']==8 and r['quality']==2]
  for col in ('phaseMax','peak'):
   f=np.abs([r[col] for r in rates])
   print('orders',k,m,col,np.log2(f[:-1]/f[1:]))

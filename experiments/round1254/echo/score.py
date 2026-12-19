from run import *
from scipy.interpolate import PchipInterpolator
import csv
from functools import lru_cache
def save(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
@lru_cache(None)
def raw(h,lag,s,T=3072):
 return np.load(path(h,lag,s,T))['q']
def signal(a,m,method):
 f=lambda p:a[p+m+'r']-1j*a[p+m+'i']
 mass=.4156269377774534 if m=='a' else .3594356706798569
 z=f('')
 if method=='positive':z=.5*(z+1j*f('d')/mass)
 p=-np.unwrap(np.angle(z/z[0]));p[0]=0
 d=np.diff(p);assert d.min()>0 and d.max()<np.pi and min(abs(z/z[0]))>.05
 return p,min(abs(z/z[0])),d.min(),d.max()
def residual(h,lag,s,method,end=3072,reference=3104):
 a=raw(h,lag,s,end)[:6145];ref=raw(h,0,0,reference)
 t=a['t'];T=t+s*delay(t,lag)
 y=[]
 for m in 'ab':
  p=signal(a,m,method)[0];q=signal(ref,m,method)[0]
  e=PchipInterpolator(q,ref['t'],extrapolate=False)(p)
  assert np.isfinite(e).all()
  y.append(e-T)
 return t,T,np.array([*y,y[1]-y[0]])
def score(t,T,y):
 assert np.diff(T).max()<.511 and np.diff(T).min()>.489
 # Secants >=65 can split into two qualifying shorter secants.
 worst=0;first=np.inf
 for d in range(62,135):
  g=T[d:]-T[:-d]
  v=np.where(g>=32-1e-10,1e6*(y[d:]-y[:-d])/g,0)
  i=np.argmax(abs(v))
  if abs(v[i])>abs(worst):worst=v[i];l=t[i];r=t[i+d]
  failures=np.flatnonzero(abs(v)>500)
  if len(failures):first=min(first,t[d+failures[0]])
 assert 135*.489>65
 z=np.flatnonzero(abs(y)>.05)
 return dict(peak=worst,l=l,r=r,peak32=max(abs(y[64:]-y[:-64]))*1e6/32,rms=np.mean(y*y)**.5,age=max(abs(y)),final=y[-1],first=first,agefail=t[z[0]] if len(z) else np.inf)
def analyze():
 rows=[];checks=[];compare=[]
 forecast=np.genfromtxt('../../round1250/susceptibility/cancel.csv',delimiter=',',names=True)
 for key in jobs():
  h,lag,s,T=key
  a=raw(*key)
  vals=np.array([signal(a,m,method)[1:] for m in 'ab' for method in ['positive','raw']])
  old=0
  if not lag and T!=3200:
   name=0 if not s else .02*s
   prev=np.genfromtxt(f'../../round1253/late/data/{h}_4_reduced_{name}.csv',delimiter=',',names=True)
   old=max(max(abs(prev[k]-a[k])) for k in prev.dtype.names)
  checks.append(dict(h=h,lag=lag,s=s,end=T,amp=min(vals[:,0]),stepmin=min(vals[:,1]),stepmax=max(vals[:,2]),launch=min(a['inner']/a['non'][0]),current=min(a['inner']/a['non']),drift=max(abs(a['total']/a['total'][0]-1)),old=old))
 save('checks',checks)
 for h in [.25,.5]:
  for lag in [0,360,720]:
   for method in ['positive','raw']:
    t,T,y=residual(h,lag,1,method)
    _,T0,z=residual(h,lag,-1,method)
    for sign,u,p in [('pos',T,y),('neg',T0,z),('odd',t,(y-z)/2),('even',t,(y+z)/2)]:
     for start in [1200,0]:
      idx=t>=start
      for i,a in enumerate(p):
       w=score(t[idx],u[idx],a[idx])
       rows.append(dict(h=h,lag=lag,method=method,sign=sign,start=start,mode=i,**w))
       if method=='positive' and sign=='odd' and start==1200:
        f=forecast[(forecast['h']==h)&(forecast['lag']==lag)&(forecast['mode']==i)&(forecast['r']==3072)][0]
        compare.append(dict(h=h,lag=lag,mode=i,peak=w['peak32'],forecast=f['peak32'],age=w['age'],forecast_age=f['peakage'],rms=w['rms'],forecast_rms=f['rms'],final=w['final'],forecast_final=f['final']))
 save('scores',rows);save('comparison',compare)
 rows=[]
 for s in [1,-1]:
  for method in ['positive','raw']:
   t,T,x=residual(.5,360,s,method)
   for end,ref in [(3072,3200),(3200,3200)]:
    d=residual(.5,360,s,method,end,ref)[2]-x
    rows.append(dict(s=s,method=method,end=end,ref=ref,age=abs(d).max(),ppm32=abs(d[:,64:]-d[:,:-64]).max()*1e6/32))
 save('domain',rows)
if __name__=='__main__':analyze()

from pathlib import Path
import numpy as np,csv
from scipy.interpolate import PchipInterpolator
s=Path('../../round1251/stationary/score.py').read_text()
exec(s[s.index('def signal'):s.index('rows=[]')])
exec(Path('../../round1244/cycle/simulate.py').read_text().split('def solve')[0])
rows=[]
def read(b):
 return np.genfromtxt(f'data/{h}_{d}_reduced_{b}.csv',delimiter=',',names=True)
def bounds(t,T,e):
 # A secant over at least 64 predicted units can split into shorter eligible secants when an interior observation exists.
 first=np.inf;peak=0
 for lag in range(60,138):
  dt=T[lag:]-T[:-lag]
  r=np.where(dt>=32-1e-10,(e[lag:]-e[:-lag])*1e6/dt,0)
  i=np.argmax(abs(r))
  if abs(r[i])>abs(peak):peak=r[i];window=(t[i],t[i+lag])
  bad=np.flatnonzero(abs(r)>500)
  if bad.size:first=min(first,t[bad[0]+lag])
 assert np.min(T[137:]-T[:-137])>=65 and np.max(np.diff(T))<1
 return peak,*window,first
for h,d in [(1,4),(.5,4),(1,8),(.25,4)]:
 ref=read(0)
 for method in ['positive','raw']:
  odd=np.zeros((2,6145))
  for b in [.02,-.02]:
   a=read(b);t=a['t'];T=t+b*delta(t)
   e=np.array([PchipInterpolator(signal(ref,m,method),ref['t'],extrapolate=False)(signal(a,m,method))-T for m in 'ab'])
   assert np.isfinite(e).all()
   odd+=np.sign(b)*e/2
   for m,y in enumerate([*e,e[1]-e[0]]):
    peak,l,r,first=bounds(t,T,y)
    z=np.flatnonzero(abs(y)>.05)
    rows.append(dict(h=h,d=d,method=method,b=b,m=m,peak=peak,l=l,r=r,first=first,agefail=t[z[0]] if z.size else np.inf,final=y[-1],maxage=max(abs(y)),launch=min(a['inner']/a['non'][0]),current=min(a['inner']/a['non']),drift=max(abs(a['total']/a['total'][0]-1))))
   if h<=.5 and method=='positive':np.savetxt(f'errors{h}_{b}.csv',np.c_[t,e.T],delimiter=',',header='time,ordinary,central')
  if h<=.5 and method=='positive':
   for y in [*odd,odd[1]-odd[0]]:
    rate=(y[64:]-y[:-64])*1e6/32
    i=np.argmax(abs(rate))
    print('peak',rate[i],t[i],t[i+64],'forecasts',rate[3019],rate[3031],'first',t[np.flatnonzero(abs(rate)>500)[0]] if max(abs(rate))>500 else None,'ages',y[2728],y[3392],y[-1])
with open('scores.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)

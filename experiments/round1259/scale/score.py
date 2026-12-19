from run import *
import csv
from scipy.interpolate import PchipInterpolator
s=Path('../../round1254/echo/score.py').read_text()
exec(s[s.index('def score('):s.index('def analyze(')])
def phases(a):
 p=[];amp=1
 for k,m in zip('ab',[.4156269377774534,.3594356706798569]):
  q=a[k+'r']-1j*a[k+'i']+1j*(a['d'+k+'r']-1j*a['d'+k+'i'])/m
  y=-np.unwrap(np.angle(q/q[0]))
  amp=min(amp,min(abs(q/q[0])))
  if min(np.diff(y))<=0 or max(np.diff(y))>=np.pi or amp<=.05:return None,amp
  p.append(y)
 return p,amp
rows=[]
for file in sorted(Path('data').glob('*_1.npz')):
 if file.name.endswith('_-1.npz'):continue
 u,m,h,l,_=file.stem.split('_')
 refpath=path((u,m,h,0,0))
 if not refpath.exists():continue
 ref=np.load(refpath)['q'];pr,a0=phases(ref)
 if not path((u,m,h,l,-1)).exists():continue
 ds=[];ret=1;peak=age=gap=drift=0;label='valid'
 for b in [-1,1]:
  a=np.load(path((u,m,h,l,b)))['q']
  p,amp=phases(a)
  ret=min(ret,min(a['inner']/a['non']),min(a['inner']/a['non'][0]))
  drift=max(drift,max(abs(a['total']/a['total'][0]-1)))
  if pr is None or p is None:label='unreadable';continue
  t=a['t'];T=t+b*delay(t,float(l))
  x,y=[PchipInterpolator(z,ref['t'],extrapolate=False)(w)-T for z,w in zip(pr,p)]
  assert np.isfinite([x,y]).all()
  ds.append(x[t>=1200])
  for i,e in enumerate([x,y,y-x]):
   r=score(t,T,e);peak=max(peak,abs(r['peak']));age=max(age,r['age'])
   if i==2:gap=max(gap,abs(r['peak']))
 rms=np.nan
 if len(ds)==2:rms=np.sqrt(np.mean(((ds[1]-ds[0])*.5)**2))
 else:peak=age=gap=np.nan
 rows.append(dict(scale=u,model=m,h=h,delay=l,status=label,peak=peak,age=age,pair=gap,rms=rms,ret=ret,drift=drift,ok=int(peak<=500 and age<=.05 and ret>=.5)))
with open('scores.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for r in rows:print(*(round(x,6) if isinstance(x,float) else x for x in r.values()))

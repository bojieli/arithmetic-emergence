from run import *
import csv,itertools
from scipy.interpolate import PchipInterpolator
s=Path('../../round1254/echo/score.py').read_text()
exec(s[s.index('def signal('):s.index('def residual(')]+s[s.index('def score('):s.index('def analyze(')])
rows=[]
for h,L,b in itertools.product([1,.5],[360,266,510,4],[1,-1]):
 es={};ret=amp=1
 for u in [.8,1,1.2]:
  a=np.load(locate(u,h,L,b))['q']
  ref=np.load(locate(u,h,0,0))['q']
  t=a['t'];T=t+b*delay(t,L)
  assert abs(T[-1]-t[-1]-b*5.12)<1e-10
  for z in [a,ref]:
   ret=min(ret,min(z['inner']/z['non']),min(z['inner']/z['non'][0]))
  for m in 'ab':
   p,x,*_=signal(a,m,'positive');q,y,*_=signal(ref,m,'positive')
   amp=min(amp,x,y)
   es[str(u)+m]=PchipInterpolator(q,ref['t'],extrapolate=False)(p)-T
   assert np.isfinite(es[str(u)+m]).all()
 for start in [0,1300]:
  for x,y in itertools.combinations(['ideal']+list(es),2):
   e=es[y]-es.get(x,0.)
   z=score(t[2*start:],T[2*start:],e[2*start:])
   rows.append(dict(h=h,L=L,b=b,start=start,x=x,y=y,ret=ret,amp=amp,**z))
with open('scores.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for h,L,start in itertools.product([1,.5],[360,266,510,4],[0,1300]):
 a=[r for r in rows if (r['h'],r['L'],r['start'])==(h,L,start)]
 print(h,L,start,end=' ')
 for group in [[r for r in a if r['x']=='ideal'],[r for r in a if r['x']!='ideal']]:
  z=max(group,key=lambda x:abs(x['peak']))
  print(z['x'],z['y'],z['b'],round(z['peak'],2),round(max(r['age'] for r in group),5),end=' ')
 print(round(min(r['ret'] for r in a),5),round(min(r['amp'] for r in a),5))
